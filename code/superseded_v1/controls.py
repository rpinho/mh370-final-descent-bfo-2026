"""C2 (coverage), C3 (level flight) and diagnostics. Usage: controls.py MODE W H E_TRUE E_INF N SEED"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python -I does not add the script dir
import sys, json, time, numpy as np
import descent as D

mode, W, H, Et, Ei, N, seed = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], int(sys.argv[6]), int(sys.argv[7])
rng_b = np.random.default_rng(1000 + seed)
bank = D.make_bank(rng_b, 20000, W)
rng = np.random.default_rng(seed)
out = open(f'runs/{mode}_{W}_{H}_{Et}_{Ei}.jsonl', 'w')
t0 = time.time()
for r in range(N):
    Ht = D.draw_horizontal(rng, 1)
    Ft = D.forward(Ht)
    dR, dA = D.draw_warmup(rng, 1, W)
    if mode == 'prior':
        vu1, vu2 = rng.uniform(D.GRID[0] - 50, D.GRID[-1] + 50, 2)
    elif mode == 'level':
        vu1 = vu2 = 0.0
    elif mode == 'glide':
        vu1 = vu2 = -2500.0
    e = D.noise_draw(rng, 3, Et)
    b1 = float(Ft['L1'][0] + Ft['s1'][0] * vu1 + dR[0] + e[0])
    b2 = float(Ft['L2'][0] + Ft['s2'][0] * vu2 + dA[0] + e[1])
    bfo11 = float(Ft['bfo11'][0] + e[2])
    bto11 = float(Ft['bto11'][0] + D.SIG_BTO11 * rng.standard_normal())
    post = D.posterior(bank, b1, b2, H, Ei, bfo11=bfo11, bto11=bto11)
    s = D.summarize(post)
    s.update(truth=dict(vu1=vu1, vu2=vu2, a_g=(vu2 - vu1) / 8 * 0.3048 / 60 / D.G0, lat=float(Ht['lat'][0]),
                        trk=float(Ht['trk'][0]), gs_kt=float(Ht['gs'][0] / D.M.KT), dR=float(dR[0]), dA=float(dA[0])),
             data=dict(b1=b1, b2=b2, bfo11=bfo11, bto11=bto11))
    out.write(json.dumps(s) + '\n'); out.flush()
print(mode, W, H, Et, Ei, N, 'done in %.0f s' % (time.time() - t0))
