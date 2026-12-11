#!/bin/zsh
# Phase 2 of the dense Octave grids, capped at 2 concurrent Octave processes (Mac thermal limit, 2026-11-13).
# 1) warm chains add the new levels (resume: existing levels are skipped); 2) Collins steps flagged by
# multistability.py are re-solved cold (warm results kept as <engine>_dense_<step>_warm.json).
cd ${0:A:h}/../..
FLAGGED=(${=FLAGGED:-C1 C3 F1 ANT})
{ for k in C1 C3 C4 F1 ANT; do echo "beardlab $k"; done; echo "collins2016 C4"; } | \
  xargs -P 2 -L 1 zsh -c 'uv run python scripts/titration/octave_chain.py $0 $1 >> predictions/titration_grid/chainlogs/$0_$1.log 2>&1'
for k in $FLAGGED; do
  f=predictions/titration_grid/collins2016_dense_$k.json
  [ -f ${f:r}_warm.json ] || mv $f ${f:r}_warm.json
  uv run python scripts/titration/octave_chain.py collins2016 $k --cold --jobs 2 >> predictions/titration_grid/chainlogs/collins2016_${k}_cold.log 2>&1
done
echo FINISHDONE
