"""C1: replicate Holland 2017 Tables IV, VI, VII and his model ingredients."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python -I does not add the script dir
import json, numpy as np
import descent as D
M = D.M
out = {}
# (a) Holland arithmetic: rate = (expected - BFO_band) / 1.7 * 100
holl_T4 = {'00:19:29': [3900, 5100, 13600, 14800], '00:19:37': [14800, 15900, 24100, 25300]}
holl_T6 = {'00:19:29': [2900, 4100, 5600, 6800], '00:19:37': [13800, 14900, 16500, 17600]}
bandsH1 = {'00:19:29': (28, 193), '00:19:37': (-150, 9)}   # Table III extended range
bandsH2 = {'00:19:29': (164, 210), '00:19:37': (-20, 26)}  # Table V
def bounds(band, S, N, k=1.7):
    lo, hi = band
    return [round((S - hi) / k), round((N - hi) / k), round((S - lo) / k), round((N - lo) / k)]
err = []
for tab, bands, ref in (('IV', bandsH1, holl_T4), ('VI', bandsH2, holl_T6)):
    for ts in ref:
        mine = [100 * x for x in bounds(bands[ts], 260, 280)]
        e = np.array(mine) - np.array(ref[ts]); err += list(e)
        out[f'T{tab} {ts}'] = dict(mine=mine, holland=ref[ts], err=e.tolist())
out['a_maxerr_fpm'] = float(np.abs(err).max()); a_pass = out['a_maxerr_fpm'] <= 100
# (b) ingredients from this model
res = {}
for lat in (-34.7, -36.0, -38.0):
    h = np.array([M.ALT_KM]); la = np.array([lat]); lo = D.lon_on_arc(la, h)
    gs = 500 * M.KT
    vals = {}
    for trk in np.arange(0, 360, 1.0):
        vals[trk] = float(M.bfo_pred(np.array([D.T1]), la, lo, np.array([gs*np.sin(np.radians(trk))]), np.array([gs*np.cos(np.radians(trk))]), 0.0)[0])
    L0 = float(M.bfo_pred(np.array([D.T1]), la, lo, np.array([0.]), np.array([-gs]), 0.0)[0])
    L1 = float(M.bfo_pred(np.array([D.T1]), la, lo, np.array([0.]), np.array([-gs]), -100*D.FPM)[0])
    res[lat] = dict(lon=float(lo[0]), south=vals[180.0], north=vals[0.0], min=min(vals.values()), max=max(vals.values()),
                    sens_per100=L0 - L1)
out['b_model'] = res
b_pass = all(abs(r['sens_per100'] - 1.7) <= 0.1 for r in res.values()) and \
         any(abs(r['south'] - 260) <= 8 and abs(r['north'] - 280) <= 8 for r in res.values())
# (c) Holland-style bounds with this model's ingredients at 34.7S (Ashton end point)
r = res[-34.7]; k = r['sens_per100']
c = {}
for H, bands in (('H1', bandsH1), ('H2', bandsH2)):
    for ts in bands:
        c[f'{H} {ts}'] = [100 * x for x in bounds(bands[ts], r['min'], r['max'], k)]
c['VII_model'] = {'00:19:29': [min(c['H1 00:19:29'] + c['H2 00:19:29']), max(c['H1 00:19:29'] + c['H2 00:19:29'])],
                  '00:19:37': [min(c['H1 00:19:37'] + c['H2 00:19:37']), max(c['H1 00:19:37'] + c['H2 00:19:37'])]}
c['VII_holland'] = {'00:19:29': [2900, 14800], '00:19:37': [13800, 25300]}
out['c_model_bounds'] = c
out['C1a_pass'], out['C1b_pass'] = bool(a_pass), bool(b_pass)
out['C1_pass'] = bool(a_pass and b_pass)
json.dump(out, open('results/c1.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
