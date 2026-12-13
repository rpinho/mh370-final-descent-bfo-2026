import sys, numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import model as M
from scipy.optimize import brentq
t = M.hms(0,19,29,day=1)
def lon_on_arc(lat, bto=18400.0, h=M.ALT_KM, t=t):
    f = lambda lo: M.bto_pred(np.array(float(t)), np.array(lat), np.array(lo), h) - bto
    return brentq(f, 70, 125)
for lat in [-20,-25,-30,-34.7,-40]:
    lo = lon_on_arc(lat)
    # sensitivity per 100 fpm
    vu = -100*0.3048/60/1000
    p0 = M.bfo_pred(np.array(float(t)), np.array(lat), np.array(lo), np.array(0.), np.array(-829/3600), 0.0)
    p1 = M.bfo_pred(np.array(float(t)), np.array(lat), np.array(lo), np.array(0.), np.array(-829/3600), vu)
    lv = []
    for trk in range(0,360,10):
        v=500*M.KT
        lv.append(float(M.bfo_pred(np.array(float(t)),np.array(lat),np.array(lo),np.array(v*np.sin(np.radians(trk))),np.array(v*np.cos(np.radians(trk))),0.0)))
    print(f"lat {lat} lon {lo:.2f} S per100fpm {float(p1-p0):.3f} level180@829kph {float(p0):.1f} 500kt range {min(lv):.1f} @{10*np.argmin(lv)} .. {max(lv):.1f} @{10*np.argmax(lv)}")
