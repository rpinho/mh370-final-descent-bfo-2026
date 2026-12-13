import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python -I does not add the script dir
import json, glob, os, numpy as np
res = {}
def load(f): return [json.loads(l) for l in open(f)]
def cov(rows, key):
    t = np.array([r['truth'][key] for r in rows]); q = np.array([r[key] for r in rows])
    c68 = np.mean((t >= q[:, 1]) & (t <= q[:, 3])); c95 = np.mean((t >= q[:, 0]) & (t <= q[:, 4]))
    return float(c68), float(c95)
allpass = {'C2': True, 'C3': True}
for f in sorted(glob.glob('runs/*.jsonl')):
    name = os.path.basename(f)[:-6]; rows = load(f); n = len(rows)
    mode, W, H, Et, Ei = name.split('_')
    d = dict(n=n, mode=mode, W=W, H=H, E_true=Et, E_inf=Ei)
    if mode == 'prior':
        for k in ('vu1', 'vu2', 'a_g'):
            c68, c95 = cov(rows, k); d[k] = dict(c68=c68, c95=c95, ok=bool(62 <= 100*c68 <= 74 and 92 <= 100*c95 <= 98))
        d['pass'] = all(d[k]['ok'] for k in ('vu1', 'vu2', 'a_g')) and n >= 500
        if Et == Ei: allpass['C2'] &= d['pass']
        else: d['gated'] = False
        d['median_ess'] = float(np.median([r['ess'] for r in rows]))
    elif mode == 'level':
        fp1 = np.mean([r['vu1'][4] < 0 for r in rows]); fp2 = np.mean([r['vu2'][4] < 0 for r in rows])
        d.update(fpr_vu1=float(fp1), fpr_vu2=float(fp2), pass_=bool(fp1 <= 0.05 and fp2 <= 0.05 and n >= 500),
                 median_Pg1=float(np.median([r['Pg1'] for r in rows])))
        allpass['C3'] &= d['pass_']
    elif mode == 'glide':
        d.update(frac_compat1=float(np.mean([r['Pg1'] >= 0.05 for r in rows])),
                 frac_compat2=float(np.mean([r['Pg2'] >= 0.05 for r in rows])),
                 frac_compat_both=float(np.mean([r['Pg12'] >= 0.05 for r in rows])),
                 vu1_cov95=cov(rows, 'vu1')[1], vu2_cov95=cov(rows, 'vu2')[1])
    res[name] = d
res['overall'] = allpass
json.dump(res, open('results/controls.json', 'w'), indent=1)
for k, v in res.items(): print(k, v)
