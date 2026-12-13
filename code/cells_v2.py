"""The v2 (D3) control and real-data cell lists, shared by the runner, the validator and the analysis."""
import os
NG = int(os.environ.get("DESCENT_NG", 300))   # gated cells (frozen design cells; frozen size was 500, cut for machine load, see FREEZE_AMENDMENTS D3)
ND = int(os.environ.get("DESCENT_ND", 200))   # diagnostic cells
CONTROLS = [  # mode, W_true, W_inf, H, E_true, E_inf, N, seed, rho, gated
    *[('prior', w, w, h, 'E-g', 'E-g', NG, 10 + i, 0.0, True) for i, (w, h) in enumerate(
        [(w, h) for w in ('W0', 'W1', 'W2') for h in ('H-wide', 'H-cond')])],
    *[('level', w, w, h, 'E-g', 'E-g', NG, 20 + i, 0.0, True) for i, (w, h) in enumerate(
        [(w, h) for w in ('W0', 'W1') for h in ('H-wide', 'H-cond')])],
    ('prior', 'W3', 'W3', 'H-cond', 'E-g', 'E-g', ND, 31, 0.0, False),
    ('prior', 'W-mix', 'W-mix', 'H-cond', 'E-g', 'E-g', ND, 32, 0.0, False),
    ('prior', 'W1c', 'W1c', 'H-cond', 'E-g', 'E-g', ND, 33, 0.0, False),
    ('prior', 'W1c', 'W1', 'H-cond', 'E-g', 'E-g', ND, 34, 0.0, False),
    ('prior', 'W2', 'W-mix', 'H-cond', 'E-g', 'E-g', ND, 35, 0.0, False),
    ('prior', 'W3', 'W-mix', 'H-cond', 'E-g', 'E-g', ND, 36, 0.0, False),
    ('prior', 'W0', 'W0', 'H-cond', 'E-g', 'E-g', ND, 37, 0.5, False),
    ('prior', 'W0', 'W0', 'H-cond', 'E-t4', 'E-g', ND, 38, 0.0, False),
    ('glide', 'W0', 'W0', 'H-cond', 'E-g', 'E-g', ND, 39, 0.0, False),
    ('glide', 'W-mix', 'W-mix', 'H-cond', 'E-g', 'E-g', ND, 40, 0.0, False),
]

def ctrl_file(c):
    mode, wt, wi, h, et, ei, n, seed, rho, g = c
    return f'{mode}_{wt}-{wi}_{h}_{et}-{ei}_r{rho:g}.jsonl'

E_LIST = ['E-g', 'E-t4', 'E-7']
W_LIST = ['W0', 'W1', 'W1c', 'W2', 'W3', 'W-mix']
H_LIST = ['H-wide', 'H-cond', 'H-path']
USE = {'both': (True, True), 'req-only': (True, False), 'ack-only': (False, True)}

def real_keys(E, W):
    keys = [f'{H}|{W}|{E}|{u}' for H in H_LIST for u in USE]
    if E == 'E-g':
        keys += [f'H-cond|{W}|E-g|both|bank{s}' for s in (17, 27)] + [f'H-cond|{W}|E-g|both|step50']
        if W == 'W0':
            keys += ['H-cond|W0|E-g|both|sigbto29', 'neither|prior-only']
    return keys
