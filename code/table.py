"""v2 tables and validation. Usage: table.py RESULTDIR [V1_REAL_ALL]. Merges per-pair JSON into real_all.json,
writes real_table.md, exits 2 if any expected cell is missing."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json, glob
import cells_v2 as C

rd = sys.argv[1]
v1 = json.load(open(sys.argv[2])) if len(sys.argv) > 2 and os.path.exists(sys.argv[2]) else None
allr, missing = {}, []
for E in C.E_LIST:
    for W in C.W_LIST:
        f = os.path.join(rd, f'real_{E}_{W}.json')
        d = json.load(open(f)) if os.path.exists(f) else {}
        for k in C.real_keys(E, W):
            if k in d: allr[k] = d[k]
            else: missing.append(k)
        if 'nuisance' in d: allr['nuisance'] = d['nuisance']
if 'nuisance' not in allr: missing.append('nuisance')
with open(os.path.join(rd, 'real_all.json.tmp'), 'w') as f:
    json.dump(allr, f, indent=1)
os.replace(os.path.join(rd, 'real_all.json.tmp'), os.path.join(rd, 'real_all.json'))

def cls(p):
    return 'compatible' if p >= 0.05 else ('disfavoured' if p >= 1e-3 else 'strongly disfavoured')
def g(p):
    if p == 0: return 'underflow'
    return ('%.2g' % p) if p >= 1e-12 else '<1e-12'
def bf(p, b):
    # p == 0 means the probability underflowed; the BF printed by the code then comes from the 1e-300 floor
    return 'underflow' if p == 0 else '%.2g' % b
def f(q):
    return '%s [%s, %s]' % tuple(format(int(round(q[i], -1)), ',') for i in (2, 0, 4))
L = []
L.append('# v2 (D3-corrected) real-data posteriors\n')
L.append('Speed event = vu >= -3,000 ft/min (includes level flight and climb; it is not a statement about intent). Prior probability of the event at one time: 9,000/41,000 = 0.2195; at both times 0.0482. BF = posterior odds / prior odds. All probabilities are conditional on the forward model (normal nav-fed compensation, i.e. valid ADIRU track and speed) and on the stated priors.\n')
L.append('## Both BFOs used: all cells\n')
L.append('| E | W | H | vu1 median [95%] ft/min | vu2 median [95%] ft/min | a median [95%] g | P1 | P2 | P12 |')
L.append('|---|---|---|---|---|---|---|---|---|')
for E in C.E_LIST:
    for W in C.W_LIST:
        for H in C.H_LIST:
            s = allr.get(f'{H}|{W}|{E}|both')
            if s is None: L.append(f'| {E} | {W} | {H} | MISSING |'); continue
            L.append(f"| {E} | {W} | {H} | {f(s['vu1'])} | {f(s['vu2'])} | {s['a_g'][2]:.2f} [{s['a_g'][0]:.2f}, {s['a_g'][4]:.2f}] | {g(s['Pg1'])} | {g(s['Pg2'])} | {g(s['Pg12'])} |")
L.append('\n## Which BFO is used (H-cond only: 36 of the 108 single-burst cells; all 108 are in real_all.json)\n')
L.append('"underflow" means the probability underflowed to zero in floating point; its Bayes factor is then not computed.\n')
L.append('| E | W | BFOs used | vu1 median [95%] | vu2 median [95%] | P1 (BF1) | P2 (BF2) | P12 (BF12) |')
L.append('|---|---|---|---|---|---|---|---|')
for E in C.E_LIST:
    for W in C.W_LIST:
        for u in C.USE:
            s = allr.get(f'H-cond|{W}|{E}|{u}')
            if s is None: continue
            L.append(f"| {E} | {W} | {u} | {f(s['vu1'])} | {f(s['vu2'])} | {g(s['Pg1'])} ({bf(s['Pg1'], s['BF1'])}) | {g(s['Pg2'])} ({bf(s['Pg2'], s['BF2'])}) | {g(s['Pg12'])} ({bf(s['Pg12'], s['BF12'])}) |")
s = allr.get('neither|prior-only')
if s:
    L.append(f"| any | any | neither (prior only) | {f(s['vu1'])} | {f(s['vu2'])} | {g(s['Pg1'])} | {g(s['Pg2'])} | {g(s['Pg12'])} |")
L.append('\n## Numerical checks (E-g, H-cond, both): bank replicates (seeds 7/17/27) and grid step 50\n')
L.append('| W | P1 seed 7 / 17 / 27 | P1 step 50 | vu1 median 7 / 17 / 27 / step50 | a median 7 / 17 / 27 |')
L.append('|---|---|---|---|---|')
for W in C.W_LIST:
    a, b, c_, d = (allr.get(f'H-cond|{W}|E-g|both'), allr.get(f'H-cond|{W}|E-g|both|bank17'),
                   allr.get(f'H-cond|{W}|E-g|both|bank27'), allr.get(f'H-cond|{W}|E-g|both|step50'))
    if None in (a, b, c_, d): continue
    L.append(f"| {W} | {g(a['Pg1'])} / {g(b['Pg1'])} / {g(c_['Pg1'])} | {g(d['Pg1'])} | {a['vu1'][2]:.0f} / {b['vu1'][2]:.0f} / {c_['vu1'][2]:.0f} / {d['vu1'][2]:.0f} | {a['a_g'][2]:.3f} / {b['a_g'][2]:.3f} / {c_['a_g'][2]:.3f} |")
s = allr.get('H-cond|W0|E-g|both|sigbto29')
if s:
    L.append(f"\nH-cond with the DSTG 29 µs BTO sigma at 00:11 (W0, E-g): vu1 {f(s['vu1'])}, P1 {g(s['Pg1'])}.")
if v1:
    L.append('\n## Change from v1 (superseded, 180-degree error at 00:11 and -3,050 effective cutoff): first-burst speed event\n')
    L.append('| E | W | H | P1 v1 | class v1 | P1 v2 | class v2 |')
    L.append('|---|---|---|---|---|---|---|')
    for E in C.E_LIST:
        for W in ['W0', 'W1', 'W2', 'W3', 'W-mix']:
            for H in C.H_LIST:
                o, n = v1.get(f'{H}|{W}|{E}'), allr.get(f'{H}|{W}|{E}|both')
                if not o or not n: continue
                flag = ' **changed**' if cls(o['Pg1']) != cls(n['Pg1']) else ''
                L.append(f"| {E} | {W} | {H} | {g(o['Pg1'])} | {cls(o['Pg1'])} | {g(n['Pg1'])} | {cls(n['Pg1'])}{flag} |")
nu = allr.get('nuisance')
if nu:
    L.append('\nNuisance summaries (2.5/50/97.5%): ' + json.dumps(nu))
open(os.path.join(rd, 'real_table.md'), 'w').write('\n'.join(L) + '\n')
print(len([k for k in allr if '|' in k]), 'cells;', 'missing:', missing[:10])
sys.exit(2 if missing else 0)
