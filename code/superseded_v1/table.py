import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python -I does not add the script dir
import json
allr = json.load(open('results/real_all.json'))
print('| E | W | H | vu1 median [95%] ft/min | vu2 median [95%] ft/min | a median [95%] g | P_glide 00:19:29 | P_glide 00:19:37 |')
print('|---|---|---|---|---|---|---|---|')
for E in ['E-g','E-t4','E-7']:
  for W in ['W0','W1','W2','W3','W-mix']:
    for H in ['H-wide','H-cond','H-path']:
      s = allr.get(f'{H}|{W}|{E}')
      if not s: print('|',E,'|',W,'|',H,'| MISSING |'); continue
      f = lambda q: '%s [%s, %s]' % tuple(format(int(round(q[i], -1)), ',') for i in (2, 0, 4))
      g = lambda p: ('%.2g' % p) if p >= 1e-12 else '<1e-12'
      print(f"| {E} | {W} | {H} | {f(s['vu1'])} | {f(s['vu2'])} | {s['a_g'][2]:.2f} [{s['a_g'][0]:.2f}, {s['a_g'][4]:.2f}] | {g(s['Pg1'])} | {g(s['Pg2'])} |")
print(json.dumps(allr.get('nuisance')))
