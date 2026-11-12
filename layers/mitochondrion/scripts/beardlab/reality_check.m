% Six-row reality check on the Beard-lab model (zero tuning), state 3 of the repo's own protocol-style clamp.
% Buffer clamped: ATP 10 uM, ADP 1.3 mM, Pi 10 mM, pH 7.1, K 150 mM, Mg 5 mM, O2 26 uM (buffer, IM, matrix), pyruvate 5 mM + malate 2 mM
% (the conditions of model/gates/reality_check.py; ATP 10 uM as for Wu). Rows: step at 5% activity must cut JO2 by > 50%; leak x20 must raise it by > 20%.
% Solver: lsode (stiff BDF, rtol 1e-8), x clipped at 0 on states 1:62,70,71 (the model's own NonNegative list). J(17)/2 is JO2 as in maincode.m.
function reality_check(rowsel)
  here = fileparts(mfilename('fullpath')); addpath(fullfile(here, 'build')); addpath([getenv('HOME') '/external/mitochondrial-carb-tca-oxphos']);
  repo = [getenv('HOME') '/external/mitochondrial-carb-tca-oxphos']; cd(repo);
  txt = fileread('maincode.m'); cut = strfind(txt, '%% Simulations'); eval(txt(1:cut(1)-1));   % setup, x0, T, BX, K_BX as published
  base = struct('C1', 1, 'C3', 1, 'C4', 1, 'F1', 1, 'ANT', 1, 'Hle', 1);
  keys = {'C1', 'C3', 'C4', 'F1', 'ANT', 'Hle'}; pct = [0.05 0.05 0.05 0.05 0.05 20];
  out = fopen(sprintf('%s/predictions/beardlab/reality_row_%s%s.txt', [getenv('HOME') '/Mitochondria-'], rowsel, getenv('BL_SUFFIX')), 'w');
  if strcmp(rowsel, 'control'), ms = base; else
    k = find(strcmp(keys, rowsel)); ms = base; ms.(rowsel) = pct(k); end
  [j, jprev, flag] = state3(ms, x0, T, BX, K_BX);
  fprintf(out, 'row %s JO2 %.8g JO2_prev %.8g settled_rel_diff %.3g\n', rowsel, j, jprev, abs(j - jprev) / max(abs(j), 1e-30)); fclose(out);
end
function y = nn(x), y = x(:); y([1:62 70 71]) = max(y([1:62 70 71]), 0); end
function [jo2, jp, flag] = state3(ms, x0, T, BX, K_BX)
  global MS XA; MS = ms; flag = 0; XA = str2double(getenv('BL_ATPASE')); if isnan(XA), XA = 0.5e-6; end   % ATPase argument: default 0.5e-6 as maincode.m uses for experiments >= 3 (0 only for experiments 1-2); set BL_ATPASE=0 to reproduce the first run (identical to 8 digits, see MODELS.md)
  cidx = [27 28 29 46:53 34 45 57:59];   % buffer ATP, ADP, Pi; buffer substrates; O2 x3; H, Mg, K in buffer (state map in dXdT.m header)
  cval = zeros(1, numel(cidx));
  cval(1) = 1e-5; cval(2) = 1.3e-3; cval(3) = 10e-3;
  cval(4:10) = 1e-12; cval(4) = 5e-3; cval(10) = 2e-3;   % 46 pyruvate 5 mM, 52 malate 2 mM, others ~0
  cval(11) = 26e-6; cval(12) = 26e-6; cval(13) = 26e-6;
  cval(14) = 10^-7.1; cval(15) = 5e-3; cval(16) = 0.15;
  lsode_options('integration method', 'stiff'); lsode_options('relative tolerance', 1e-8); lsode_options('absolute tolerance', 1e-12);
  F1 = @(x, t) dXdT_scaled(t, nn(x), T, BX, K_BX, 0, XA);
  X1 = lsode(F1, x0(:), [-60 -10 -1 0]);
  x = X1(end, :)'; x(cidx) = cval;
  F2 = @(x, t) clampf(x, t, cidx, cval, T, BX, K_BX);
  X = lsode(F2, x, [0 5 20 60 150 300 600 900]);
  xe = X(end, :)'; xe(cidx) = cval; [~, J] = dXdT_scaled(0, nn(xe), T, BX, K_BX, 0, XA); jo2 = J(17) / 2;
  pv = X(end-1, :)'; pv(cidx) = cval; [~, Jp] = dXdT_scaled(0, nn(pv), T, BX, K_BX, 0, XA); jp = Jp(17) / 2;
end
function r = clampf(x, t, cidx, cval, T, BX, K_BX)
  global XA;
  x(cidx) = cval;
  [f, ~] = dXdT_scaled(t, nn(x), T, BX, K_BX, 0, XA);
  r = f(:); r(cidx) = 0;
end
