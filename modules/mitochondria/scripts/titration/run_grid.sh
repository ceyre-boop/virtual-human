#!/bin/zsh
# Precompute the Octave engines' state-3 JO2 on a fixed activity grid (zero tuning), 10 processes at a time.
# Output: predictions/titration_grid/raw/<engine>_<key>_<mult>.txt ; collected by scripts/titration/collect_grid.py
cd ${0:A:h}/../..
GRID=(0.5 0.2 0.1 0.05 0.02 0.01 0.005)
{ for e in beardlab collins2016; do echo "$e control 1"; for k in C1 C3 C4 F1 ANT; do for m in $GRID; do echo "$e $k $m"; done; done; done; } | \
  xargs -P 10 -L 1 zsh -c 'f=predictions/titration_grid/raw/$0_$1_$2.txt; [ -s $f ] && grep -q "^JO2" $f && exit 0; octave --no-gui --eval "addpath(\"$PWD/scripts/titration\"); titration_point(\"$0\",\"$1\",$2)" > $f 2>&1'
echo ALLDONE
