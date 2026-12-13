"""D3: forward/backward closure tests for the 00:11 back-propagation (cardinal and oblique tracks)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import descent as D

def test_closure():
    lat = np.array([-35.0] * 8 + [-22.0] * 8); lon = np.array([93.0] * 8 + [104.0] * 8)
    trk = np.array([0, 90, 180, 270, 37, 143, 211, 322] * 2, float)
    gs = np.full(16, 450 * D.M.KT); dt = D.T1 - D.T11
    la11, lo11, b = D.gc_dest(lat, lon, (trk + 180) % 360, gs * dt)
    trk11 = b  # what forward() now uses
    # 1) flying forward from the 00:11 point on trk11 for dt must land on the 00:19:29 point
    la7, lo7, _ = D.gc_dest(la11, lo11, trk11, gs * dt)
    err_km = np.hypot((la7 - lat) * 111.2, (lo7 - lon) * 111.2 * np.cos(np.radians(lat)))
    assert err_km.max() < 0.01, err_km
    # 2) the 00:11 track must be within a few degrees of the 00:19:29 track (same great circle, 127 km)
    dtrk = (trk11 - trk + 180) % 360 - 180
    assert np.abs(dtrk).max() < 5, dtrk
    # 3) cardinal sanity: a southbound path was further north at 00:11 and is still heading south
    i = 2
    assert la11[i] > lat[i] and abs(dtrk[i]) < 1e-6
    # 4) the v1 convention (b + 180) reverses the velocity
    assert np.all(np.abs(((b + 180) - trk + 180) % 360 - 180) > 175)
    # 5) forward() uses the corrected track: compare its bfo11 with a direct evaluation
    H = dict(lat=lat, lon=lon, h=np.full(16, D.M.ALT_KM), trk=trk, gs=gs)
    F = D.forward(H)
    direct = D.M.bfo_pred(np.full(16, D.T11), la11, lo11, gs * np.sin(np.radians(trk11)), gs * np.cos(np.radians(trk11)), 0.0)
    assert np.allclose(F['bfo11'], direct)
    print('closure: max position error %.2e km, max track change %.2f deg -> PASS' % (err_km.max(), np.abs(dtrk).max()))

def test_grid():
    g = D.make_grid(100.0)
    assert np.isclose(g[0] - 50, D.VU_LO) and np.isclose(g[-1] + 50, D.VU_HI)
    assert np.any(np.isclose(g - 50, D.GLIDE))  # threshold on a cell edge
    g2 = D.make_grid(50.0)
    assert np.any(np.isclose(g2 - 25, D.GLIDE))
    assert np.isclose(D.P0_1, 9000 / 41000)
    print('grid edges aligned -> PASS')

if __name__ == '__main__':
    test_closure(); test_grid()
