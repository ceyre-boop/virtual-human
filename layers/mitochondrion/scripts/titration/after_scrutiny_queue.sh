#!/bin/zsh
# Unattended queue after test-scrutiny run 3 (2026-11-23). Max 2 Octave/Python workers at any time (Mac thermal cap).
# usage: scripts/titration/after_scrutiny_queue.sh [pid-to-wait-for]
# 1) wait for the running Collins cold re-solve (pid) to finish; 2) new Beard-lab model complex III cold-only (rule 4,
# fold near a = 0.013; warm grid archived as _warm.json); 3) retry every cold hole (Collins C1 C3 F1 ANT, Beard-lab C3);
# 4) multistability check, titration harness (accuracy checks; nothing scored without admitted data), scrutiny + exploration.
cd ${0:A:h}/../..
L=predictions/titration_grid/chainlogs
[ -n "$1" ] && while kill -0 $1 2>/dev/null; do sleep 60; done
echo "QUEUE start $(date '+%F %H:%M')"
f=predictions/titration_grid/beardlab_dense_C3.json
[ -f ${f:r}_warm.json ] || mv $f ${f:r}_warm.json
uv run python scripts/titration/octave_chain.py beardlab C3 --cold --jobs 2 >> $L/beardlab_C3_cold.log 2>&1
echo "QUEUE beardlab C3 cold done $(date '+%F %H:%M')"
for k in C1 C3 F1 ANT; do
  uv run python scripts/titration/octave_chain.py collins2016 $k --cold --jobs 2 >> $L/collins2016_${k}_cold.log 2>&1
done
uv run python scripts/titration/octave_chain.py beardlab C3 --cold --jobs 2 >> $L/beardlab_C3_cold.log 2>&1
echo "QUEUE hole retries done $(date '+%F %H:%M')"
uv run python scripts/titration/multistability.py > $L/multistability_after_queue.log 2>&1
uv run python -c "import os; os.cpu_count=lambda: 2
import runpy; runpy.run_path('scripts/titration_test.py', run_name='__main__')" > $L/titration_test_after_queue.log 2>&1
uv run python scripts/test_scrutiny.py > $L/test_scrutiny_after_queue.log 2>&1
uv run python scripts/test_scrutiny_explore.py >> $L/test_scrutiny_after_queue.log 2>&1
echo "QUEUE all done $(date '+%F %H:%M')"
