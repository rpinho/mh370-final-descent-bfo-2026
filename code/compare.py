"""Compare a fresh run with the shipped reference. Usage: compare.py REF_DIR NEW_DIR
REF_DIR/NEW_DIR each contain results/ and runs/. Exact mode: JSON equality of every real-data cell and the nuisance
block, byte equality of c1.json, and equality of the first n rows of every control file (n = rows in the fresh file).
Exit 1 on any difference or missing item."""
import os, sys, json
ref, new = sys.argv[1], sys.argv[2]
ok = True
a = json.load(open(f'{ref}/results/real_all.json')); b = json.load(open(f'{new}/results/real_all.json'))
keys = sorted(a)
diff = [k for k in keys if a[k] != b.get(k)]
print(f'real-data entries (cells + nuisance): {len(keys)} reference, {len(b)} fresh, {len(diff)} differ')
for k in diff[:10]: print('  differs:', k)
ok &= not diff and len(b) == len(a)
c1 = open(f'{ref}/results/c1.json', 'rb').read() == open(f'{new}/results/c1.json', 'rb').read()
print('c1.json byte-identical:', c1); ok &= c1
nf = nbad = 0
for f in sorted(os.listdir(f'{ref}/runs')):
    if not f.endswith('.jsonl'): continue
    p = f'{new}/runs/{f}'
    n = open(p).read().splitlines() if os.path.exists(p) else []
    r = open(f'{ref}/runs/{f}').read().splitlines()[:len(n)]
    nf += 1
    if not n or r != n:
        nbad += 1; print('  control rows differ or missing:', f, len(n))
print(f'control files whose fresh rows equal the reference prefix: {nf - nbad}/{nf}')
ok &= nbad == 0
print('REPRODUCED' if ok else 'NOT REPRODUCED')
sys.exit(0 if ok else 1)
