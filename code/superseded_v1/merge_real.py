import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python -I does not add the script dir
import json, glob
allr = {}
for f in sorted(glob.glob('results/real_E-*.json')):
    d = json.load(open(f)); allr.update(d)
try:
    old = json.load(open('results/real_all.json')); old.update(allr); allr = old
except FileNotFoundError:
    pass
json.dump(allr, open('results/real_all.json', 'w'), indent=1)
print(sum('|' in k for k in allr), 'cells')
