% SHIM 3: Octave's ode15s (IDA) fails on this model (see scripts/collins/README.md), so ode15s is replaced by lsode (stiff BDF, rtol 1e-8 abstol 1e-12).
% SHIM 4: odeset 'NonNegative' is not honoured by lsode; the right-hand side sees max(x,0) on the listed states (same effect as the clip in scripts/collins/drive.m).
% Output times: every 1 s from tspan(1) to tspan(2) (ode15s returns adaptive steps; the model code only interpolates them afterwards).
function [t, x] = ode15s(f, tspan, x0, opts, varargin)
  nn = [];
  if ~isempty(opts) && isfield(opts, 'NonNegative'), nn = opts.NonNegative; end
  if numel(tspan) == 2, t = (tspan(1):1:tspan(2))'; if t(end) < tspan(2), t(end+1,1) = tspan(2); end
  else t = tspan(:); end
  lsode_options('integration method', 'stiff'); lsode_options('relative tolerance', 1e-8); lsode_options('absolute tolerance', 1e-12);
  lsode_options('maximum order', 5);
  g = @(y, tt) rhs(f, y, tt, nn, varargin);
  x = lsode(g, x0(:), t);
end
function r = rhs(f, y, tt, nn, extra)
  y = y(:); y(nn) = max(y(nn), 0);
  try
    r = f(tt, y, extra{:}); r = r(:);
  catch err
    fprintf('ode15s shim: RHS error at t=%g: %s\n', tt, err.message); rethrow(err);
  end
end
