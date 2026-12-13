"""Real-data posterior on the two final BFOs. Usage: real.py E [K] [W,W,...]  (writes results/real_E.json after every cell).
Run only after the controls. H-path is a post-freeze sensitivity (labelled as such in RESULT.md)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python -I does not add the script dir
import sys, json, numpy as np
import descent as D
E = sys.argv[1]
K = int(sys.argv[2]) if len(sys.argv) > 2 else 100000
WS = sys.argv[3].split(',') if len(sys.argv) > 3 else ['W0', 'W1', 'W2', 'W3', 'W-mix']
fn = f'results/real_{E}_{"+".join(WS)}.json'
out = {}
import os
done = json.load(open('results/real_all.json')) if os.path.exists('results/real_all.json') else {}
def wq(x, w, q):
    i = np.argsort(x); c = np.cumsum(w[i]); c /= c[-1]; return np.interp(q, c, x[i]).tolist()
for W in WS:
    rng = np.random.default_rng(7)
    bank = D.make_bank(rng, K, W)
    # H-path (post-freeze sensitivity): end state near Ashton's Table 9 path / lane angle-1 region
    rp = np.random.default_rng(8)
    Hp = dict(lat=rp.uniform(-38, -33, K), h=rp.uniform(0, 12, K))
    Hp['lon'] = D.lon_on_arc(Hp['lat'], Hp['h']); Hp['trk'] = rp.uniform(170, 200, K); Hp['gs'] = rp.uniform(400, 500, K) * D.M.KT
    bp = D.forward(Hp); bp.update(Hp); bp['dR'], bp['dA'] = bank['dR'], bank['dA']
    for H, bk in (('H-wide', bank), ('H-cond', bank), ('H-path', bp)):
        if f'{H}|{W}|{E}' in done:
            continue
        Hm = 'H-cond' if H == 'H-cond' else 'H-wide'
        post = D.posterior(bk, D.BFO1_REAL, D.BFO2_REAL, Hm, E, bfo11=D.BFO11, bto11=D.BTO11)
        s = D.summarize(post)
        out[f'{H}|{W}|{E}'] = s
        print(H, W, E, 'vu1', np.round(s['vu1']).astype(int), 'vu2', np.round(s['vu2']).astype(int),
              'a_g', np.round(s['a_g'], 2), 'Pg1 %.2e Pg2 %.2e Pg12 %.2e ESS %.0f' % (s['Pg1'], s['Pg2'], s['Pg12'], s['ess']), flush=True)
        json.dump(out, open(fn, 'w'), indent=1)
    if W == 'W0' and E == 'E-g' and 'nuisance' not in done:
        w = np.exp(-0.5 * ((D.BTO11 - bank['bto11']) / D.SIG_BTO11) ** 2) * D.noise_pdf(D.BFO11 - bank['bfo11'], E)
        one = np.ones_like(w)
        out['nuisance'] = {
            'H-cond': {k: wq(v, w, [.025, .5, .975]) for k, v in (('lat', bank['lat']), ('trk', bank['trk']), ('gs_kt', bank['gs'] / D.M.KT), ('L1', bank['L1']), ('s1_per100', bank['s1'] * 100))},
            'H-wide': {k: wq(v, one, [.025, .5, .975]) for k, v in (('L1', bank['L1']), ('s1_per100', bank['s1'] * 100))},
            'H-path': {k: wq(v, one, [.025, .5, .975]) for k, v in (('L1', bp['L1']), ('s1_per100', bp['s1'] * 100))}}
        print(out['nuisance'], flush=True)
        json.dump(out, open(fn, 'w'), indent=1)
print('REAL DONE', E)
