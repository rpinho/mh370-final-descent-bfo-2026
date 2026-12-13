"""v2 control analysis (D3). Usage: analyze_controls.py RUNDIR OUTJSON. Exit 2 if any expected cell is missing or short."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json
import numpy as np
from scipy.stats import binom
import cells_v2 as C

rundir, outfn = sys.argv[1], sys.argv[2]
res, short = {}, []
def cov(rows, key):
    t = np.array([r['truth'][key] for r in rows]); q = np.array([r[key] for r in rows])
    return float(np.mean((t >= q[:, 1]) & (t <= q[:, 3]))), float(np.mean((t >= q[:, 0]) & (t <= q[:, 4])))
def band99(n, p):
    return binom.ppf(0.005, n, p) / n, binom.ppf(0.995, n, p) / n
gate = {'C2': True, 'C3': True}
for c in C.CONTROLS:
    mode, wt, wi, h, et, ei, n, seed, rho, gated = c
    f = os.path.join(rundir, C.ctrl_file(c))
    rows = [json.loads(l) for l in open(f)] if os.path.exists(f) else []
    if len(rows) < n:
        short.append((C.ctrl_file(c), len(rows), n))
    rows = rows[:n]
    d = dict(n=len(rows), N_planned=n, mode=mode, W_true=wt, W_inf=wi, H=h, E_true=et, E_inf=ei, rho=rho, gated=gated)
    if not rows:
        res[C.ctrl_file(c)] = d; continue
    if mode == 'prior':
        lo68, hi68 = band99(len(rows), 0.68); lo95, hi95 = band99(len(rows), 0.95)
        for k in ('vu1', 'vu2', 'a_g'):
            c68, c95 = cov(rows, k)
            d[k] = dict(c68=c68, c95=c95, frozen_ok=bool(0.62 <= c68 <= 0.74 and 0.92 <= c95 <= 0.98),
                        binom99_ok=bool(lo68 <= c68 <= hi68 and lo95 <= c95 <= hi95))
        d['frozen_ok'] = all(d[k]['frozen_ok'] for k in ('vu1', 'vu2', 'a_g'))
        d['binom99_ok'] = all(d[k]['binom99_ok'] for k in ('vu1', 'vu2', 'a_g'))
        d['binom99_band'] = dict(c68=[lo68, hi68], c95=[lo95, hi95])
        d['median_ess'] = float(np.median([r['ess'] for r in rows])); d['min_ess'] = float(np.min([r['ess'] for r in rows]))
        if gated:
            gate['C2'] &= d['frozen_ok']
    elif mode == 'level':
        fp1 = float(np.mean([r['vu1'][4] < 0 for r in rows])); fp2 = float(np.mean([r['vu2'][4] < 0 for r in rows]))
        d.update(fpr_vu1=fp1, fpr_vu2=fp2, frozen_ok=bool(fp1 <= 0.05 and fp2 <= 0.05))
        if gated:
            gate['C3'] &= d['frozen_ok']
    elif mode == 'glide':
        d.update(frac_compat1=float(np.mean([r['Pg1'] >= 0.05 for r in rows])),
                 frac_compat2=float(np.mean([r['Pg2'] >= 0.05 for r in rows])),
                 frac_compat_both=float(np.mean([r['Pg12'] >= 0.05 for r in rows])),
                 vu1_cov95=cov(rows, 'vu1')[1], vu2_cov95=cov(rows, 'vu2')[1])
    res[C.ctrl_file(c)] = d
res['overall'] = dict(gate, complete=not short, short=short,
                      note='Frozen bands were set for n = 500; v2 runs use n = 300 (gated) and 200 (diagnostic) because of machine load. binom99_ok is the 99% binomial band at the actual n.')
with open(outfn + '.tmp', 'w') as fo:
    json.dump(res, fo, indent=1)
os.replace(outfn + '.tmp', outfn)
for k, v in res.items():
    print(k, json.dumps(v)[:400])
sys.exit(2 if short else 0)
