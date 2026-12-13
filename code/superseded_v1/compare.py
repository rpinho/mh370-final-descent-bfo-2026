"""Compare a fresh run (out/results) with the shipped reference (results/)."""
import os, sys, json
ref, new, N = sys.argv[1], sys.argv[2], int(sys.argv[3])
a, b = json.load(open(f'{ref}/real_all.json')), json.load(open(f'{new}/real_all.json'))
cells = sorted(k for k in a if '|' in k)
diff = [k for k in cells if a[k] != b.get(k)]
print(f'real-data cells: {len(cells)} reference, {sum("|" in k for k in b)} fresh, {len(diff)} differ (exact JSON equality)')
for k in diff[:10]:
    print('  differs:', k)
c1 = json.load(open(f'{ref}/c1.json')) == json.load(open(f'{new}/c1.json'))
print('C1 json identical:', c1)
# controls: the first N rows of each per-realisation file must match the reference exactly (same seeds)
bad = 0; tot = 0
for f in sorted(os.listdir(f'{ref}/runs')):
    r = open(f'{ref}/runs/{f}').read().splitlines()[:N]
    p = os.path.join(os.path.dirname(new), 'runs', f)
    n = open(p).read().splitlines()[:N] if os.path.exists(p) else []
    tot += 1; ok = (r == n)
    bad += (not ok)
    if not ok: print('  control rows differ:', f, len(n))
print(f'control files with identical first {N} rows: {tot - bad}/{tot}')
print('REPRODUCED' if (not diff and c1 and bad == 0) else 'NOT REPRODUCED')
