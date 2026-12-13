"""Regression test for the final row of Ashton et al. 2015 Table 9: the 00:19:29 Log-on Request.

test_c1.py (vendored unchanged) stops at 00:11:00. This adds the last printed row, the only 00:19 epoch
with a published prediction: 00:19:29, 34.7 S, 93.0 E, track 180, 829 km/h, level, predicted 256 Hz
(components: up_air -717, up_sat 52, down 102, comp 708). The printed point is not the exact 7th-arc
position used in the inversion; this checks the forward model only.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import model as M

ROW = ("00:19:29", -34.7, 93.0, 180, 829, 256, -717, 52, 102, 708)


def predict():
    h_, m_, s_ = map(int, ROW[0].split(':'))
    t = M.hms(h_, m_, s_) + 86400
    v = ROW[4] / 3600.0
    return M.bfo_pred(np.array(float(t)), np.array(ROW[1]), np.array(ROW[2]),
                      np.array(v * np.sin(np.radians(ROW[3]))), np.array(v * np.cos(np.radians(ROW[3]))),
                      h=M.ALT_KM, parts=True)


def test_table9_final_request():
    p = predict()
    e = float(p['total']) - ROW[5]
    print('%s pred %.3f table %d err %+.3f | up_air %.1f/%d up_sat %.1f/%d down %.1f/%d comp %.1f/%d' % (
        ROW[0], p['total'], ROW[5], e, p['up_air'], ROW[6], p['up_sat'], ROW[7], p['down'], ROW[8], p['comp'], ROW[9]))
    assert abs(e) < 3.0                       # same 3 Hz gate as test_c1's cruise rows
    assert abs(float(p['total']) - 256.19) < 0.05   # regression value of this package (R2 independent: 256.183)


if __name__ == '__main__':
    test_table9_final_request(); print('Table 9 final Request PASS')
