#!/bin/zsh
# usage: scripts/beardlab/run_one.sh <experiment index>   (needs the CSV dump from dump_xlsx.py)
export BL_REPO=$HOME/external/mitochondrial-carb-tca-oxphos
export BL_CSV_DIR=${BL_CSV_DIR:-/private/tmp/claude-501/-Users-taboost-Mitochondria-/237d7721-8453-46bc-bdd6-f8946564cb10/scratchpad/bl_csv}
export BL_OUT=$HOME/Mitochondria-/predictions/beardlab
export BL_DOI=$1
mkdir -p $BL_OUT
cd $HOME/Mitochondria- && octave --no-gui scripts/beardlab/run_own_fit.m > $BL_OUT/ownfit_$1.log 2>&1
