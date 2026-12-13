"""Final-descent BFO inference (00:19:29 Log-on Request, 00:19:37 Log-on Acknowledge).

Imports the lane forward model (code/model.py, not edited). See FREEZE.md for the frozen design.
BFO is linear in vertical speed: BFO_i = L_i + s_i * vu_i + delta_i + e_i.
"""
import os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import model as M  # noqa: E402

FPM = 0.3048 / 60.0 / 1000.0          # km/s per ft/min
G0 = 9.80665
T1 = float(M.hms(0, 19, 29, day=1))
T2 = float(M.hms(0, 19, 37, day=1))
T11 = float(M.hms(0, 11, 0, day=1))
BTO7, BTO11, BFO11 = 18400.0, 18040.0, 252.0
BFO1_REAL, BFO2_REAL = 182.0, -2.0
SIG_BTO11 = 50.0
VU_LO, VU_HI = -35000.0, 6000.0  # uniform prior support on each vertical speed (ft/min)


def make_grid(step=100.0):
    """Cell centres; cell edges fall exactly on VU_LO, VU_HI and on the -3,000 ft/min threshold (D3 grid fix)."""
    g = np.arange(VU_LO + step / 2, VU_HI, step)
    assert abs(((GLIDE - VU_LO) / step) - round((GLIDE - VU_LO) / step)) < 1e-9
    return g


GLIDE = -3000.0
GRID = make_grid(100.0)  # ft/min
GRID_DEFAULT = GRID
R_SPH = 6371.0 + M.ALT_KM

NOISE = {  # name: (kind, mean, std)
    'E-g': ('g', -0.18, np.hypot(4.3, 1.0)),
    'E-t4': ('t4', -0.18, np.hypot(4.3, 1.0)),
    'E-7': ('g', -0.18, 7.0),
}


def noise_pdf(r, name):
    kind, mu, sd = NOISE[name]
    x = r - mu
    if kind == 'g':
        return np.exp(-0.5 * (x / sd) ** 2) / (sd * np.sqrt(2 * np.pi))
    sc = sd * np.sqrt(0.5)  # t4: var = sc^2 * 4/2
    z = x / sc
    return (3.0 / 8.0) * (1 + z * z / 4.0) ** (-2.5) / sc  # Gamma(2.5)/(sqrt(4 pi) Gamma(2)) = 3/8


def noise_draw(rng, n, name):
    kind, mu, sd = NOISE[name]
    if kind == 'g':
        return mu + sd * rng.standard_normal(n)
    return mu + sd * np.sqrt(0.5) * rng.standard_t(4, n)


def lon_on_arc(lat, h, bto=BTO7, t=T1):
    lo, hi = np.full_like(lat, 70.0), np.full_like(lat, 130.0)
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        f = M.bto_pred(np.full_like(lat, t), lat, mid, h) - bto
        hi = np.where(f > 0, mid, hi)
        lo = np.where(f > 0, lo, mid)
    return 0.5 * (lo + hi)


def gc_dest(lat, lon, brg, dist):
    la, lo, b = np.radians(lat), np.radians(lon), np.radians(brg)
    d = dist / R_SPH
    la2 = np.arcsin(np.sin(la) * np.cos(d) + np.cos(la) * np.sin(d) * np.cos(b))
    lo2 = lo + np.arctan2(np.sin(b) * np.sin(d) * np.cos(la), np.cos(d) - np.sin(la) * np.sin(la2))
    # final bearing at destination of the path from (la,lo)
    y = np.sin(lo - lo2) * np.cos(la)
    x = np.cos(la2) * np.sin(la) - np.sin(la2) * np.cos(la) * np.cos(lo - lo2)
    brg_back = (np.degrees(np.arctan2(y, x)) + 360) % 360  # bearing at dest pointing back toward origin
    return np.degrees(la2), np.degrees(lo2), brg_back


def draw_horizontal(rng, n):
    lat = rng.uniform(-40, -20, n)
    h = rng.uniform(0, 12, n)
    lon = lon_on_arc(lat, h)
    trk = rng.uniform(0, 360, n)
    gs = rng.uniform(250, 520, n) * M.KT  # km/s
    return dict(lat=lat, lon=lon, h=h, trk=trk, gs=gs)


