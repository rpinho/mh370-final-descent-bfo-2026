#!/usr/bin/env bash
# Reproduce the v2 (D3-corrected) analysis into a NEW directory and compare it with the shipped results.
# Usage: bash code/run_all.sh                         full (300 gated / 200 diagnostic control realisations)
#        DESCENT_NG=50 DESCENT_ND=20 bash code/run_all.sh   reduced controls (prefix check); real data always full
# Env: PY (default python3; needs numpy, scipy), OUT (default out; must not exist), JOBS (default 4).
# Exits nonzero if a test fails, a cell is missing or short, or the comparison is not exact.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
C="$ROOT/code"; PY="${PY:-python3}"; OUT="${OUT:-$ROOT/out}"; JOBS="${JOBS:-4}"
if [ -e "$OUT" ]; then echo "refusing to reuse existing $OUT (use a clean directory)"; exit 1; fi
mkdir -p "$OUT/results" "$OUT/runs"; cd "$OUT" || exit 1
"$PY" -I -c "import sys, numpy, scipy; print('python', sys.version.split()[0], 'numpy', numpy.__version__, 'scipy', scipy.__version__)" > results/ENV.txt
fail=0
echo "== unit tests"
"$PY" -I -W ignore -c "import sys; sys.path.insert(0, '$C'); import test_c1 as t; t.test_gate_path(); t.test_bias(); t.test_table9(); print('test_c1 PASS')" || fail=1
"$PY" -I -W ignore "$C/test_closure.py" || fail=1
"$PY" -I -W ignore "$C/test_table9.py" || fail=1
echo "== C1 replication"
"$PY" -I -W ignore "$C/c1_replication.py" > runs/log_c1.txt || fail=1
echo "== controls"
"$PY" -I -c "import sys; sys.path.insert(0, '$C'); import cells_v2 as K
for c in K.CONTROLS: print(*c[:9])" > runs/cells.txt
while read -r mode wt wi h et ei n seed rho; do
  ( for try in $(seq 1 12); do "$PY" -I -W ignore "$C/controls.py" $mode $wt $wi $h $et $ei $n $seed runs $rho >> runs/log_controls.txt 2>&1 && break; done ) &
  while (( $(jobs -rp | wc -l) >= JOBS )); do sleep 2; done
done < runs/cells.txt
wait
"$PY" -I -W ignore "$C/analyze_controls.py" runs results/controls.json > runs/log_analyze.txt || { echo "controls incomplete"; fail=1; }
echo "== real data"
for E in E-g E-t4 E-7; do for W in W0 W1 W1c W2 W3 W-mix; do
  ( for try in $(seq 1 12); do "$PY" -I -W ignore "$C/real.py" $E $W results >> runs/log_real_${E}_${W}.txt 2>&1 && break; done ) &
  while (( $(jobs -rp | wc -l) >= JOBS )); do sleep 2; done
done; done
wait
"$PY" -I -W ignore "$C/table.py" results "$ROOT/results_superseded_v1/real_all.json" || { echo "real-data cells missing"; fail=1; }
echo "== compare with shipped results"
"$PY" -I -W ignore "$C/compare.py" "$ROOT" "$OUT" || fail=1
exit $fail
