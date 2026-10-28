%% Setting up simulation

% Set temperature
T = 37;
% Set proton buffer sizes
BX(1) = 0.10;       % matrix
BX(2) = 100;     % buffer
BX(3) = 100;     % intermembrane space DAB
% Proton buffer binding constant(s)
K_BX(1) = 1e-7; % DAB
K_BX(2) = 10^(-7.2);
K_BX(3) = 10^(-7.2);
% Setting physical parameters for computing the graphs
rho_m = 3.6697e-6;  % (l mito) (mg protein)^{-1}
VRegion_matrix = 0.001; % [=] l mito (l cuvette)^{-1} 

% defining total pools
NADtot = 3.0e-3; % NAD + NADH
NADPtot = 0.60e-3; % NADP + NADPH
Qtot = 2.0e-3; % coenzyme Q, corresponds to 10e-3 mol/(L lipid) with lambdaQ = 10; %%% CHANGED by DAB 8/27/2021
Atot = 10e-3; % ADP+ATP
Ctot = 0.632e-3; % cytochrome C (new value DAB 4/15/2021)

%% Setting initial conditions
%% Setting initial conditions
x0 = [];

% MATRIX VARIABLES
x0(1) = 1e-9;           % pyruvate, matrix
x0(2) = 2.0e-3 - 1e-9;  % coenzyme A
x0(3) = 1e-9;           % NAD
x0(4) =  2.14e-2;       % CO2 matrix
x0(5) =  1e-9;          % acetyl coA
x0(6) =  NADtot - 1e-9; % NADH
x0(7) =  1e-9;          % succinly coA
x0(8) =  1e-9;          % citrate, matrix
x0(9) =  1e-9;          % succinate, matrix
x0(10) = 1e-9;          % ATP, matrix
x0(11) = Atot - 1e-9;   % ADP, matrix
x0(12) = 1e-9;          % oxaloacetate_matrix
x0(13) = 0;             % AMP, matrix
x0(14) = 2.9916e-4;     % Pi, matrix
x0(15) = 1e-9;          % isocitrate
x0(16) = 1e-9;          % oxoglutarate
x0(17) = 30e-9;         % Ca matrix
x0(18) = 2e-3 - 1e-9;   % GDP, matrix
x0(19) = 1e-9;          % GTP, matrix
x0(20) = Qtot - 1e-9;   % CoQ, oxidised
x0(21) = 1e-9;          % CoQ, reduced
x0(22) = 1e-9;          % fumarate, matrix
x0(23) = 1e-9;          % malate, matrix
x0(24) = 1e-9;          % aspartate, matrix
x0(25) = 1e-9;          % glutamate, matrix
x0(26) = 1e-12;         % ammonia, matrix
x0(30) = 1e-12;         % mito H2O2
x0(31) = 1e-12;         % mito SO
x0(34) = 0.19e-3;       % O2, matrix     
x0(54) = 10^-(7.4);     % H, matrix
x0(55) = 1.2e-3;        % Mg, matrix
x0(56) = 0.050;         % K, matrix

% IM VARIABLES
x0(32) = Ctot - 1e-12;  % cytochrome c, ox
x0(33) = 1e-12;         % ctochrome c, red
x0(35) = 1e-12;         % ATP, IM
x0(36) =  1e-3;         % Pi, IM
x0(37) =  1e-12;        % ADP, IM
x0(38) =  1e-12;        % pyruvate, IM
x0(39) =  1e-12;        % glutamate, IM
x0(40) =  1e-12;        % aspartate, IM
x0(41) =  1e-12;        % citrate, IM
x0(42) =  1e-12;        % malate, IM
x0(43) =  1e-12;        % oxoglutarate, IM
x0(44) =  1e-12;        % succinate, IM
x0(45) =  0.19e-3;      % O2, IM
x0(60) = 10^-(7.2);     % H, IM
x0(61) = 1.0e-9;        % Mg, IM
x0(62) = 0.130;         % K, IM

% CYTOPLASM VARIABLES
x0(27) = 1e-12;         % ADP, buffer
x0(28) = 1e-12;         % ATP, buffer
x0(29) = 1e-12;         % Pi, buffer
x0(46) =  1e-12;        % pyruvate, buffer
x0(47) =  1e-12;        % citrate, buffer
x0(48) =  1e-12;        % oxoglutarate, buffer
x0(49) =  1e-12;        % succinate, buffer
x0(50) =  1e-12;        % glutamate, buffer
x0(51) =  1e-12;        % aspartate, buffer
x0(52) =  1e-12;        % malate, buffer
x0(53) =  0.19e-3;      % O2, buffer
x0(57) = 10^-(7.2);     % H, buffer
x0(58) = 1.0e-9;        % Mg, buffer
x0(59) = 0.130;         % K, buffer

% OTHER VARIABLES
x0(63) = 0; % DPsi_im_to_matrix
x0(64) = 0; % DPsi_buffer_to_im
x0(65) = 1.0; % initial PDH activity
x0(66) = NADPtot; % initial NADP_matrix
x0(67) = 0; % initial NADPH_matrix
x0(68) = 0; % initial AMP_buffer
x0(69) = 0; % K+ leak activity 