def forward(H):
    """Level-flight predictions and sensitivities at both times, plus 00:11 BTO/BFO (level, constant velocity)."""
    lat, lon, h, trk, gs = H['lat'], H['lon'], H['h'], H['trk'], H['gs']
    ve, vn = gs * np.sin(np.radians(trk)), gs * np.cos(np.radians(trk))
    out = {}
    # 00:19:37 position: 8 s further along track
    la2, lo2, _ = gc_dest(lat, lon, trk, gs * 8.0)
    for tag, t, la, lo in (('1', T1, lat, lon), ('2', T2, la2, lo2)):
        tt = np.full_like(lat, t)
        L = M.bfo_pred(tt, la, lo, ve, vn, 0.0, h=h)
        Lu = M.bfo_pred(tt, la, lo, ve, vn, 1000.0 * FPM, h=h)
        out['L' + tag] = L
        out['s' + tag] = (Lu - L) / 1000.0  # Hz per ft/min
    # back-propagate 509 s to 00:11:00
    # Fly backwards from the 00:19:29 point to 00:11. At the 00:11 point, the bearing back toward the
    # 00:19:29 point IS the forward (in time) track at 00:11. v1 added 180 deg here (bug, D3).
    la11, lo11, brg_back = gc_dest(lat, lon, (trk + 180) % 360, gs * (T1 - T11))
    trk11 = brg_back
    tt = np.full_like(lat, T11)
    out['bto11'] = M.bto_pred(tt, la11, lo11, M.ALT_KM)
    out['bfo11'] = M.bfo_pred(tt, la11, lo11, gs * np.sin(np.radians(trk11)), gs * np.cos(np.radians(trk11)), 0.0)
    return out


def draw_warmup(rng, n, W):
    if W == 'W-mix':
        lab = rng.integers(0, 4, n)
        dR, dA = np.zeros(n), np.zeros(n)
        for i, w in enumerate(['W0', 'W1', 'W2', 'W3']):
            m = lab == i
            a, b = draw_warmup(rng, m.sum(), w)
            dR[m], dA[m] = a, b
        return dR, dA
    if W == 'W0':
        return np.zeros(n), np.zeros(n)
    if W == 'W1':
        dR = rng.uniform(17, 136, n)
        return dR, dR - rng.uniform(0, 6, n)  # implied ack support 11-136 Hz (not Holland's 17-130)
    if W == 'W1c':  # D3: joint law respecting all three of Holland's constraints (rejection sampling)
        dR, dA = np.empty(0), np.empty(0)
        while len(dR) < n:
            r = rng.uniform(17, 136, 2 * n + 10); a = r - rng.uniform(0, 6, 2 * n + 10)
            ok = (a >= 17) & (a <= 130)
            dR, dA = np.concatenate([dR, r[ok]]), np.concatenate([dA, a[ok]])
        return dR[:n], dA[:n]
    if W == 'W2':
        return np.zeros(n), rng.uniform(0, 132, n)
    if W == 'W3':
        return rng.uniform(-150, 150, n), rng.uniform(17, 130, n)
    raise ValueError(W)


def make_bank(rng, K, W):
    H = draw_horizontal(rng, K)
    F = forward(H)
    dR, dA = draw_warmup(rng, K, W)
    F.update(H)
    F['dR'], F['dA'] = dR, dA
    return F


P0_1 = (VU_HI - GLIDE) / (VU_HI - VU_LO)  # prior probability of the speed event at one time (0.2195)


