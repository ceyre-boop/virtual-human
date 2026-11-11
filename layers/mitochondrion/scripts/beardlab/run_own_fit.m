% Reproduce the Beard-lab model's own time-course fits for one experiment under Octave (zero tuning, model files untouched).
% Env: BL_REPO (clone dir), BL_CSV_DIR (xlsx dumped by dump_xlsx.py), BL_DOI (experiment index), BL_OUT (output dir).
% The simulation block of maincode.m (setup, State 1/2/3 runs, flux and electrode post-processing) is evaluated as published;
% only the doi line is replaced by BL_DOI and the plotting that follows it is skipped. Shims: shims/*.m (see MODELS.md).
global BL_CSV_DIR
repo = getenv('BL_REPO'); BL_CSV_DIR = getenv('BL_CSV_DIR'); doi_env = getenv('BL_DOI'); outdir = getenv('BL_OUT');
here = fileparts(mfilename('fullpath'));
addpath(fullfile(here, 'shims')); addpath(repo); cd(repo);
Load_Data;
txt = fileread('maincode.m');
cut = strfind(txt, '% experiments not in doi');
txt = txt(1:cut(1)-1);
txt = regexprep(txt, '\n(doi = \[1 2 3 4 7 8[^\n]*)', ['\n% ORIGINAL: $1\ndoi = [' doi_env '];'], 'once');
tmp = [tempname() '_maincode_sim.m'];
fid = fopen(tmp, 'w'); fwrite(fid, txt); fclose(fid);
tic; run(tmp); wall = toc;
i = str2double(doi_env);
tm = tsim_ox{i}; Jm = J_o2_el{i};          % nmol O2 / min / UCS (the units of the plotted data)
eval(sprintf('Jd = J_%02d; td = tJ_%02d;', i, i));
lo = 100; hi = 600;                           % the window plotted in the published figures
mk = td >= lo & td <= hi & ~isnan(Jd);
Jmi = interp1(tm, Jm, td(mk)); d = Jmi - Jd(mk);
rmse = sqrt(mean(d.^2)); nr = rmse / mean(Jd(mk));
res = struct('exp', i, 'J_rmse', rmse, 'J_nrmse', nr, 'J_data_mean', mean(Jd(mk)), 'n', nnz(mk), 'wall_s', wall);
if exist(sprintf('N_%02d', i), 'var')
  eval(sprintf('Nd = N_%02d; tNd = tN_%02d;', i, i));
  mk2 = tNd >= lo & tNd <= hi & ~isnan(Nd);
  Nmi = interp1(tsim_N{i}, Nr_sim{i}, tNd(mk2)); dn = Nmi(:) - Nd(mk2);
  res.N_rmse = sqrt(mean(dn.^2)); res.N_nrmse = res.N_rmse / mean(Nd(mk2)); res.N_n = nnz(mk2);
end
save('-text', fullfile(outdir, sprintf('ownfit_%02d.txt', i)), 'res');
disp(res);
