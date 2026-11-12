#!/bin/zsh
# Build dXdT_scaled.m from the unmodified clone: activity multipliers MS.* (default 1) on the five steps and the leak. Nothing else changes.
# Parameter names (dXdT.m @ de0d991): C1=ETC1Activity, C3=ETC3_activity, C4=ETC4_activity, F1=J_F1F0ATPASE_im_to_matrix rate (k1_F1F0 term),
# ANT=x_ANT, Hle=x_HLE (the GHK proton-leak scale).
SRC=$HOME/external/mitochondrial-carb-tca-oxphos/dXdT.m
OUT=${1:-$HOME/Mitochondria-/scripts/beardlab/build}
mkdir -p $OUT
sed -e 's/^function \[f,J\] = dXdT(~,x,T,BX,K_BX,Pflag,x_ATPase)/function [f,J] = dXdT_scaled(~,x,T,BX,K_BX,Pflag,x_ATPase)\nglobal MS;/' \
    -e 's/^ETC1Activity = 0.00032482812;/ETC1Activity = 0.00032482812 * MS.C1;/' \
    -e 's/^ETC3_activity = 0.0022456343;/ETC3_activity = 0.0022456343 * MS.C3;/' \
    -e 's/^ETC4_activity = 0.00335;/ETC4_activity = 0.00335 * MS.C4;/' \
    -e 's/^x_ANT = 0.19866854;/x_ANT = 0.19866854 * MS.ANT;/' \
    -e 's/^x_HLE = 5414.6855\*HLE ;/x_HLE = 5414.6855*HLE * MS.Hle;/' \
    -e 's/^J_F1F0ATPASE_im_to_matrix = (k1_F1F0/J_F1F0ATPASE_im_to_matrix = MS.F1*(k1_F1F0/' $SRC > $OUT/dXdT_scaled.m
diff <(cat $SRC) $OUT/dXdT_scaled.m | grep -c '^>'
