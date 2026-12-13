"""v2 controls (D3). Usage: controls.py MODE W_TRUE W_INF H E_TRUE E_INF N SEED OUTDIR [RHO]
MODE: prior (truth vu from the inference prior), level (vu = 0), glide (vu = -2,500 ft/min).
Per-realisation seeds (default_rng([SEED, r])) so an interrupted run resumes exactly; one JSON line per realisation."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json, time
import numpy as np
import descent as D

mode, Wt, Wi, H, Et, Ei = sys.argv[1:7]
N, seed, outdir = int(sys.argv[7]), int(sys.argv[8]), sys.argv[9]
rho = float(sys.argv[10]) if len(sys.argv) > 10 else 0.0
os.makedirs(outdir, exist_ok=True)
fn = os.path.join(outdir, f'{mode}_{Wt}-{Wi}_{H}_{Et}-{Ei}_r{rho:g}.jsonl')
done = []
if os.path.exists(fn):
    for line in open(fn):
        try:
            done.append(json.loads(line))
        except json.JSONDecodeError:
            break  # drop a partial last line
    with open(fn + '.tmp', 'w') as f:
        for d in done:
            f.write(json.dumps(d) + '\n')
    os.replace(fn + '.tmp', fn)
if len(done) >= N:
    print('complete', fn); sys.exit(0)
bank = D.make_bank(np.random.default_rng(1000 + seed), 20000, Wi)
out = open(fn, 'a')
t0 = time.time()
for r in range(len(done), N):
    rng = np.random.default_rng([seed, r])
    Ht = D.draw_horizontal(rng, 1)
    Ft = D.forward(Ht)
    dR, dA = D.draw_warmup(rng, 1, Wt)
    if mode == 'prior':
        vu1, vu2 = rng.uniform(D.VU_LO, D.VU_HI, 2)
    elif mode == 'level':
        vu1 = vu2 = 0.0
    elif mode == 'glide':
        vu1 = vu2 = -2500.0
    e = D.noise_draw(rng, 3, Et)
    if rho != 0.0:  # shared error between the two final bursts (Gaussian truth only)
        kind, mu, sd = D.NOISE[Et]
        z1, z2 = (e[0] - mu) / sd, (e[1] - mu) / sd
        e[1] = mu + sd * (rho * z1 + np.sqrt(1 - rho ** 2) * z2)
    b1 = float(Ft['L1'][0] + Ft['s1'][0] * vu1 + dR[0] + e[0])
    b2 = float(Ft['L2'][0] + Ft['s2'][0] * vu2 + dA[0] + e[1])
    bfo11 = float(Ft['bfo11'][0] + e[2])
    bto11 = float(Ft['bto11'][0] + D.SIG_BTO11 * rng.standard_normal())
    s = D.summarize(D.posterior(bank, b1, b2, H, Ei, bfo11=bfo11, bto11=bto11))
    s.update(r=r, truth=dict(vu1=vu1, vu2=vu2, a_g=(vu2 - vu1) / 8 * 0.3048 / 60 / D.G0, lat=float(Ht['lat'][0]),
                             trk=float(Ht['trk'][0]), gs_kt=float(Ht['gs'][0] / D.M.KT), dR=float(dR[0]), dA=float(dA[0])),
             data=dict(b1=b1, b2=b2, bfo11=bfo11, bto11=bto11))
    out.write(json.dumps(s) + '\n'); out.flush()
print('done', fn, '%.0f s' % (time.time() - t0))
