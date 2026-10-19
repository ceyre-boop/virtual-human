# The content of this file was generated using the Python profile of libCellML 0.7.1.

from enum import Enum
from math import *


__version__ = "0.8.0"
LIBCELLML_VERSION = "0.7.1"

STATE_COUNT = 19
CONSTANT_COUNT = 47
COMPUTED_CONSTANT_COUNT = 12
ALGEBRAIC_VARIABLE_COUNT = 34

VOI_INFO = {"name": "t", "units": "second", "component": "Environment"}

STATE_INFO = [
    {"name": "H_x", "units": "molar", "component": "dH_x_dt"},
    {"name": "dPsi", "units": "millivolt", "component": "dPsi_dt"},
    {"name": "Pi_x", "units": "molar", "component": "dPi_x_dt"},
    {"name": "NADH_x", "units": "molar", "component": "dNADH_x_dt"},
    {"name": "QH2", "units": "molar", "component": "dQH2_dt"},
    {"name": "Cred", "units": "molar", "component": "dCred_dt"},
    {"name": "O2", "units": "molar", "component": "dO2_dt"},
    {"name": "ATP_mx", "units": "molar", "component": "dATP_mx_dt"},
    {"name": "ADP_mx", "units": "molar", "component": "dADP_mx_dt"},
    {"name": "ATP_x", "units": "molar", "component": "dATP_x_dt"},
    {"name": "Mg_x", "units": "molar", "component": "dMg_x_dt"},
    {"name": "ADP_x", "units": "molar", "component": "dADP_x_dt"},
    {"name": "ATP_mi", "units": "molar", "component": "dATP_mi_dt"},
    {"name": "ATP_i", "units": "molar", "component": "dATP_i_dt"},
    {"name": "ADP_mi", "units": "molar", "component": "dADP_mi_dt"},
    {"name": "ADP_i", "units": "molar", "component": "dADP_i_dt"},
    {"name": "AMP_i", "units": "molar", "component": "dAMP_i_dt"},
    {"name": "Pi_i", "units": "molar", "component": "dPi_i_dt"},
    {"name": "K_x", "units": "molar", "component": "dK_x_dt"}
]

