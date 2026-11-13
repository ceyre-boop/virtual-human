% One state-3 point for the Gate 1 titration harness: JO2 with one activity multiplier changed (zero tuning).
% usage: octave --no-gui --eval "addpath('<repo>/scripts/titration'); titration_point('beardlab'|'collins2016', 'C1', 0.2)"
% Optional: xin = ascii file with a settled state to warm-start from (skips the cold pre-equilibration); xout = file to
% save the final state to. Prints "JO2 <value> PREV <value>". Conditions and solver are exactly those of the engine's reality-check driver
% (scripts/beardlab/reality_check.m, scripts/collins/drive.m); only the multiplier differs.
function titration_point(variant, key, mult, xin, xout)
  if nargin < 4, xin = ''; end
  if nargin < 5, xout = ''; end
  if ischar(mult), mult = str2double(mult); end
  root = fileparts(fileparts(fileparts(mfilename('fullpath'))));
  base = struct('C1', 1, 'C3', 1, 'C4', 1, 'F1', 1, 'ANT', 1, 'Hle', 1);
  ms = base; if ~strcmp(key, 'control'), ms.(key) = mult; end
  switch variant
    case 'beardlab'
      repo = [getenv('HOME') '/external/mitochondrial-carb-tca-oxphos'];   % commit de0d991
      addpath(fullfile(root, 'scripts', 'beardlab', 'build')); addpath(repo); cd(repo);
      txt = fileread('maincode.m'); cut = strfind(txt, '%% Simulations'); eval(txt(1:cut(1)-1));
      nnidx = [1:62 70 71]; xa = 0.5e-6; tend = [0 5 20 60 150 300 600 900];
    case 'collins2016'
      repo = [getenv('HOME') '/external/collins2016-src'];                  % commit 3ecca6b
      addpath(fullfile(root, 'scripts', 'collins', 'build')); addpath(repo); cd(repo);
      run(fullfile(root, 'scripts', 'collins', 'setup.m'));
      nnidx = 1:62; xa = 0; tend = [0 5 20 60 150 300 600];
    otherwise
      error('unknown variant %s', variant);
  end
  global MS; MS = ms;
  nn = @(x) clip(x, nnidx);
  cidx = [27 28 29 46:53 34 45 57:59];
  cval = zeros(1, numel(cidx));
  cval(1) = 1e-5; cval(2) = 1.3e-3; cval(3) = 10e-3;
  cval(4:10) = 1e-12; cval(4) = 5e-3; cval(10) = 2e-3;
  cval(11) = 26e-6; cval(12) = 26e-6; cval(13) = 26e-6;
  cval(14) = 10^-7.1; cval(15) = 5e-3; cval(16) = 0.15;
  lsode_options('integration method', 'stiff'); lsode_options('relative tolerance', 1e-8); lsode_options('absolute tolerance', 1e-12);
  if isempty(xin)
    X1 = lsode(@(x, t) dXdT_scaled(t, nn(x), T, BX, K_BX, 0, xa), x0(:), [-60 -10 -1 0]);
    x = X1(end, :)';
  else
    x = load(xin); x = x(:);   % warm start: settled state of the neighbouring activity
  end
  x(cidx) = cval;
  X = lsode(@(x, t) clamped(x, t, cidx, cval, nn, T, BX, K_BX, xa), x, tend);
  xe = X(end, :)'; xe(cidx) = cval; [~, J] = dXdT_scaled(0, nn(xe), T, BX, K_BX, 0, xa);
  pv = X(end-1, :)'; pv(cidx) = cval; [~, Jp] = dXdT_scaled(0, nn(pv), T, BX, K_BX, 0, xa);
  if ~isempty(xout), xs = xe; save('-ascii', '-double', xout, 'xs'); end
  printf('JO2 %.10g PREV %.10g\n', J(17) / 2, Jp(17) / 2);
end
function y = clip(x, idx), y = x(:); y(idx) = max(y(idx), 0); end
function r = clamped(x, t, cidx, cval, nn, T, BX, K_BX, xa)
  x(cidx) = cval; [f, ~] = dXdT_scaled(t, nn(x), T, BX, K_BX, 0, xa); r = f(:); r(cidx) = 0;
end
