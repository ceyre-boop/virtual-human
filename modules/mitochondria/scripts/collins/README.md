# Collins et al. (Beard-lab) model, reality check only

Third-party MATLAB (MIT): https://github.com/beards-lab/mitochondrial-carb-tca-oxphos. Not vendored. To reproduce:

```
git clone --depth 1 https://github.com/beards-lab/mitochondrial-carb-tca-oxphos src
# instrumented copy: activity multipliers (default 1) on ETC1/3/4, F1F0, ANT, leak; nothing else changed
sed -e 's/^function \[f,J\] = dXdT(~,x,T,BX,K_BX,Pflag,x_ATPase)/function [f,J] = dXdT_scaled(~,x,T,BX,K_BX,Pflag,x_ATPase)\nglobal MS;/' \
    -e 's/^ETC1Activity = 0.27496e-3 ;/ETC1Activity = 0.27496e-3 * MS.C1;/' \
    -e 's/^ETC3_activity = 0.77134e-3;/ETC3_activity = 0.77134e-3 * MS.C3;/' \
    -e 's/^ETC4_activity = 3.25e-3 ;/ETC4_activity = 3.25e-3 * MS.C4;/' \
    -e 's/^x_ANT = 0.50092;/x_ANT = 0.50092 * MS.ANT;/' \
    -e 's/^x_HLE = HLE\*5571.8 ;/x_HLE = HLE*5571.8 * MS.Hle;/' \
    -e 's/^J_F1F0ATPASE_im_to_matrix = (k1_F1F0/J_F1F0ATPASE_im_to_matrix = MS.F1*(k1_F1F0/' src/dXdT.m > dXdT_scaled.m
cp scripts/collins/setup.m scripts/collins/drive.m .
octave --no-gui --eval "addpath(pwd); addpath([pwd '/src']); drive"
```
Octave's `ode15s` (IDA) fails on this model, so the driver uses `lsode` (stiff BDF, rtol 1e-8). Results depend on the solver; treat them as one run, not a reference. Takes about 25 minutes. Output of the 2026-10-28 run: `predictions/collins2016_reality_check.json`.