CONSTANT_INFO = [
    {"name": "Mg_tot", "units": "molar", "component": "Environment"},
    {"name": "Pi_e", "units": "molar", "component": "Environment"},
    {"name": "ADP_e", "units": "molar", "component": "Environment"},
    {"name": "pH_e", "units": "dimensionless", "component": "Fixed_parameters"},
    {"name": "W_m", "units": "l_water_per_l_mito", "component": "Fixed_parameters"},
    {"name": "K_e", "units": "molar", "component": "Fixed_parameters"},
    {"name": "RT", "units": "kilojoule_per_mole", "component": "Fixed_parameters"},
    {"name": "F", "units": "kilojoule_per_mole_per_millivolt", "component": "Fixed_parameters"},
    {"name": "n_A", "units": "dimensionless", "component": "Fixed_parameters"},
    {"name": "dG_C1o", "units": "kilojoule_per_mole", "component": "Fixed_parameters"},
    {"name": "dG_C3o", "units": "kilojoule_per_mole", "component": "Fixed_parameters"},
    {"name": "dG_C4o", "units": "kilojoule_per_mole", "component": "Fixed_parameters"},
    {"name": "dG_F1o", "units": "kilojoule_per_mole", "component": "Fixed_parameters"},
    {"name": "ATP_e", "units": "molar", "component": "Fixed_parameters"},
    {"name": "AMP_e", "units": "molar", "component": "Fixed_parameters"},
    {"name": "K_DT", "units": "molar", "component": "Fixed_parameters"},
    {"name": "K_DD", "units": "molar", "component": "Fixed_parameters"},
    {"name": "K_AK", "units": "dimensionless", "component": "Fixed_parameters"},
    {"name": "gamma", "units": "per_micron", "component": "Fixed_parameters"},
    {"name": "Ctot", "units": "molar", "component": "Fixed_parameters"},
    {"name": "Qtot", "units": "molar", "component": "Fixed_parameters"},
    {"name": "NADtot", "units": "molar", "component": "Fixed_parameters"},
    {"name": "k_Pi1", "units": "molar", "component": "Adjustable_parameters"},
    {"name": "k_Pi2", "units": "molar", "component": "Adjustable_parameters"},
    {"name": "k_Pi3", "units": "molar", "component": "Adjustable_parameters"},
    {"name": "k_Pi4", "units": "molar", "component": "Adjustable_parameters"},
    {"name": "k_PiH", "units": "molar", "component": "Adjustable_parameters"},
    {"name": "r", "units": "dimensionless", "component": "Adjustable_parameters"},
    {"name": "x_DH", "units": "mole_per_second_per_l_mito_per_molar", "component": "Adjustable_parameters"},
    {"name": "x_C1", "units": "mole_per_second_per_l_mito_per_molar", "component": "Adjustable_parameters"},
    {"name": "x_C3", "units": "mole_per_second_per_l_mito_per_molar", "component": "Adjustable_parameters"},
    {"name": "x_C4", "units": "mole_per_second_per_l_mito_per_molar", "component": "Adjustable_parameters"},
    {"name": "x_F1", "units": "mole_per_second_per_l_mito_per_molar_per_molar", "component": "Adjustable_parameters"},
    {"name": "x_ANT", "units": "mole_per_second_per_l_mito", "component": "Adjustable_parameters"},
    {"name": "x_Pi1", "units": "mole_per_second_per_l_mito_per_molar", "component": "Adjustable_parameters"},
    {"name": "x_KH", "units": "mole_per_second_per_l_mito_per_molar_per_molar", "component": "Adjustable_parameters"},
    {"name": "x_Hle", "units": "mole_per_second_per_l_mito_per_molar_per_millivolt", "component": "Adjustable_parameters"},
    {"name": "x_K", "units": "mole_per_second_per_l_mito_per_molar_per_millivolt", "component": "Adjustable_parameters"},
    {"name": "k_mADP", "units": "molar", "component": "Adjustable_parameters"},
    {"name": "x_AK", "units": "mole_per_second_per_l_mito_per_molar_per_molar", "component": "Adjustable_parameters"},
    {"name": "p_A", "units": "micron_per_second", "component": "Adjustable_parameters"},
    {"name": "k_O2", "units": "molar", "component": "Adjustable_parameters"},
    {"name": "x_buff", "units": "per_molar", "component": "Adjustable_parameters"},
    {"name": "x_MgA", "units": "mole_per_second_per_l_mito_per_molar_per_molar", "component": "Adjustable_parameters"},
    {"name": "x_Pi2", "units": "micron_per_second", "component": "Adjustable_parameters"},
    {"name": "mincond", "units": "molar", "component": "ANT_flux"},
    {"name": "C_im", "units": "mole_per_l_mito_per_millivolt", "component": "dPsi_dt"}
]

COMPUTED_CONSTANT_INFO = [
    {"name": "H_e", "units": "molar", "component": "Fixed_parameters"},
    {"name": "W_x", "units": "l_water_per_l_mito", "component": "Fixed_parameters"},
    {"name": "W_i", "units": "l_water_per_l_mito", "component": "Fixed_parameters"},
    {"name": "H_i", "units": "molar", "component": "Fixed_parameters"},
    {"name": "K_i", "units": "molar", "component": "Fixed_parameters"},
    {"name": "k_dHPi", "units": "molar", "component": "Fixed_parameters"},
    {"name": "k_dHatp", "units": "molar", "component": "Fixed_parameters"},
    {"name": "k_dHadp", "units": "molar", "component": "Fixed_parameters"},
    {"name": "Mg_i", "units": "molar", "component": "Mg_binding"},
    {"name": "ADP_me", "units": "molar", "component": "ADP_binding"},
    {"name": "ADP_fe", "units": "molar", "component": "ADP_binding"},
    {"name": "Mg_e", "units": "molar", "component": "Mg_binding"}
]