def posterior(bank, b1, b2, Hmode, E, bfo11=None, bto11=None, use=(True, True), grid=None, sig_bto=None):
    """Grid posterior. use=(request, acknowledge): False drops that BFO (its vertical speed keeps the prior).
    Returns marginal pmfs on the grid, the acceleration pmf and speed-event probabilities P(vu >= -3,000)."""
    GRID = GRID_DEFAULT if grid is None else grid
    SIG = SIG_BTO11 if sig_bto is None else sig_bto
    w = np.ones_like(bank['L1'])
    if Hmode == 'H-cond':
        lw = -0.5 * ((bto11 - bank['bto11']) / SIG) ** 2 + np.log(noise_pdf(bfo11 - bank['bfo11'], E) + 1e-300)
        w = np.exp(lw - lw.max())
    keep = w > 1e-10 * w.max()
    sub = {k: v[keep] for k, v in bank.items()}
    w = w[keep]
    ess_h = w.sum() ** 2 / (w ** 2).sum()
    n_g = len(GRID)
    P2 = np.zeros((n_g, n_g))
    z = np.empty(len(w))
    for a in range(0, len(w), 20000):  # chunked over bank samples (memory), same arithmetic
        sl = slice(a, a + 20000)
        m = len(sub['L1'][sl])
        f1 = noise_pdf((b1 - sub['L1'][sl] - sub['dR'][sl])[:, None] - sub['s1'][sl][:, None] * GRID[None, :], E) if use[0] else np.ones((m, n_g))
        f2 = noise_pdf((b2 - sub['L2'][sl] - sub['dA'][sl])[:, None] - sub['s2'][sl][:, None] * GRID[None, :], E) if use[1] else np.ones((m, n_g))
        z[sl] = w[sl] * f1.sum(1) * f2.sum(1)  # per-sample evidence (ESS diagnostic)
        P2 += (f1 * w[sl][:, None]).T @ f2  # (G, G): rows vu1, cols vu2
    ess = z.sum() ** 2 / (z ** 2).sum() if z.sum() > 0 else 0.0
    tot = P2.sum()
    P2 /= tot
    p1, p2 = P2.sum(1), P2.sum(0)
    n = len(GRID)
    ii, jj = np.indices((n, n))
    d = (jj - ii).ravel() + (n - 1)
    pa = np.bincount(d, weights=P2.ravel(), minlength=2 * n - 1)
    step = GRID[1] - GRID[0]
    agrid = (np.arange(2 * n - 1) - (n - 1)) * step / 8.0 * 0.3048 / 60.0 / G0  # g per step
    g1 = g2 = GRID > GLIDE  # cells entirely above the threshold (edges aligned): exact boundary
    return dict(p1=p1, p2=p2, pa=pa, agrid=agrid, grid=GRID,
                Pg1=p1[g1].sum(), Pg2=p2[g2].sum(), Pg12=P2[np.ix_(g1, g2)].sum(),
                ess_h=ess_h, ess=ess, K=int(keep.sum()), logZ=np.log(tot + 1e-300))


def quantiles(grid, p, qs=(0.025, 0.16, 0.5, 0.84, 0.975), step=None):
    """Quantiles of a pmf on a grid of cell centres (piecewise-uniform within cells)."""
    if step is None:
        step = grid[1] - grid[0]
    c = np.concatenate([[0], np.cumsum(p)])
    c /= c[-1]
    edges = np.concatenate([grid - step / 2, [grid[-1] + step / 2]])
    return np.interp(qs, c, edges)


def summarize(post):
    q1 = quantiles(post['grid'], post['p1'])
    q2 = quantiles(post['grid'], post['p2'])
    qa = quantiles(post['agrid'], post['pa'])
    return dict(vu1=q1.tolist(), vu2=q2.tolist(), a_g=qa.tolist(),
                Pg1=float(post['Pg1']), Pg2=float(post['Pg2']), Pg12=float(post['Pg12']),
                ess=float(post['ess']), ess_h=float(post['ess_h']), K=post['K'],
                BF1=bayes_factor(post['Pg1'], P0_1), BF2=bayes_factor(post['Pg2'], P0_1),
                BF12=bayes_factor(post['Pg12'], P0_1 ** 2))


def bayes_factor(p, p0):
    """Posterior odds / prior odds for the speed event (vu >= -3,000 ft/min)."""
    p = min(max(float(p), 1e-300), 1 - 1e-16)
    return (p / (1 - p)) / (p0 / (1 - p0))
