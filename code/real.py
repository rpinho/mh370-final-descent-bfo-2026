"""v2 real-data posteriors (D3). Usage: real.py E W OUTDIR [K]
Writes OUTDIR/real_E_W.json atomically after every cell; resumes from its own file only."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json
import numpy as np
import descent as D
import cells_v2 as C

E, W, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
K = int(sys.argv[4]) if len(sys.argv) > 4 else 100000
os.makedirs(outdir, exist_ok=True)
fn = os.path.join(outdir, f'real_{E}_{W}.json')
out = json.load(open(fn)) if os.path.exists(fn) else {}
out['_meta'] = dict(E=E, W=W, K=K, bank_seed=7, path_seed=8, grid_step=100, version='v2-D3')

def save():
    with open(fn + '.tmp', 'w') as f:
        json.dump(out, f, indent=1)
    os.replace(fn + '.tmp', fn)

def wq(x, w, q):
    i = np.argsort(x); c = np.cumsum(w[i]); c /= c[-1]; return np.interp(q, c, x[i]).tolist()

def run(key, bank, H, use, **kw):
    if key in out:
        return
    Hm = 'H-cond' if H == 'H-cond' else 'H-wide'
    s = D.summarize(D.posterior(bank, D.BFO1_REAL, D.BFO2_REAL, Hm, E, bfo11=D.BFO11, bto11=D.BTO11, use=use, **kw))
    out[key] = s; save()
    print(key, 'vu1', np.round(s['vu1']).astype(int), 'vu2', np.round(s['vu2']).astype(int), 'a', np.round(s['a_g'], 2),
          'P %.2e %.2e %.2e' % (s['Pg1'], s['Pg2'], s['Pg12']), flush=True)

keys = C.real_keys(E, W)
if all(k in out for k in keys) and (E != 'E-g' or W != 'W0' or 'nuisance' in out):
    print('complete', fn); sys.exit(0)
bank = D.make_bank(np.random.default_rng(7), K, W)
rp = np.random.default_rng(8)
Hp = dict(lat=rp.uniform(-38, -33, K), h=rp.uniform(0, 12, K))
Hp['lon'] = D.lon_on_arc(Hp['lat'], Hp['h']); Hp['trk'] = rp.uniform(170, 200, K); Hp['gs'] = rp.uniform(400, 500, K) * D.M.KT
bp = D.forward(Hp); bp.update(Hp); bp['dR'], bp['dA'] = bank['dR'], bank['dA']
for H, bk in (('H-wide', bank), ('H-cond', bank), ('H-path', bp)):
    for u, use in C.USE.items():
        run(f'{H}|{W}|{E}|{u}', bk, H, use)
if E == 'E-g':
    for s_ in (17, 27):
        k = f'H-cond|{W}|E-g|both|bank{s_}'
        if k not in out:
            run(k, D.make_bank(np.random.default_rng(s_), K, W), 'H-cond', (True, True))
    run(f'H-cond|{W}|E-g|both|step50', bank, 'H-cond', (True, True), grid=D.make_grid(50.0))
    if W == 'W0':
        run('H-cond|W0|E-g|both|sigbto29', bank, 'H-cond', (True, True), sig_bto=29.0)
        run('neither|prior-only', bank, 'H-wide', (False, False))
        if 'nuisance' not in out:
            w = np.exp(-0.5 * ((D.BTO11 - bank['bto11']) / D.SIG_BTO11) ** 2) * D.noise_pdf(D.BFO11 - bank['bfo11'], E)
            one = np.ones_like(w)
            out['nuisance'] = {
                'H-cond': {k: wq(v, w, [.025, .5, .975]) for k, v in (('lat', bank['lat']), ('trk', bank['trk']), ('gs_kt', bank['gs'] / D.M.KT), ('L1', bank['L1']), ('s1_per100', bank['s1'] * 100))},
                'H-wide': {k: wq(v, one, [.025, .5, .975]) for k, v in (('L1', bank['L1']), ('s1_per100', bank['s1'] * 100))},
                'H-path': {k: wq(v, one, [.025, .5, .975]) for k, v in (('L1', bp['L1']), ('s1_per100', bp['s1'] * 100))}}
            save()
missing = [k for k in keys if k not in out]
if missing:
    print('MISSING', missing); sys.exit(3)
print('REAL DONE', E, W)