ALGEBRAIC_VARIABLE_INFO = [
    {"name": "dG_H", "units": "kilojoule_per_mole", "component": "Proton_motive_force"},
    {"name": "NAD_x", "units": "molar", "component": "NAD_x_concentration"},
    {"name": "J_DH", "units": "mole_per_second_per_l_mito", "component": "Dehydrogenase_flux"},
    {"name": "Q", "units": "molar", "component": "Q_concentration"},
    {"name": "dG_C1op", "units": "kilojoule_per_mole", "component": "Electron_flux_complex_I"},
    {"name": "J_C1", "units": "mole_per_second_per_l_mito", "component": "Electron_flux_complex_I"},
    {"name": "dG_C3op", "units": "kilojoule_per_mole", "component": "Electron_flux_complex_III"},
    {"name": "Cox", "units": "molar", "component": "Cox_concentration"},
    {"name": "J_C3", "units": "mole_per_second_per_l_mito", "component": "Electron_flux_complex_III"},
    {"name": "dG_C4op", "units": "kilojoule_per_mole", "component": "Electron_flux_complex_IV"},
    {"name": "J_C4", "units": "mole_per_second_per_l_mito", "component": "Electron_flux_complex_IV"},
    {"name": "J_F1", "units": "mole_per_second_per_l_mito", "component": "ATP_synthesis_flux"},
    {"name": "Psi_x", "units": "millivolt", "component": "ANT_flux"},
    {"name": "Psi_i", "units": "millivolt", "component": "ANT_flux"},
    {"name": "ADP_fi", "units": "molar", "component": "MgADPi_binding_flux"},
    {"name": "ATP_fx", "units": "molar", "component": "MgATPx_binding_flux"},
    {"name": "ADP_fx", "units": "molar", "component": "MgADPx_binding_flux"},
    {"name": "ATP_fi", "units": "molar", "component": "MgATPi_binding_flux"},
    {"name": "J_ANT", "units": "mole_per_second_per_l_mito", "component": "ANT_flux"},
    {"name": "J_MgATPx", "units": "mole_per_second_per_l_mito", "component": "MgATPx_binding_flux"},
    {"name": "J_MgADPx", "units": "mole_per_second_per_l_mito", "component": "MgADPx_binding_flux"},
    {"name": "J_MgATPi", "units": "mole_per_second_per_l_mito", "component": "MgATPi_binding_flux"},
    {"name": "J_MgADPi", "units": "mole_per_second_per_l_mito", "component": "MgADPi_binding_flux"},
    {"name": "J_ATP", "units": "mole_per_second_per_l_mito", "component": "ATP_substrate_flux"},
    {"name": "J_ADP", "units": "mole_per_second_per_l_mito", "component": "ADP_substrate_flux"},
    {"name": "J_AMP", "units": "mole_per_second_per_l_mito", "component": "AMP_substrate_flux"},
    {"name": "J_Pi2", "units": "mole_per_second_per_l_mito", "component": "Pi_substrate_flux"},
    {"name": "H2PIi", "units": "molar", "component": "Phosphate_hydrogen_cotransporter_flux"},
    {"name": "H2PIx", "units": "molar", "component": "Phosphate_hydrogen_cotransporter_flux"},
    {"name": "J_Pi1", "units": "mole_per_second_per_l_mito", "component": "Phosphate_hydrogen_cotransporter_flux"},
    {"name": "J_AKi", "units": "mole_per_second_per_l_mito", "component": "Adenylate_kinase_flux"},
    {"name": "J_Hle", "units": "mole_per_second_per_l_mito", "component": "Hydrogen_leak_flux"},
    {"name": "J_K", "units": "mole_per_second_per_l_mito", "component": "Passive_potassium_flux"},
    {"name": "J_KH", "units": "mole_per_second_per_l_mito", "component": "Potassium_hydrogen_flux"}
]


