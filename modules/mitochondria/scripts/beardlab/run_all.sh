#!/bin/zsh
# Run the reality-check rows and every own-fit experiment, 10 at a time (Octave, single-threaded each). Takes tens of minutes.
cd $HOME/Mitochondria-
{ for r in control C1 C3 C4 F1 ANT Hle; do echo "rc $r"; done; for i in 1 2 3 4 7 8 17 18 19 20 21 22 25 26 35 36 37 38; do echo "fit $i"; done; } | \
  xargs -P 10 -L 1 zsh -c 'if [ $0 = rc ]; then octave --no-gui --eval "addpath(\"$HOME/Mitochondria-/scripts/beardlab\"); reality_check(\"$1\")" > predictions/beardlab/reality_$1.log 2>&1; else scripts/beardlab/run_one.sh $1; fi'
echo ALLDONE
