#!/usr/bin/env bash
# Reproduce everything into out/ (the shipped results/ stay untouched as the reference).
# Usage: bash code/run_all.sh            (full: 500 realisations per control cell)
#        N=100 bash code/run_all.sh      (reduced controls; real-data cells are always full)
# PY defaults to python3; needs numpy and scipy.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PY="${PY:-python3}"
N="${N:-500}"
JOBS="${JOBS:-5}"
mkdir -p "$ROOT/out/results" "$ROOT/out/runs"
cd "$ROOT/out"
C="$ROOT/code"

echo "== C1a forward-model unit tests (lane model, Ashton Tables 3 and 9)"
"$PY" -I -W ignore -c "import sys; sys.path.insert(0, '$C'); import test_c1 as t; t.test_gate_path(); t.test_bias(); t.test_table9(); print('test_c1 PASS')" || exit 1

echo "== C1 replication of Holland"
"$PY" -I -W ignore "$C/c1_replication.py" > runs/log_c1.txt || exit 1

echo "== C2/C3 controls, N=$N per cell"
cells=(
 "prior W0 H-wide E-g E-g 1" "prior W0 H-cond E-g E-g 2" "prior W1 H-wide E-g E-g 3" "prior W1 H-cond E-g E-g 4"
 "prior W2 H-wide E-g E-g 5" "prior W2 H-cond E-g E-g 6"
 "level W0 H-wide E-g E-g 7" "level W0 H-cond E-g E-g 8" "level W1 H-wide E-g E-g 9" "level W1 H-cond E-g E-g 10"
 "prior W1 H-cond E-t4 E-g 11" "prior W0 H-cond E-t4 E-g 12"
 "glide W0 H-cond E-g E-g 13" "glide W1 H-cond E-g E-g 14" "glide W2 H-cond E-g E-g 15")
i=0
for c in "${cells[@]}"; do
  set -- $c
  ( for try in 1 2 3 4 5; do "$PY" -I -W ignore "$C/controls.py" $1 $2 $3 $4 $5 "$N" $6 >> runs/log_controls.txt 2>&1 && break; done ) &
  i=$((i+1)); if (( i % JOBS == 0 )); then wait; fi
done
wait
"$PY" -I -W ignore "$C/analyze_controls.py" > runs/log_analyze.txt

echo "== real data: 3 noise models x 5 warm-up readings x 3 horizontal priors"
for E in E-g E-t4 E-7; do for W in W0 W1 W2 W3 W-mix; do
  for try in 1 2 3 4 5 6; do
    "$PY" -I -W ignore "$C/real.py" $E 100000 $W >> runs/log_real.txt 2>&1; rc=$?
    "$PY" -I -W ignore "$C/merge_real.py" > /dev/null
    [ $rc -eq 0 ] && break
  done
done; done
"$PY" -I -W ignore "$C/table.py" > results/real_table.md
"$PY" -I -W ignore "$C/compare.py" "$ROOT/results" "$ROOT/out/results" "$N"