def gt_func(x, y):
    return 1.0 if x > y else 0.0


def or_func(x, y):
    return 1.0 if bool(x) | bool(y) else 0.0


def create_states_array():
    return [nan]*STATE_COUNT


def create_constants_array():
    return [nan]*CONSTANT_COUNT


def create_computed_constants_array():
    return [nan]*COMPUTED_CONSTANT_COUNT


def create_algebraic_variables_array():
    return [nan]*ALGEBRAIC_VARIABLE_COUNT


def initialise_arrays(states, rates, constants, computed_constants, algebraic_variables):
    states[0] = 6.30957344480193e-8
    states[1] = 160.0
    states[2] = 0.001
    states[3] = 0.0015
    states[4] = 8.0e-4
    states[5] = 0.001
    states[6] = 2.6e-5
    states[7] = 0.0
    states[8] = 0.0
    states[9] = 0.0
    states[10] = 0.005
    states[11] = 0.01
    states[12] = 0.0
    states[13] = 0.0
    states[14] = 0.0
    states[15] = 0.0
    states[16] = 0.0
    states[17] = 0.001
    states[18] = 0.14
    constants[0] = 0.005
    constants[1] = 0.000125
    constants[2] = 0.0
    constants[3] = 7.1
    constants[4] = 0.72376
    constants[5] = 0.15
    constants[6] = 2.4734
    constants[7] = 0.096484
    constants[8] = 3.0
    constants[9] = -69.37
    constants[10] = -32.53
    constants[11] = -122.94
    constants[12] = 36.03
    constants[13] = 0.0
    constants[14] = 0.0
    constants[15] = 2.4e-5
    constants[16] = 3.47e-4
    constants[17] = 0.4331
    constants[18] = 5.99
    constants[19] = 0.0027
    constants[20] = 0.00135
    constants[21] = 0.00297
    constants[22] = 1.3413e-4
    constants[23] = 6.7668e-4
    constants[24] = 1.9172e-4
    constants[25] = 0.02531
    constants[26] = 4.5082e-4
    constants[27] = 4.5807
    constants[28] = 0.09183
    constants[29] = 0.36923
    constants[30] = 0.091737
    constants[31] = 3.2562e-5
    constants[32] = 150.93
    constants[33] = 0.0079204
    constants[34] = 339430.0
    constants[35] = 2.9802e7
    constants[36] = 250.0
    constants[37] = 0.0
    constants[38] = 3.5e-6
    constants[39] = 0.0
    constants[40] = 85.0
    constants[41] = 1.2e-4
    constants[42] = 100.0
    constants[43] = 1000000.0
    constants[44] = 327.0
    constants[45] = 1.0e-12
    constants[46] = 6.756756756756757e-6
    computed_constants[5] = 1.0*pow(10.0, -6.75)
    computed_constants[6] = 1.0*pow(10.0, -6.48)
    computed_constants[7] = 1.0*pow(10.0, -6.29)


def compute_computed_constants(voi, states, rates, constants, computed_constants, algebraic_variables):
    computed_constants[0] = 1.0*pow(10.0, -constants[3])
    computed_constants[1] = 0.9*constants[4]
    computed_constants[2] = 0.1*constants[4]
    computed_constants[3] = computed_constants[0]
    computed_constants[4] = constants[5]
    computed_constants[9] = (constants[16]+constants[2]+constants[0]-sqrt(pow(constants[16]+constants[2]+constants[0], 2.0)-4.0*constants[0]*constants[2]))/2.0
    computed_constants[10] = constants[2]-computed_constants[9]
    computed_constants[11] = constants[0]-computed_constants[9]
    computed_constants[8] = computed_constants[11]


