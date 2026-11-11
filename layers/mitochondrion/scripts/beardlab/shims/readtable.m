% SHIM 1 (Octave has no readtable): read an Excel range from a pre-dumped CSV (scripts/beardlab/dump_xlsx.py) and return a struct that table2array unwraps.
% Only the call form used by Load_Data.m is supported: readtable(file, 'Sheet', sheet, 'Range', 'H2:H327', 'ReadVariableNames', false).
function t = readtable(file, varargin)
  global BL_CSV_DIR
  sheet = ''; rng = '';
  for i = 1:2:numel(varargin)
    switch varargin{i}
      case 'Sheet', sheet = varargin{i+1};
      case 'Range', rng = varargin{i+1};
      case 'ReadVariableNames'
      otherwise, error('readtable shim: unsupported option %s', varargin{i});
    end
  end
  [~, stem] = fileparts(file);
  fn = fullfile(BL_CSV_DIR, [stem '__' strrep(sheet, '/', '_') '.csv']);
  if ~exist(fn, 'file'), error('readtable shim: missing %s', fn); end
  tok = regexp(rng, '^([A-Z]+)(\d+):([A-Z]+)(\d+)$', 'tokens'){1};
  c1 = col2n(tok{1}); r1 = str2double(tok{2}); c2 = col2n(tok{3}); r2 = str2double(tok{4});
  lines = strsplit(fileread(fn), "\n");
  A = nan(r2 - r1 + 1, c2 - c1 + 1);
  for r = r1:min(r2, numel(lines))
    f = strsplit(lines{r}, "\t", 'CollapseDelimiters', false);
    for c = c1:min(c2, numel(f))
      v = str2double(f{c});
      A(r - r1 + 1, c - c1 + 1) = v;
    end
  end
  t.data = A;
end
function n = col2n(s)
  n = 0; for k = 1:numel(s), n = n * 26 + (s(k) - 'A' + 1); end
end