def compute_rates(voi, states, rates, constants, computed_constants, algebraic_variables):
    algebraic_variables[33] = constants[35]*(computed_constants[4]*states[0]-states[18]*computed_constants[3])
    algebraic_variables[31] = constants[36]*states[1]*(computed_constants[3]*exp(constants[7]*states[1]/constants[6])-states[0])/(exp(constants[7]*states[1]/constants[6])-1.0)
    algebraic_variables[27] = states[17]*computed_constants[3]/(computed_constants[3]+computed_constants[5])
    algebraic_variables[28] = states[2]*states[0]/(states[0]+computed_constants[5])
    algebraic_variables[29] = constants[34]*(states[0]*algebraic_variables[27]-computed_constants[3]*algebraic_variables[28])/(algebraic_variables[27]+constants[26])
    algebraic_variables[0] = constants[7]*states[1]+constants[6]*log(computed_constants[3]/states[0])
    algebraic_variables[11] = constants[32]*(exp(-(constants[12]-constants[8]*algebraic_variables[0])/constants[6])*constants[16]/constants[15]*states[8]*states[2]-states[7]*1.0)
    algebraic_variables[9] = constants[11]-2.0*constants[6]*log(states[0]/1.0e-7)-constants[6]/2.0*log(states[6]/1.0)
    algebraic_variables[7] = constants[19]-states[5]
    algebraic_variables[10] = constants[31]*1.0/(1.0+constants[41]/states[6])*states[5]/constants[19]*(exp(-(algebraic_variables[9]+2.0*algebraic_variables[0])/(2.0*constants[6]))*states[5]-algebraic_variables[7]*exp(constants[7]*states[1]/constants[6]))
    algebraic_variables[3] = constants[20]-states[4]
    algebraic_variables[6] = constants[10]+2.0*constants[6]*log(states[0]/1.0e-7)-constants[6]*log(states[4]/algebraic_variables[3])
    algebraic_variables[8] = constants[30]*(1.0+states[2]/constants[24])/(1.0+states[2]/constants[25])*(exp(-(algebraic_variables[6]+4.0*algebraic_variables[0]-2.0*constants[7]*states[1])/(2.0*constants[6]))*algebraic_variables[7]-states[5])
    algebraic_variables[1] = constants[21]-states[3]
    algebraic_variables[4] = constants[9]-constants[6]*log(states[0]/1.0e-7)-constants[6]*log(algebraic_variables[3]/states[4])
    algebraic_variables[5] = constants[29]*(exp(-(algebraic_variables[4]+4.0*algebraic_variables[0])/constants[6])*states[3]-algebraic_variables[1])
    algebraic_variables[2] = constants[28]*(constants[27]*algebraic_variables[1]-states[3])*(1.0+states[2]/constants[22])/(1.0+states[2]/constants[23])
    rates[0] = constants[42]*states[0]*(algebraic_variables[2]-5.0*algebraic_variables[5]-2.0*algebraic_variables[8]-4.0*algebraic_variables[10]+(constants[8]-1.0)*algebraic_variables[11]+2.0*algebraic_variables[29]+algebraic_variables[31]-algebraic_variables[33])/computed_constants[1]
    algebraic_variables[32] = constants[37]*states[1]*(computed_constants[4]*exp(constants[7]*states[1]/constants[6])-states[18])/(exp(constants[7]*states[1]/constants[6])-1.0)
    rates[18] = (algebraic_variables[33]+algebraic_variables[32])/computed_constants[1]
    algebraic_variables[16] = states[11]-states[8]
    algebraic_variables[20] = constants[43]*(algebraic_variables[16]*states[10]-constants[16]*states[8])
    algebraic_variables[15] = states[9]-states[7]
    algebraic_variables[19] = constants[43]*(algebraic_variables[15]*states[10]-constants[15]*states[7])
    rates[10] = (-algebraic_variables[19]-algebraic_variables[20])/computed_constants[1]
    rates[3] = (algebraic_variables[2]-algebraic_variables[5])/computed_constants[1]
    rates[4] = (algebraic_variables[5]-algebraic_variables[8])/computed_constants[1]
    rates[5] = (2.0*algebraic_variables[8]-2.0*algebraic_variables[10])/computed_constants[2]
    algebraic_variables[12] = -0.65*states[1]
    algebraic_variables[13] = 0.35*states[1]
    algebraic_variables[14] = states[15]-states[14]
    algebraic_variables[17] = states[13]-states[12]
    algebraic_variables[18] = constants[33]*(algebraic_variables[14]/(algebraic_variables[14]+algebraic_variables[17]*exp(-constants[7]*algebraic_variables[13]/constants[6]))-algebraic_variables[16]/(algebraic_variables[16]+algebraic_variables[15]*exp(-constants[7]*algebraic_variables[12]/constants[6])))*algebraic_variables[14]/(constants[38]+algebraic_variables[14]) if or_func(gt_func(algebraic_variables[14], constants[45]), gt_func(algebraic_variables[17], constants[45])) else 0.0
    rates[9] = (algebraic_variables[11]-algebraic_variables[18])/computed_constants[1]
    rates[11] = (-algebraic_variables[11]+algebraic_variables[18])/computed_constants[1]
    rates[7] = algebraic_variables[19]/computed_constants[1]
    rates[8] = algebraic_variables[20]/computed_constants[1]
    rates[2] = (-algebraic_variables[11]+algebraic_variables[29])/computed_constants[1]
    algebraic_variables[30] = constants[39]*(constants[17]*states[15]*states[15]-states[16]*states[13])
    algebraic_variables[23] = constants[18]*constants[40]*(constants[13]-states[13])
    rates[13] = (algebraic_variables[23]+algebraic_variables[18]+algebraic_variables[30])/computed_constants[2]
    algebraic_variables[24] = constants[18]*constants[40]*(constants[2]-states[15])
    rates[15] = (algebraic_variables[24]-algebraic_variables[18]-2.0*algebraic_variables[30])/computed_constants[2]
    algebraic_variables[25] = constants[18]*constants[40]*(constants[14]-states[16])
    rates[16] = (algebraic_variables[25]+algebraic_variables[30])/computed_constants[2]
    algebraic_variables[21] = constants[43]*(algebraic_variables[17]*computed_constants[8]-constants[15]*states[12])
    rates[12] = algebraic_variables[21]/computed_constants[2]
    algebraic_variables[22] = constants[43]*(algebraic_variables[14]*computed_constants[8]-constants[16]*states[14])
    rates[14] = algebraic_variables[22]/computed_constants[2]
    algebraic_variables[26] = constants[18]*constants[44]*(constants[1]-states[17])
    rates[17] = (-algebraic_variables[29]+algebraic_variables[26])/computed_constants[2]
    rates[1] = (4.0*algebraic_variables[5]+2.0*algebraic_variables[8]+4.0*algebraic_variables[10]-constants[8]*algebraic_variables[11]-algebraic_variables[18]-algebraic_variables[31]-algebraic_variables[32])/constants[46]
    rates[6] = 0.0


def compute_variables(voi, states, rates, constants, computed_constants, algebraic_variables):
    algebraic_variables[0] = constants[7]*states[1]+constants[6]*log(computed_constants[3]/states[0])
    algebraic_variables[1] = constants[21]-states[3]
    algebraic_variables[2] = constants[28]*(constants[27]*algebraic_variables[1]-states[3])*(1.0+states[2]/constants[22])/(1.0+states[2]/constants[23])
    algebraic_variables[3] = constants[20]-states[4]
    algebraic_variables[4] = constants[9]-constants[6]*log(states[0]/1.0e-7)-constants[6]*log(algebraic_variables[3]/states[4])
    algebraic_variables[5] = constants[29]*(exp(-(algebraic_variables[4]+4.0*algebraic_variables[0])/constants[6])*states[3]-algebraic_variables[1])
    algebraic_variables[6] = constants[10]+2.0*constants[6]*log(states[0]/1.0e-7)-constants[6]*log(states[4]/algebraic_variables[3])
    algebraic_variables[7] = constants[19]-states[5]
    algebraic_variables[8] = constants[30]*(1.0+states[2]/constants[24])/(1.0+states[2]/constants[25])*(exp(-(algebraic_variables[6]+4.0*algebraic_variables[0]-2.0*constants[7]*states[1])/(2.0*constants[6]))*algebraic_variables[7]-states[5])
    algebraic_variables[9] = constants[11]-2.0*constants[6]*log(states[0]/1.0e-7)-constants[6]/2.0*log(states[6]/1.0)
    algebraic_variables[10] = constants[31]*1.0/(1.0+constants[41]/states[6])*states[5]/constants[19]*(exp(-(algebraic_variables[9]+2.0*algebraic_variables[0])/(2.0*constants[6]))*states[5]-algebraic_variables[7]*exp(constants[7]*states[1]/constants[6]))
    algebraic_variables[11] = constants[32]*(exp(-(constants[12]-constants[8]*algebraic_variables[0])/constants[6])*constants[16]/constants[15]*states[8]*states[2]-states[7]*1.0)
    algebraic_variables[12] = -0.65*states[1]
    algebraic_variables[13] = 0.35*states[1]
    algebraic_variables[14] = states[15]-states[14]
    algebraic_variables[15] = states[9]-states[7]
    algebraic_variables[16] = states[11]-states[8]
    algebraic_variables[17] = states[13]-states[12]
    algebraic_variables[18] = constants[33]*(algebraic_variables[14]/(algebraic_variables[14]+algebraic_variables[17]*exp(-constants[7]*algebraic_variables[13]/constants[6]))-algebraic_variables[16]/(algebraic_variables[16]+algebraic_variables[15]*exp(-constants[7]*algebraic_variables[12]/constants[6])))*algebraic_variables[14]/(constants[38]+algebraic_variables[14]) if or_func(gt_func(algebraic_variables[14], constants[45]), gt_func(algebraic_variables[17], constants[45])) else 0.0
    algebraic_variables[19] = constants[43]*(algebraic_variables[15]*states[10]-constants[15]*states[7])
    algebraic_variables[20] = constants[43]*(algebraic_variables[16]*states[10]-constants[16]*states[8])
    algebraic_variables[21] = constants[43]*(algebraic_variables[17]*computed_constants[8]-constants[15]*states[12])
    algebraic_variables[22] = constants[43]*(algebraic_variables[14]*computed_constants[8]-constants[16]*states[14])
    algebraic_variables[23] = constants[18]*constants[40]*(constants[13]-states[13])
    algebraic_variables[24] = constants[18]*constants[40]*(constants[2]-states[15])
    algebraic_variables[25] = constants[18]*constants[40]*(constants[14]-states[16])
    algebraic_variables[26] = constants[18]*constants[44]*(constants[1]-states[17])
    algebraic_variables[27] = states[17]*computed_constants[3]/(computed_constants[3]+computed_constants[5])
    algebraic_variables[28] = states[2]*states[0]/(states[0]+computed_constants[5])
    algebraic_variables[29] = constants[34]*(states[0]*algebraic_variables[27]-computed_constants[3]*algebraic_variables[28])/(algebraic_variables[27]+constants[26])
    algebraic_variables[30] = constants[39]*(constants[17]*states[15]*states[15]-states[16]*states[13])
    algebraic_variables[31] = constants[36]*states[1]*(computed_constants[3]*exp(constants[7]*states[1]/constants[6])-states[0])/(exp(constants[7]*states[1]/constants[6])-1.0)
    algebraic_variables[32] = constants[37]*states[1]*(computed_constants[4]*exp(constants[7]*states[1]/constants[6])-states[18])/(exp(constants[7]*states[1]/constants[6])-1.0)
    algebraic_variables[33] = constants[35]*(computed_constants[4]*states[0]-states[18]*computed_constants[3])
