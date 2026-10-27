# The content of this file was generated using the Python profile of libCellML 0.7.1.

from enum import Enum
from math import *


__version__ = "0.8.0"
LIBCELLML_VERSION = "0.7.1"

STATE_COUNT = 60
CONSTANT_COUNT = 273
COMPUTED_CONSTANT_COUNT = 109
ALGEBRAIC_VARIABLE_COUNT = 207

VOI_INFO = {"name": "time", "units": "second", "component": "Environment"}

STATE_INFO = [
    {"name": "K_x", "units": "molar", "component": "dK_x_dt"},
    {"name": "Mg_x", "units": "molar", "component": "dMg_x_dt"},
    {"name": "H_x", "units": "molar", "component": "dH_x_dt"},
    {"name": "K_c", "units": "molar", "component": "dK_c_dt"},
    {"name": "Mg_c", "units": "molar", "component": "dMg_c_dt"},
    {"name": "H_c", "units": "molar", "component": "dH_c_dt"},
    {"name": "ATP_x", "units": "molar", "component": "dATP_x_dt"},
    {"name": "ATP_c", "units": "molar", "component": "dATP_c_dt"},
    {"name": "ADP_x", "units": "molar", "component": "dADP_x_dt"},
    {"name": "ADP_c", "units": "molar", "component": "dADP_c_dt"},
    {"name": "AMP_x", "units": "molar", "component": "dAMP_x_dt"},
    {"name": "GTP_x", "units": "molar", "component": "dGTP_x_dt"},
    {"name": "GDP_x", "units": "molar", "component": "dGDP_x_dt"},
    {"name": "PI_x", "units": "molar", "component": "dPI_x_dt"},
    {"name": "PI_i", "units": "molar", "component": "dPI_i_dt"},
    {"name": "CIT_x", "units": "molar", "component": "dCIT_x_dt"},
    {"name": "CIT_i", "units": "molar", "component": "dCIT_i_dt"},
    {"name": "ACCOA_x", "units": "molar", "component": "dACCOA_x_dt"},
    {"name": "NADH_x", "units": "molar", "component": "dNADH_x_dt"},
    {"name": "COASH_x", "units": "molar", "component": "dCOASH_x_dt"},
    {"name": "PYR_x", "units": "molar", "component": "dPYR_x_dt"},
    {"name": "CO2_tot_x", "units": "molar", "component": "dCO2_tot_x_dt"},
    {"name": "SCOA_x", "units": "molar", "component": "dSCOA_x_dt"},
    {"name": "OAA_x", "units": "molar", "component": "dOAA_x_dt"},
    {"name": "ICIT_x", "units": "molar", "component": "dICIT_x_dt"},
    {"name": "AKG_x", "units": "molar", "component": "dAKG_x_dt"},
    {"name": "SUC_x", "units": "molar", "component": "dSUC_x_dt"},
    {"name": "FUM_x", "units": "molar", "component": "dFUM_x_dt"},
    {"name": "QH2_x", "units": "molar", "component": "dQH2_x_dt"},
    {"name": "MAL_x", "units": "molar", "component": "dMAL_x_dt"},
    {"name": "GLU_x", "units": "molar", "component": "dGLU_x_dt"},
    {"name": "ASP_x", "units": "molar", "component": "dASP_x_dt"},
    {"name": "PYR_i", "units": "molar", "component": "dPYR_i_dt"},
    {"name": "GLU_i", "units": "molar", "component": "dGLU_i_dt"},
    {"name": "MAL_i", "units": "molar", "component": "dMAL_i_dt"},
    {"name": "AKG_i", "units": "molar", "component": "dAKG_i_dt"},
    {"name": "dPsi", "units": "millivolt", "component": "ddPsi_dt"},
    {"name": "ASP_i", "units": "molar", "component": "dASP_i_dt"},
    {"name": "SUC_i", "units": "molar", "component": "dSUC_i_dt"},
    {"name": "PYR_c", "units": "molar", "component": "dPYR_c_dt"},
    {"name": "CIT_c", "units": "molar", "component": "dCIT_c_dt"},
    {"name": "MAL_c", "units": "molar", "component": "dMAL_c_dt"},
    {"name": "AKG_c", "units": "molar", "component": "dAKG_c_dt"},
    {"name": "SUC_c", "units": "molar", "component": "dSUC_c_dt"},
    {"name": "GLU_c", "units": "molar", "component": "dGLU_c_dt"},
    {"name": "ASP_c", "units": "molar", "component": "dASP_c_dt"},
    {"name": "FUM_i", "units": "molar", "component": "dFUM_i_dt"},
    {"name": "FUM_c", "units": "molar", "component": "dFUM_c_dt"},
    {"name": "ICIT_i", "units": "molar", "component": "dICIT_i_dt"},
    {"name": "ICIT_c", "units": "molar", "component": "dICIT_c_dt"},
    {"name": "ADP_i", "units": "molar", "component": "dADP_i_dt"},
    {"name": "ATP_i", "units": "molar", "component": "dATP_i_dt"},
    {"name": "AMP_i", "units": "molar", "component": "dAMP_i_dt"},
    {"name": "AMP_c", "units": "molar", "component": "dAMP_c_dt"},
    {"name": "PI_c", "units": "molar", "component": "dPI_c_dt"},
    {"name": "Cred_i", "units": "molar", "component": "dCred_i_dt"},
    {"name": "O2_x", "units": "molar", "component": "dO2_x_dt"},
    {"name": "GLC_c", "units": "molar", "component": "dGLC_c_dt"},
    {"name": "G6P_c", "units": "molar", "component": "dG6P_c_dt"},
    {"name": "PCr_c", "units": "molar", "component": "dPCr_c_dt"}
]

CONSTANT_INFO = [
    {"name": "ExpType", "units": "dimensionless", "component": "Environment"},
    {"name": "StateType", "units": "dimensionless", "component": "Environment"},
    {"name": "F", "units": "kilojoule_per_mole_per_millivolt", "component": "parameters"},
    {"name": "W_x", "units": "l_water_per_l_mito", "component": "parameters"},
    {"name": "W_i", "units": "l_water_per_l_mito", "component": "parameters"},
    {"name": "gamma", "units": "per_micrometer", "component": "parameters"},
    {"name": "rho_m", "units": "mg_per_mitochondria", "component": "parameters"},
    {"name": "n_A", "units": "dimensionless", "component": "parameters"},
    {"name": "p_PI", "units": "micrometer_per_second", "component": "parameters"},
    {"name": "p_A", "units": "micrometer_per_second", "component": "parameters"},
    {"name": "p_TI", "units": "micrometer_per_second", "component": "parameters"},
    {"name": "k_mADP", "units": "molar", "component": "parameters"},
    {"name": "theta", "units": "dimensionless", "component": "parameters"},
    {"name": "k_O2", "units": "molar", "component": "parameters"},
    {"name": "NAD_tot", "units": "molar", "component": "parameters"},
    {"name": "Q_tot", "units": "molar", "component": "parameters"},
    {"name": "cytC_tot", "units": "molar", "component": "parameters"},
    {"name": "A_tot", "units": "molar", "component": "parameters"},
    {"name": "CR_tot", "units": "molar", "component": "parameters"},
    {"name": "CO2_tot_x", "units": "molar", "component": "parameters"},
    {"name": "FAD_tot", "units": "molar", "component": "parameters"},
    {"name": "C_IM", "units": "mole_per_l_mito_volume_per_mv", "component": "parameters"},
    {"name": "X_pdh", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_cits", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_acon", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_isod", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_akgd", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "K_ir_akgd", "units": "molar", "component": "parameters"},
    {"name": "X_scoas", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_sdh", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_fum", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_mdh", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_ndk", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_got", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_PYRH", "units": "mole_per_second_per_l_mito_volume_per_molar_per_molar", "component": "parameters"},
    {"name": "X_GLUH", "units": "mole_per_second_per_l_mito_volume_per_molar_per_molar", "component": "parameters"},
    {"name": "X_CITMAL", "units": "mole_per_second_per_l_mito_volume_per_molar_per_molar", "component": "parameters"},
    {"name": "X_AKGMAL", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_SUCMAL", "units": "mole_per_second_per_l_mito_volume_per_molar_per_molar", "component": "parameters"},
    {"name": "X_MALPI", "units": "mole_per_second_per_l_mito_volume_per_molar_per_molar", "component": "parameters"},
    {"name": "X_ASPGLU", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_C1", "units": "mole_per_second_per_l_mito_volume_per_molar_per_molar", "component": "parameters"},
    {"name": "X_C3", "units": "mole_per_second_per_l_mito_volume_per_molar_per_half_molar", "component": "parameters"},
    {"name": "k_PI_1", "units": "molar", "component": "parameters"},
    {"name": "k_PI_2", "units": "molar", "component": "parameters"},
    {"name": "X_C4", "units": "mole_per_second_per_l_mito_volume_per_molar", "component": "parameters"},
    {"name": "X_F1", "units": "mole_per_second_per_l_mito_volume_per_molar", "component": "parameters"},
    {"name": "X_ANT", "units": "mole_per_second_per_l_mito_volume", "component": "parameters"},
    {"name": "X_PiHt", "units": "mole_per_second_per_l_mito_volume_per_molar", "component": "parameters"},
    {"name": "k_PiHt", "units": "molar", "component": "parameters"},
    {"name": "X_KH", "units": "mole_per_second_per_l_mito_volume_per_molar_per_molar", "component": "parameters"},
    {"name": "X_Hle", "units": "mole_per_second_per_l_mito_volume_per_molar_per_mv", "component": "parameters"},
    {"name": "J_AtC", "units": "mole_per_second_per_l_cyto_volume", "component": "parameters"},
    {"name": "dGf1_H2O", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_O2", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_NADH", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_NAD", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_QH2", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_COQ", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_ATP", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_ADP", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_AMP", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_GTP", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_GDP", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_Cred", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_Cox", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_Pi", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_PCr", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_Cr", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_FADH2", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_FAD", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_COASH", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_ACCOA", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_OAA", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_CIT", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_ICIT", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_AKG", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_SCOA", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_SUC", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_FUM", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_MAL", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_ASP", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_GLU", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_CO2_tot", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_PYR", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_GLC", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "dGf1_G6P", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "K_Mg", "units": "molar", "component": "P_COASH"},
    {"name": "K_K", "units": "molar", "component": "P_COASH"},
    {"name": "K_H", "units": "molar", "component": "P_OAA"},
    {"name": "K_K", "units": "molar", "component": "P_OAA"},
    {"name": "K_K", "units": "molar", "component": "P_ICIT"},
    {"name": "K_Mg", "units": "molar", "component": "P_SCOA"},
    {"name": "K_K", "units": "molar", "component": "P_SCOA"},
    {"name": "K_Mg", "units": "molar", "component": "P_FUM"},
    {"name": "K_K", "units": "molar", "component": "P_FUM"},
    {"name": "K_Mg", "units": "molar", "component": "P_CO2_tot"},
    {"name": "K_K", "units": "molar", "component": "P_CO2_tot"},
    {"name": "K_H", "units": "molar", "component": "P_PYR"},
    {"name": "K_K", "units": "molar", "component": "P_PYR"},
    {"name": "K_Mg", "units": "molar", "component": "P_G6P"},
    {"name": "K_K", "units": "molar", "component": "P_G6P"},
    {"name": "K_K", "units": "molar", "component": "P_GLU"},
    {"name": "K_K", "units": "molar", "component": "P_ASP"},
    {"name": "K_H", "units": "molar", "component": "P_GLC"},
    {"name": "K_Mg", "units": "molar", "component": "P_GLC"},
    {"name": "K_K", "units": "molar", "component": "P_GLC"},
    {"name": "K_H", "units": "molar", "component": "P_NAD"},
    {"name": "K_Mg", "units": "molar", "component": "P_NAD"},
    {"name": "K_K", "units": "molar", "component": "P_NAD"},
    {"name": "K_H", "units": "molar", "component": "P_NADH"},
    {"name": "K_Mg", "units": "molar", "component": "P_NADH"},
    {"name": "K_K", "units": "molar", "component": "P_NADH"},
    {"name": "K_H", "units": "molar", "component": "P_QH2"},
    {"name": "K_Mg", "units": "molar", "component": "P_QH2"},
    {"name": "K_K", "units": "molar", "component": "P_QH2"},
    {"name": "K_H", "units": "molar", "component": "P_COQ"},
    {"name": "K_Mg", "units": "molar", "component": "P_COQ"},
    {"name": "K_K", "units": "molar", "component": "P_COQ"},
    {"name": "K_H", "units": "molar", "component": "P_ACCOA"},
    {"name": "K_Mg", "units": "molar", "component": "P_ACCOA"},
    {"name": "K_K", "units": "molar", "component": "P_ACCOA"},
    {"name": "K_H", "units": "molar", "component": "P_AKG"},
    {"name": "K_Mg", "units": "molar", "component": "P_AKG"},
    {"name": "K_K", "units": "molar", "component": "P_AKG"},
    {"name": "K_H", "units": "molar", "component": "P_O2"},
    {"name": "K_Mg", "units": "molar", "component": "P_O2"},
    {"name": "K_K", "units": "molar", "component": "P_O2"},
    {"name": "K_H", "units": "molar", "component": "P_FADH2"},
    {"name": "K_Mg", "units": "molar", "component": "P_FADH2"},
    {"name": "K_K", "units": "molar", "component": "P_FADH2"},
    {"name": "K_H", "units": "molar", "component": "P_FAD"},
    {"name": "K_Mg", "units": "molar", "component": "P_FAD"},
    {"name": "K_K", "units": "molar", "component": "P_FAD"},
    {"name": "K_H", "units": "molar", "component": "P_H"},
    {"name": "K_Mg", "units": "molar", "component": "P_H"},
    {"name": "K_K", "units": "molar", "component": "P_H"},
    {"name": "K_H", "units": "molar", "component": "P_Mg"},
    {"name": "K_Mg", "units": "molar", "component": "P_Mg"},
    {"name": "K_K", "units": "molar", "component": "P_Mg"},
    {"name": "K_H", "units": "molar", "component": "P_K"},
    {"name": "K_Mg", "units": "molar", "component": "P_K"},
    {"name": "K_K", "units": "molar", "component": "P_K"},
    {"name": "K_iACCOA", "units": "molar", "component": "J_pdh"},
    {"name": "K_iNADH", "units": "molar", "component": "J_pdh"},
    {"name": "K_mA", "units": "molar", "component": "J_pdh"},
    {"name": "K_mB", "units": "molar", "component": "J_pdh"},
    {"name": "K_mC", "units": "molar", "component": "J_pdh"},
    {"name": "minCon", "units": "molar", "component": "J_pdh"},
    {"name": "K_iCIT", "units": "molar", "component": "J_cits"},
    {"name": "K_iSCOA", "units": "molar", "component": "J_cits"},
    {"name": "K_iCOASH", "units": "molar", "component": "J_cits"},
    {"name": "K_iAMP", "units": "molar", "component": "J_cits"},
    {"name": "K_iADP", "units": "molar", "component": "J_cits"},
    {"name": "K_iATP", "units": "molar", "component": "J_cits"},
    {"name": "K_mB", "units": "molar", "component": "J_cits"},
    {"name": "K_mA", "units": "molar", "component": "J_cits"},
    {"name": "K_ia", "units": "molar", "component": "J_cits"},
    {"name": "K_mA", "units": "molar", "component": "J_acon"},
    {"name": "K_mP", "units": "molar", "component": "J_acon"},
    {"name": "K_iATP", "units": "molar", "component": "J_isod"},
    {"name": "K_aADP", "units": "molar", "component": "J_isod"},
    {"name": "K_iq", "units": "molar", "component": "J_isod"},
    {"name": "n_H", "units": "dimensionless", "component": "J_isod"},
    {"name": "K_ib", "units": "molar", "component": "J_isod"},
    {"name": "K_mA", "units": "molar", "component": "J_isod"},
    {"name": "K_mB", "units": "molar", "component": "J_isod"},
    {"name": "minCon", "units": "molar", "component": "J_isod"},
    {"name": "K_iATP", "units": "molar", "component": "J_akgd"},
    {"name": "K_aADP", "units": "molar", "component": "J_akgd"},
    {"name": "K_ir2", "units": "molar", "component": "J_akgd"},
    {"name": "K_ir1", "units": "molar", "component": "J_akgd"},
    {"name": "K_mC", "units": "molar", "component": "J_akgd"},
    {"name": "K_iq", "units": "molar", "component": "J_akgd"},
    {"name": "K_mB", "units": "molar", "component": "J_akgd"},
    {"name": "K_mA", "units": "molar", "component": "J_akgd"},
    {"name": "minCon", "units": "molar", "component": "J_akgd"},
    {"name": "K_mC", "units": "molar", "component": "J_scoas"},
    {"name": "K_ib", "units": "molar", "component": "J_scoas"},
    {"name": "K_ia", "units": "molar", "component": "J_scoas"},
    {"name": "K_ir", "units": "molar", "component": "J_scoas"},
    {"name": "K_iq", "units": "molar", "component": "J_scoas"},
    {"name": "K_mP", "units": "molar", "component": "J_scoas"},
    {"name": "K_ip", "units": "molar", "component": "J_scoas"},
    {"name": "K_mA", "units": "molar", "component": "J_scoas"},
    {"name": "K_ic", "units": "molar", "component": "J_scoas"},
    {"name": "K_mR", "units": "molar", "component": "J_scoas"},
    {"name": "K_mB", "units": "molar", "component": "J_scoas"},
    {"name": "K_mQ", "units": "molar", "component": "J_scoas"},
    {"name": "K_mCOQ", "units": "molar", "component": "J_sdh"},
    {"name": "K_ia", "units": "molar", "component": "J_sdh"},
    {"name": "K_iq", "units": "molar", "component": "J_sdh"},
    {"name": "K_mQH2", "units": "molar", "component": "J_sdh"},
    {"name": "K_aFUM", "units": "molar", "component": "J_sdh"},
    {"name": "K_aSUC", "units": "molar", "component": "J_sdh"},
    {"name": "K_iOAA", "units": "molar", "component": "J_sdh"},
    {"name": "K_mSUC", "units": "molar", "component": "J_sdh"},
    {"name": "K_mFUM", "units": "molar", "component": "J_sdh"},
    {"name": "K_mFUM", "units": "molar", "component": "J_fum"},
    {"name": "K_mMAL", "units": "molar", "component": "J_fum"},
    {"name": "K_iGDP", "units": "molar", "component": "J_fum"},
    {"name": "K_iGTP", "units": "molar", "component": "J_fum"},
    {"name": "K_iADP", "units": "molar", "component": "J_fum"},
    {"name": "K_iATP", "units": "molar", "component": "J_fum"},
    {"name": "K_iCIT", "units": "molar", "component": "J_fum"},
    {"name": "K_mMAL", "units": "molar", "component": "J_mdh"},
    {"name": "K_ia", "units": "molar", "component": "J_mdh"},
    {"name": "K_mOAA", "units": "molar", "component": "J_mdh"},
    {"name": "K_iq", "units": "molar", "component": "J_mdh"},
    {"name": "K_iAMP", "units": "molar", "component": "J_mdh"},
    {"name": "K_iADP", "units": "molar", "component": "J_mdh"},
    {"name": "K_iATP", "units": "molar", "component": "J_mdh"},
    {"name": "K_ib", "units": "molar", "component": "J_mdh"},
    {"name": "K_ip", "units": "molar", "component": "J_mdh"},
    {"name": "K_mNAD", "units": "molar", "component": "J_mdh"},
    {"name": "K_mNADH", "units": "molar", "component": "J_mdh"},
    {"name": "K_mB", "units": "molar", "component": "J_ndk"},
    {"name": "K_ia", "units": "molar", "component": "J_ndk"},
    {"name": "K_ip", "units": "molar", "component": "J_ndk"},
    {"name": "K_mQ", "units": "molar", "component": "J_ndk"},
    {"name": "K_iAMP", "units": "molar", "component": "J_ndk"},
    {"name": "K_iq", "units": "molar", "component": "J_ndk"},
    {"name": "K_mA", "units": "molar", "component": "J_ndk"},
    {"name": "K_mP", "units": "molar", "component": "J_ndk"},
    {"name": "minCon", "units": "molar", "component": "J_ndk"},
    {"name": "K_ib", "units": "molar", "component": "J_ndk"},
    {"name": "K_mB", "units": "molar", "component": "J_got"},
    {"name": "K_ia", "units": "molar", "component": "J_got"},
    {"name": "K_ip", "units": "molar", "component": "J_got"},
    {"name": "K_mQ", "units": "molar", "component": "J_got"},
    {"name": "K_iAKG", "units": "molar", "component": "J_got"},
    {"name": "K_iq", "units": "molar", "component": "J_got"},
    {"name": "K_mA", "units": "molar", "component": "J_got"},
    {"name": "K_mP", "units": "molar", "component": "J_got"},
    {"name": "minCon", "units": "molar", "component": "J_got"},
    {"name": "K_ib", "units": "molar", "component": "J_got"},
    {"name": "K_mAKGi", "units": "molar", "component": "J_AKGMAL"},
    {"name": "K_mMALx", "units": "molar", "component": "J_AKGMAL"},
    {"name": "K_mAKGx", "units": "molar", "component": "J_AKGMAL"},
    {"name": "K_mMALi", "units": "molar", "component": "J_AKGMAL"},
    {"name": "pKa_ASPGLU", "units": "dimensionless", "component": "J_ASPGLU"},
    {"name": "K_iGLUx", "units": "molar", "component": "J_ASPGLU"},
    {"name": "m", "units": "dimensionless", "component": "J_ASPGLU"},
    {"name": "K_iGLUi", "units": "molar", "component": "J_ASPGLU"},
    {"name": "K_iASPi", "units": "molar", "component": "J_ASPGLU"},
    {"name": "K_iASPx", "units": "molar", "component": "J_ASPGLU"},
    {"name": "zero", "units": "micrometer_per_second", "component": "J_FUMt"},
    {"name": "minCon", "units": "molar", "component": "J_C3"},
    {"name": "minCon", "units": "molar", "component": "J_C4"},
    {"name": "minCond", "units": "molar", "component": "J_ANT"},
    {"name": "minCond", "units": "millivolt", "component": "J_Hle"},
    {"name": "K_ib", "units": "molar", "component": "J_HK"},
    {"name": "Ki_G6P", "units": "molar", "component": "J_HK"},
    {"name": "K_mP", "units": "molar", "component": "J_HK"},
    {"name": "K_iq", "units": "molar", "component": "J_HK"},
    {"name": "K_ip", "units": "molar", "component": "J_HK"},
    {"name": "K_mA", "units": "molar", "component": "J_HK"},
    {"name": "K_ia", "units": "molar", "component": "J_HK"},
    {"name": "K_mB", "units": "molar", "component": "J_HK"},
    {"name": "K_mQ", "units": "molar", "component": "J_HK"},
    {"name": "X_CK", "units": "mole_per_second_per_l_cyto_volume_per_molar_per_molar", "component": "J_CKc"},
    {"name": "X_AK", "units": "mole_per_second_per_l_mito_volume_per_molar_per_molar", "component": "J_AK"},
    {"name": "dAMP_x_dt", "units": "molar_per_second", "component": "dAMP_x_dt"},
    {"name": "dO2_x_dt", "units": "molar_per_second", "component": "dO2_x_dt"},
    {"name": "dCO2_tot_x_dt", "units": "molar_per_second", "component": "dCO2_tot_x_dt"},
    {"name": "conversion_factor", "units": "mito_per_cyto", "component": "dPI_c_dt"},
    {"name": "conversion_factor", "units": "mito_per_cyto", "component": "dATP_c_dt"},
    {"name": "conversion_factor", "units": "mito_per_cyto", "component": "dADP_c_dt"},
    {"name": "conversion_factor", "units": "mito_per_cyto", "component": "dAMP_c_dt"},
    {"name": "dFAD_x_dt", "units": "molar_per_second", "component": "dFAD_x_dt"},
    {"name": "dFADH2_x_dt", "units": "molar_per_second", "component": "dFAD_x_dt"},
    {"name": "K_BX", "units": "molar", "component": "BINDING_IONS"},
    {"name": "B_x", "units": "molar", "component": "BINDING_IONS"}
]

COMPUTED_CONSTANT_INFO = [
    {"name": "W_c", "units": "l_water_per_l_cyto", "component": "parameters"},
    {"name": "V_mito", "units": "mito_per_cell", "component": "parameters"},
    {"name": "V_cyto", "units": "cyto_per_cell", "component": "parameters"},
    {"name": "X_HK", "units": "mole_per_second_per_l_cyto_volume", "component": "parameters"},
    {"name": "RT", "units": "kilojoule_per_mole", "component": "thermodynamic_data"},
    {"name": "K_H", "units": "molar", "component": "P_ATP"},
    {"name": "K_Mg", "units": "molar", "component": "P_ATP"},
    {"name": "K_K", "units": "molar", "component": "P_ATP"},
    {"name": "K_H", "units": "molar", "component": "P_ADP"},
    {"name": "K_Mg", "units": "molar", "component": "P_ADP"},
    {"name": "K_K", "units": "molar", "component": "P_ADP"},
    {"name": "K_H", "units": "molar", "component": "P_AMP"},
    {"name": "K_Mg", "units": "molar", "component": "P_AMP"},
    {"name": "K_K", "units": "molar", "component": "P_AMP"},
    {"name": "K_H", "units": "molar", "component": "P_GTP"},
    {"name": "K_Mg", "units": "molar", "component": "P_GTP"},
    {"name": "K_K", "units": "molar", "component": "P_GTP"},
    {"name": "K_H", "units": "molar", "component": "P_GDP"},
    {"name": "K_Mg", "units": "molar", "component": "P_GDP"},
    {"name": "K_K", "units": "molar", "component": "P_GDP"},
    {"name": "K_H", "units": "molar", "component": "P_PI"},
    {"name": "K_Mg", "units": "molar", "component": "P_PI"},
    {"name": "K_K", "units": "molar", "component": "P_PI"},
    {"name": "K_H", "units": "molar", "component": "P_COASH"},
    {"name": "K_Mg", "units": "molar", "component": "P_OAA"},
    {"name": "K_H", "units": "molar", "component": "P_CIT"},
    {"name": "K_Mg", "units": "molar", "component": "P_CIT"},
    {"name": "K_K", "units": "molar", "component": "P_CIT"},
    {"name": "K_H", "units": "molar", "component": "P_ICIT"},
    {"name": "K_Mg", "units": "molar", "component": "P_ICIT"},
    {"name": "K_H", "units": "molar", "component": "P_SCOA"},
    {"name": "K_H", "units": "molar", "component": "P_SUC"},
    {"name": "K_Mg", "units": "molar", "component": "P_SUC"},
    {"name": "K_K", "units": "molar", "component": "P_SUC"},
    {"name": "K_H", "units": "molar", "component": "P_FUM"},
    {"name": "K_H", "units": "molar", "component": "P_MAL"},
    {"name": "K_Mg", "units": "molar", "component": "P_MAL"},
    {"name": "K_K", "units": "molar", "component": "P_MAL"},
    {"name": "K_H", "units": "molar", "component": "P_CO2_tot"},
    {"name": "K_Mg", "units": "molar", "component": "P_PYR"},
    {"name": "K_H", "units": "molar", "component": "P_G6P"},
    {"name": "K_H", "units": "molar", "component": "P_GLU"},
    {"name": "K_Mg", "units": "molar", "component": "P_GLU"},
    {"name": "K_H", "units": "molar", "component": "P_ASP"},
    {"name": "K_Mg", "units": "molar", "component": "P_ASP"},
    {"name": "P_GLC_c", "units": "dimensionless", "component": "P_GLC"},
    {"name": "P_NAD_x", "units": "dimensionless", "component": "P_NAD"},
    {"name": "P_NADH_x", "units": "dimensionless", "component": "P_NADH"},
    {"name": "P_QH2_x", "units": "dimensionless", "component": "P_QH2"},
    {"name": "P_COQ_x", "units": "dimensionless", "component": "P_COQ"},
    {"name": "P_ACCOA_x", "units": "dimensionless", "component": "P_ACCOA"},
    {"name": "P_AKG_x", "units": "dimensionless", "component": "P_AKG"},
    {"name": "P_O2_x", "units": "dimensionless", "component": "P_O2"},
    {"name": "P_FADH2_x", "units": "dimensionless", "component": "P_FADH2"},
    {"name": "P_FAD_x", "units": "dimensionless", "component": "P_FAD"},
    {"name": "P_H_x", "units": "dimensionless", "component": "P_H"},
    {"name": "P_Mg_x", "units": "dimensionless", "component": "P_Mg"},
    {"name": "P_K_x", "units": "dimensionless", "component": "P_K"},
    {"name": "dGr0_pdh", "units": "kilojoule_per_mole", "component": "J_pdh"},
    {"name": "K0_eq_pdh", "units": "molar", "component": "J_pdh"},
    {"name": "dGr0_cits", "units": "kilojoule_per_mole", "component": "J_cits"},
    {"name": "K0_eq_cits", "units": "molar_squared", "component": "J_cits"},
    {"name": "dGr0_acon", "units": "kilojoule_per_mole", "component": "J_acon"},
    {"name": "K0_eq_acon", "units": "dimensionless", "component": "J_acon"},
    {"name": "dGr0_isod", "units": "kilojoule_per_mole", "component": "J_isod"},
    {"name": "K0_eq_isod", "units": "molar_cubed", "component": "J_isod"},
    {"name": "dGr0_akgd", "units": "kilojoule_per_mole", "component": "J_akgd"},
    {"name": "K0_eq_akgd", "units": "molar", "component": "J_akgd"},
    {"name": "dGr0_scoas", "units": "kilojoule_per_mole", "component": "J_scoas"},
    {"name": "K0_eq_scoas", "units": "molar", "component": "J_scoas"},
    {"name": "dGr0_sdh", "units": "kilojoule_per_mole", "component": "J_sdh"},
    {"name": "K0_eq_sdh", "units": "dimensionless", "component": "J_sdh"},
    {"name": "dGr0_fum", "units": "kilojoule_per_mole", "component": "J_fum"},
    {"name": "K0_eq_fum", "units": "dimensionless", "component": "J_fum"},
    {"name": "dGr0_mdh", "units": "kilojoule_per_mole", "component": "J_mdh"},
    {"name": "K0_eq_mdh", "units": "molar", "component": "J_mdh"},
    {"name": "dGr0_ndk", "units": "kilojoule_per_mole", "component": "J_ndk"},
    {"name": "K0_eq_ndk", "units": "dimensionless", "component": "J_ndk"},
    {"name": "dGr0_got", "units": "kilojoule_per_mole", "component": "J_got"},
    {"name": "K0_eq_got", "units": "dimensionless", "component": "J_got"},
    {"name": "K_hASPGLU", "units": "molar", "component": "J_ASPGLU"},
    {"name": "dGr0_C1", "units": "kilojoule_per_mole", "component": "J_C1"},
    {"name": "dGr0_C3", "units": "kilojoule_per_mole", "component": "J_C3"},
    {"name": "dGr0_C4", "units": "kilojoule_per_mole", "component": "J_C4"},
    {"name": "dGr0_F1", "units": "kilojoule_per_mole", "component": "J_F1"},
    {"name": "dGr0_HK", "units": "kilojoule_per_mole", "component": "J_HK"},
    {"name": "K_eq_HK", "units": "molar", "component": "J_HK"},
    {"name": "K_CK", "units": "per_molar", "component": "J_CKc"},
    {"name": "dGr0_AK", "units": "kilojoule_per_mole", "component": "J_AK"},
    {"name": "K_eq_AK", "units": "dimensionless", "component": "J_AK"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dPYR_c_dt"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dCIT_c_dt"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dICIT_c_dt"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dAKG_c_dt"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dSUC_c_dt"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dFUM_c_dt"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dMAL_c_dt"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dGLU_c_dt"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dASP_c_dt"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dPI_c_dt"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dATP_c_dt"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dADP_c_dt"},
    {"name": "Rm_cyto", "units": "mito_per_cyto", "component": "dAMP_c_dt"},
    {"name": "FADH2_x", "units": "molar", "component": "dFAD_x_dt"},
    {"name": "FAD_x", "units": "molar", "component": "dFAD_x_dt"},
    {"name": "dH_x_dt", "units": "molar_per_second", "component": "dH_x_dt"},
    {"name": "dMg_x_dt", "units": "molar_per_second", "component": "dMg_x_dt"},
    {"name": "dK_x_dt", "units": "molar_per_second", "component": "dK_x_dt"},
    {"name": "J_Mg_t", "units": "molar_per_second", "component": "BINDING_IONS"}
]

ALGEBRAIC_VARIABLE_INFO = [
    {"name": "P_ATP_x", "units": "dimensionless", "component": "P_ATP"},
    {"name": "K_i", "units": "molar", "component": "dK_i_dt"},
    {"name": "Mg_i", "units": "molar", "component": "dMg_i_dt"},
    {"name": "H_i", "units": "molar", "component": "dH_i_dt"},
    {"name": "P_ATP_i", "units": "dimensionless", "component": "P_ATP"},
    {"name": "P_ATP_c", "units": "dimensionless", "component": "P_ATP"},
    {"name": "uATP_x", "units": "molar", "component": "P_ATP"},
    {"name": "mATP_c", "units": "molar", "component": "P_ATP"},
    {"name": "P_ADP_x", "units": "dimensionless", "component": "P_ADP"},
    {"name": "P_ADP_i", "units": "dimensionless", "component": "P_ADP"},
    {"name": "P_ADP_c", "units": "dimensionless", "component": "P_ADP"},
    {"name": "uADP_x", "units": "molar", "component": "P_ADP"},
    {"name": "mADP_c", "units": "molar", "component": "P_ADP"},
    {"name": "P_AMP_x", "units": "dimensionless", "component": "P_AMP"},
    {"name": "P_AMP_i", "units": "dimensionless", "component": "P_AMP"},
    {"name": "P_AMP_c", "units": "dimensionless", "component": "P_AMP"},
    {"name": "uAMP_x", "units": "molar", "component": "P_AMP"},
    {"name": "P_GTP_x", "units": "dimensionless", "component": "P_GTP"},
    {"name": "P_GTP_i", "units": "dimensionless", "component": "P_GTP"},
    {"name": "P_GTP_c", "units": "dimensionless", "component": "P_GTP"},
    {"name": "uGTP_x", "units": "molar", "component": "P_GTP"},
    {"name": "P_GDP_x", "units": "dimensionless", "component": "P_GDP"},
    {"name": "P_GDP_i", "units": "dimensionless", "component": "P_GDP"},
    {"name": "P_GDP_c", "units": "dimensionless", "component": "P_GDP"},
    {"name": "uGDP_x", "units": "molar", "component": "P_GDP"},
    {"name": "P_PI_x", "units": "dimensionless", "component": "P_PI"},
    {"name": "P_PI_i", "units": "dimensionless", "component": "P_PI"},
    {"name": "P_PI_c", "units": "dimensionless", "component": "P_PI"},
    {"name": "hPI_x", "units": "molar", "component": "P_PI"},
    {"name": "hPI_i", "units": "molar", "component": "P_PI"},
    {"name": "P_COASH_x", "units": "dimensionless", "component": "P_COASH"},
    {"name": "P_COASH_i", "units": "dimensionless", "component": "P_COASH"},
    {"name": "P_COASH_c", "units": "dimensionless", "component": "P_COASH"},
    {"name": "P_OAA_x", "units": "dimensionless", "component": "P_OAA"},
    {"name": "P_OAA_i", "units": "dimensionless", "component": "P_OAA"},
    {"name": "P_OAA_c", "units": "dimensionless", "component": "P_OAA"},
    {"name": "P_CIT_x", "units": "dimensionless", "component": "P_CIT"},
    {"name": "P_CIT_i", "units": "dimensionless", "component": "P_CIT"},
    {"name": "P_CIT_c", "units": "dimensionless", "component": "P_CIT"},
    {"name": "uCIT_x", "units": "molar", "component": "P_CIT"},
    {"name": "uCIT_i", "units": "molar", "component": "P_CIT"},
    {"name": "hCIT_x", "units": "molar", "component": "P_CIT"},
    {"name": "hCIT_i", "units": "molar", "component": "P_CIT"},
    {"name": "P_ICIT_x", "units": "dimensionless", "component": "P_ICIT"},
    {"name": "P_ICIT_i", "units": "dimensionless", "component": "P_ICIT"},
    {"name": "P_ICIT_c", "units": "dimensionless", "component": "P_ICIT"},
    {"name": "P_SCOA_x", "units": "dimensionless", "component": "P_SCOA"},
    {"name": "P_SCOA_i", "units": "dimensionless", "component": "P_SCOA"},
    {"name": "P_SCOA_c", "units": "dimensionless", "component": "P_SCOA"},
    {"name": "P_SUC_x", "units": "dimensionless", "component": "P_SUC"},
    {"name": "P_SUC_i", "units": "dimensionless", "component": "P_SUC"},
    {"name": "P_SUC_c", "units": "dimensionless", "component": "P_SUC"},
    {"name": "P_FUM_x", "units": "dimensionless", "component": "P_FUM"},
    {"name": "P_FUM_i", "units": "dimensionless", "component": "P_FUM"},
    {"name": "P_FUM_c", "units": "dimensionless", "component": "P_FUM"},
    {"name": "P_MAL_x", "units": "dimensionless", "component": "P_MAL"},
    {"name": "P_MAL_i", "units": "dimensionless", "component": "P_MAL"},
    {"name": "P_MAL_c", "units": "dimensionless", "component": "P_MAL"},
    {"name": "P_CO2_tot_x", "units": "dimensionless", "component": "P_CO2_tot"},
    {"name": "P_CO2_tot_i", "units": "dimensionless", "component": "P_CO2_tot"},
    {"name": "P_CO2_tot_c", "units": "dimensionless", "component": "P_CO2_tot"},
    {"name": "P_PYR_x", "units": "dimensionless", "component": "P_PYR"},
    {"name": "P_PYR_i", "units": "dimensionless", "component": "P_PYR"},
    {"name": "P_PYR_c", "units": "dimensionless", "component": "P_PYR"},
    {"name": "P_G6P_x", "units": "dimensionless", "component": "P_G6P"},
    {"name": "P_G6P_i", "units": "dimensionless", "component": "P_G6P"},
    {"name": "P_G6P_c", "units": "dimensionless", "component": "P_G6P"},
    {"name": "P_GLU_x", "units": "dimensionless", "component": "P_GLU"},
    {"name": "P_GLU_i", "units": "dimensionless", "component": "P_GLU"},
    {"name": "P_GLU_c", "units": "dimensionless", "component": "P_GLU"},
    {"name": "P_ASP_x", "units": "dimensionless", "component": "P_ASP"},
    {"name": "P_ASP_i", "units": "dimensionless", "component": "P_ASP"},
    {"name": "P_ASP_c", "units": "dimensionless", "component": "P_ASP"},
    {"name": "K_eq_pdh", "units": "dimensionless", "component": "J_pdh"},
    {"name": "alpha_i1", "units": "dimensionless", "component": "J_pdh"},
    {"name": "alpha_i2", "units": "dimensionless", "component": "J_pdh"},
    {"name": "NAD_x", "units": "molar", "component": "dNAD_x_dt"},
    {"name": "J_pdh", "units": "mole_per_second_per_l_mito_volume", "component": "J_pdh"},
    {"name": "K_eq_cits", "units": "dimensionless", "component": "J_cits"},
    {"name": "alpha_i1", "units": "dimensionless", "component": "J_cits"},
    {"name": "alpha_i2", "units": "dimensionless", "component": "J_cits"},
    {"name": "J_cits", "units": "mole_per_second_per_l_mito_volume", "component": "J_cits"},
    {"name": "K_eq_acon", "units": "dimensionless", "component": "J_acon"},
    {"name": "V_mr", "units": "mole_per_second_per_l_mito_volume", "component": "J_acon"},
    {"name": "J_acon", "units": "mole_per_second_per_l_mito_volume", "component": "J_acon"},
    {"name": "K_eq_isod", "units": "molar", "component": "J_isod"},
    {"name": "alpha_i", "units": "dimensionless", "component": "J_isod"},
    {"name": "J_isod", "units": "mole_per_second_per_l_mito_volume", "component": "J_isod"},
    {"name": "K_eq_akgd", "units": "dimensionless", "component": "J_akgd"},
    {"name": "alpha_i", "units": "dimensionless", "component": "J_akgd"},
    {"name": "J_akgd", "units": "mole_per_second_per_l_mito_volume", "component": "J_akgd"},
    {"name": "K_eq_scoas", "units": "dimensionless", "component": "J_scoas"},
    {"name": "V_mr", "units": "mole_per_second_per_l_mito_volume", "component": "J_scoas"},
    {"name": "J_scoas", "units": "mole_per_second_per_l_mito_volume", "component": "J_scoas"},
    {"name": "K_eq_sdh", "units": "dimensionless", "component": "J_sdh"},
    {"name": "V_mr", "units": "mole_per_second_per_l_mito_volume", "component": "J_sdh"},
    {"name": "alpha_i", "units": "dimensionless", "component": "J_sdh"},
    {"name": "COQ_x", "units": "molar", "component": "dCOQ_x_dt"},
    {"name": "J_sdh", "units": "mole_per_second_per_l_mito_volume", "component": "J_sdh"},
    {"name": "K_eq_fum", "units": "dimensionless", "component": "J_fum"},
    {"name": "V_mr", "units": "mole_per_second_per_l_mito_volume", "component": "J_fum"},
    {"name": "alpha_i", "units": "dimensionless", "component": "J_fum"},
    {"name": "J_fum", "units": "mole_per_second_per_l_mito_volume", "component": "J_fum"},
    {"name": "K_eq_mdh", "units": "dimensionless", "component": "J_mdh"},
    {"name": "V_mr", "units": "mole_per_second_per_l_mito_volume", "component": "J_mdh"},
    {"name": "alpha_i", "units": "dimensionless", "component": "J_mdh"},
    {"name": "J_mdh", "units": "mole_per_second_per_l_mito_volume", "component": "J_mdh"},
    {"name": "K_eq_ndk", "units": "dimensionless", "component": "J_ndk"},
    {"name": "V_mr", "units": "mole_per_second_per_l_mito_volume", "component": "J_ndk"},
    {"name": "alpha_i", "units": "dimensionless", "component": "J_ndk"},
    {"name": "J_ndk_f", "units": "mole_per_second_per_l_mito_volume", "component": "J_ndk"},
    {"name": "J_ndk", "units": "mole_per_second_per_l_mito_volume", "component": "J_ndk"},
    {"name": "K_eq_got", "units": "dimensionless", "component": "J_got"},
    {"name": "V_mr", "units": "mole_per_second_per_l_mito_volume", "component": "J_got"},
    {"name": "alpha_i", "units": "dimensionless", "component": "J_got"},
    {"name": "J_got_f", "units": "mole_per_second_per_l_mito_volume", "component": "J_got"},
    {"name": "J_got", "units": "mole_per_second_per_l_mito_volume", "component": "J_got"},
    {"name": "J_PYRH", "units": "mole_per_second_per_l_mito_volume", "component": "J_PYRH"},
    {"name": "J_GLUH", "units": "mole_per_second_per_l_mito_volume", "component": "J_GLUH"},
    {"name": "J_CITMAL", "units": "mole_per_second_per_l_mito_volume", "component": "J_CITMAL"},
    {"name": "J_AKGMAL", "units": "mole_per_second_per_l_mito_volume", "component": "J_AKGMAL"},
    {"name": "J_MALPI", "units": "mole_per_second_per_l_mito_volume", "component": "J_MALPI"},
    {"name": "K_eqASPGLU", "units": "dimensionless", "component": "J_ASPGLU"},
    {"name": "J_ASPGLU", "units": "mole_per_second_per_l_mito_volume", "component": "J_ASPGLU"},
    {"name": "J_SUCMAL", "units": "mole_per_second_per_l_mito_volume", "component": "J_SUCMAL"},
    {"name": "J_PYRt", "units": "mole_per_second_per_l_mito_volume", "component": "J_PYRt"},
    {"name": "J_CITt", "units": "mole_per_second_per_l_mito_volume", "component": "J_CITt"},
    {"name": "J_MALt", "units": "mole_per_second_per_l_mito_volume", "component": "J_MALt"},
    {"name": "J_AKGt", "units": "mole_per_second_per_l_mito_volume", "component": "J_AKGt"},
    {"name": "J_SUCt", "units": "mole_per_second_per_l_mito_volume", "component": "J_SUCt"},
    {"name": "J_GLUt", "units": "mole_per_second_per_l_mito_volume", "component": "J_GLUt"},
    {"name": "J_ASPt", "units": "mole_per_second_per_l_mito_volume", "component": "J_ASPt"},
    {"name": "J_FUMt", "units": "mole_per_second_per_l_mito_volume", "component": "J_FUMt"},
    {"name": "J_ICITt", "units": "mole_per_second_per_l_mito_volume", "component": "J_ICITt"},
    {"name": "J_ADPt", "units": "mole_per_second_per_l_mito_volume", "component": "J_ADPt"},
    {"name": "J_ATPt", "units": "mole_per_second_per_l_mito_volume", "component": "J_ATPt"},
    {"name": "J_AMPt", "units": "mole_per_second_per_l_mito_volume", "component": "J_AMPt"},
    {"name": "J_PIt", "units": "mole_per_second_per_l_mito_volume", "component": "J_PIt"},
    {"name": "K_eq_C1", "units": "per_molar", "component": "J_C1"},
    {"name": "K_app_C1", "units": "dimensionless", "component": "J_C1"},
    {"name": "J_C1", "units": "mole_per_second_per_l_mito_volume", "component": "J_C1"},
    {"name": "K_eq_C3", "units": "molar_squared", "component": "J_C3"},
    {"name": "K_app_C3", "units": "dimensionless", "component": "J_C3"},
    {"name": "QH2_x", "units": "molar", "component": "J_C3"},
    {"name": "COQ_x", "units": "molar", "component": "J_C3"},
    {"name": "Cox_i", "units": "molar", "component": "dCox_i_dt"},
    {"name": "J_C3", "units": "mole_per_second_per_l_mito_volume", "component": "J_C3"},
    {"name": "K_eq_C4", "units": "dimensionless", "component": "J_C4"},
    {"name": "K_app_C4", "units": "dimensionless", "component": "J_C4"},
    {"name": "O2_x", "units": "molar", "component": "J_C4"},
    {"name": "J_C4", "units": "mole_per_second_per_l_mito_volume", "component": "J_C4"},
    {"name": "K_eq_F1", "units": "per_molar_squared", "component": "J_F1"},
    {"name": "K_app_F1", "units": "per_molar", "component": "J_F1"},
    {"name": "J_F1", "units": "mole_per_second_per_l_mito_volume", "component": "J_F1"},
    {"name": "J_ANT", "units": "mole_per_second_per_l_mito_volume", "component": "J_ANT"},
    {"name": "J_PIHt", "units": "mole_per_second_per_l_mito_volume", "component": "J_PIHt"},
    {"name": "J_Hle", "units": "mole_per_second_per_l_mito_volume", "component": "J_Hle"},
    {"name": "J_KH", "units": "mole_per_second_per_l_mito_volume", "component": "J_KH"},
    {"name": "Kapp_HK", "units": "dimensionless", "component": "J_HK"},
    {"name": "Kapp_HK_m", "units": "dimensionless", "component": "J_HK"},
    {"name": "J_HK", "units": "mole_per_second_per_l_cyto_volume", "component": "J_HK"},
    {"name": "Cr_c", "units": "molar", "component": "J_CKc"},
    {"name": "J_CKc", "units": "mole_per_second_per_l_cyto_volume", "component": "J_CKc"},
    {"name": "Kapp_AKi", "units": "dimensionless", "component": "J_AK"},
    {"name": "Kapp_AKc", "units": "dimensionless", "component": "J_AK"},
    {"name": "J_AKi", "units": "mole_per_second_per_l_mito_volume", "component": "J_AK"},
    {"name": "J_AKc", "units": "mole_per_second_per_l_mito_volume", "component": "J_AK"},
    {"name": "dNADH_x_dt", "units": "molar_per_second", "component": "dNADH_x_dt"},
    {"name": "dNAD_x_dt", "units": "molar_per_second", "component": "dNAD_x_dt"},
    {"name": "dQH2_x_dt", "units": "molar_per_second", "component": "dQH2_x_dt"},
    {"name": "dCOQ_x_dt", "units": "molar_per_second", "component": "dCOQ_x_dt"},
    {"name": "dATP_x_dt", "units": "molar_per_second", "component": "dATP_x_dt"},
    {"name": "dADP_x_dt", "units": "molar_per_second", "component": "dADP_x_dt"},
    {"name": "dGTP_x_dt", "units": "molar_per_second", "component": "dGTP_x_dt"},
    {"name": "dGDP_x_dt", "units": "molar_per_second", "component": "dGDP_x_dt"},
    {"name": "dPI_x_dt", "units": "molar_per_second", "component": "dPI_x_dt"},
    {"name": "dPYR_x_dt", "units": "molar_per_second", "component": "dPYR_x_dt"},
    {"name": "dACCOA_x_dt", "units": "molar_per_second", "component": "dACCOA_x_dt"},
    {"name": "dCIT_x_dt", "units": "molar_per_second", "component": "dCIT_x_dt"},
    {"name": "dICIT_x_dt", "units": "molar_per_second", "component": "dICIT_x_dt"},
    {"name": "dAKG_x_dt", "units": "molar_per_second", "component": "dAKG_x_dt"},
    {"name": "dSCOA_x_dt", "units": "molar_per_second", "component": "dSCOA_x_dt"},
    {"name": "dCOASH_x_dt", "units": "molar_per_second", "component": "dCOASH_x_dt"},
    {"name": "dSUC_x_dt", "units": "molar_per_second", "component": "dSUC_x_dt"},
    {"name": "dFUM_x_dt", "units": "molar_per_second", "component": "dFUM_x_dt"},
    {"name": "dMAL_x_dt", "units": "molar_per_second", "component": "dMAL_x_dt"},
    {"name": "dOAA_x_dt", "units": "molar_per_second", "component": "dOAA_x_dt"},
    {"name": "dGLU_x_dt", "units": "molar_per_second", "component": "dGLU_x_dt"},
    {"name": "dASP_x_dt", "units": "molar_per_second", "component": "dASP_x_dt"},
    {"name": "D", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "phi_K", "units": "molar_per_second", "component": "BINDING_IONS"},
    {"name": "dMgB_dK", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "dHB_dMg", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "dHB_dK", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "alpha_Mg", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "phi_Mg", "units": "molar_per_second", "component": "BINDING_IONS"},
    {"name": "dKB_dMg", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "alpha_K", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "phi_H", "units": "molar_per_second", "component": "BINDING_IONS"},
    {"name": "dMgB_dH", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "alpha_H", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "dKB_dH", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "dHB_dH", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "dMgB_dMg", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "dKB_dK", "units": "dimensionless", "component": "BINDING_IONS"},
    {"name": "J_H_t", "units": "molar_per_second", "component": "BINDING_IONS"},
    {"name": "J_K_t", "units": "molar_per_second", "component": "BINDING_IONS"}
]


def eq_func(x, y):
    return 1.0 if x == y else 0.0


def gt_func(x, y):
    return 1.0 if x > y else 0.0


def and_func(x, y):
    return 1.0 if bool(x) & bool(y) else 0.0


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
    states[0] = 0.086878
    states[1] = 0.0046388
    states[2] = 5.7919e-8
    states[3] = 0.15
    states[4] = 0.005
    states[5] = 1.0e-7
    states[6] = 1.025e-11
    states[7] = 1.0e-9
    states[8] = 0.01
    states[9] = 1.0e-9
    states[10] = 1.0e-6
    states[11] = 2.7157e-10
    states[12] = 0.005
    states[13] = 2.9918e-4
    states[14] = 1.1574e-4
    states[15] = 6.815100000000001e-5
    states[16] = 1.0e-9
    states[17] = 2.5507e-12
    states[18] = 8.484200000000001e-21
    states[19] = 0.0030107
    states[20] = 1.2076e-11
    states[21] = 0.0214
    states[22] = 6.9627e-10
    states[23] = 8.9236e-4
    states[24] = 9.3558e-7
    states[25] = 4.7979e-11
    states[26] = 2.1681e-7
    states[27] = 7.8476e-9
    states[28] = 0.0
    states[29] = 3.2191e-8
    states[30] = 9.9311e-12
    states[31] = 1.0217e-4
    states[32] = 9.1804e-10
    states[33] = 5.7539e-12
    states[34] = 1.0e-9
    states[35] = 9.999500000000001e-10
    states[36] = -14.087
    states[37] = 4.4404e-9
    states[38] = 1.0e-9
    states[39] = 1.0e-9
    states[40] = 1.0e-9
    states[41] = 1.0e-9
    states[42] = 1.0e-9
    states[43] = 1.0e-9
    states[44] = 5.754e-12
    states[45] = 4.4404e-9
    states[46] = 1.0e-9
    states[47] = 1.0e-9
    states[48] = 1.0e-9
    states[49] = 1.0e-9
    states[50] = 1.0e-9
    states[51] = 1.0e-9
    states[52] = 1.0e-9
    states[53] = 1.0e-9
    states[54] = 1.1574e-4
    states[55] = 9.6996e-8
    states[56] = 6.499999999999999e-5
    states[57] = 1.0e-9
    states[58] = 1.0e-9
    states[59] = 1.0e-9
    constants[0] = 1.0
    constants[1] = 2.0
    constants[2] = 0.096484
    constants[3] = 0.651384
    constants[4] = 0.072376
    constants[5] = 5.99
    constants[6] = 2.725e5
    constants[7] = 3.0
    constants[8] = 327.0
    constants[9] = 85.0
    constants[10] = 85.0
    constants[11] = 3.5e-6
    constants[12] = 0.6
    constants[13] = 1.2e-4
    constants[14] = 2.97e-3
    constants[15] = 1.35e-3
    constants[16] = 2.7e-3
    constants[17] = 10.0e-3
    constants[18] = 42.7e-3
    constants[19] = 21.4e-3
    constants[20] = 1.0e-4
    constants[21] = 6.75e-6
    constants[22] = 0.205093643103884
    constants[23] = 9.82530750761898
    constants[24] = 0.027665411180519
    constants[25] = 0.492047553306503
    constants[26] = 0.087630003425524
    constants[27] = 6.04e-7
    constants[28] = 0.448520452008943
    constants[29] = 0.08578867843174
    constants[30] = 0.00707728025683
    constants[31] = 0.077060004692409
    constants[32] = 0.025543515147654
    constants[33] = 4.551391837332316
    constants[34] = 2.996779273769102e8
    constants[35] = 2.725114215177993e8
    constants[36] = 80.432110322866379
    constants[37] = 0.282091450119444
    constants[38] = 96.995618247389871
    constants[39] = 16.062441848715917
    constants[40] = 5.865621634754698e-5
    constants[41] = 3.236481869934019e4
    constants[42] = 0.790813746051711
    constants[43] = 3.248913595933763e-5
    constants[44] = 0.003474542589709
    constants[45] = 1.076088893810943e-4
    constants[46] = 8.120393248498723e3
    constants[47] = 0.007522124149343
    constants[48] = 3.335568500871044e7
    constants[49] = 0.00161251709168
    constants[50] = 4.758023126099895e6
    constants[51] = 3.02092849850504e2
    constants[52] = 0.0
    constants[53] = -235.74
    constants[54] = 16.4
    constants[55] = 39.31
    constants[56] = 18.1
    constants[57] = -23.3
    constants[58] = 65.17
    constants[59] = -2771.0
    constants[60] = -1903.96
    constants[61] = -1034.66
    constants[62] = -2771.0
    constants[63] = -1903.96
    constants[64] = -27.41
    constants[65] = -6.52
    constants[66] = -1098.27
    constants[67] = 0.0
    constants[68] = -252.68
    constants[69] = -67.6
    constants[70] = 19.55
    constants[71] = -0.72
    constants[72] = -178.19
    constants[73] = -794.74
    constants[74] = -1165.59
    constants[75] = -1158.94
    constants[76] = -793.41
    constants[77] = -507.55
    constants[78] = -690.44
    constants[79] = -603.32
    constants[80] = -842.66
    constants[81] = -692.26
    constants[82] = -692.4
    constants[83] = -530.71
    constants[84] = -470.82
    constants[85] = -907.21
    constants[86] = -1758.87
    constants[87] = 1.0e20
    constants[88] = 1.0e20
    constants[89] = 1.0e20
    constants[90] = 1.0e20
    constants[91] = 1.0e20
    constants[92] = 1.0e20
    constants[93] = 1.0e20
    constants[94] = 1.0e20
    constants[95] = 1.0e20
    constants[96] = 1.0e20
    constants[97] = 1.0e20
    constants[98] = 1.0e20
    constants[99] = 1.0e20
    constants[100] = 1.0e20
    constants[101] = 1.0e20
    constants[102] = 1.0e20
    constants[103] = 1.0e20
    constants[104] = 1.0e20
    constants[105] = 1.0e20
    constants[106] = 1.0e20
    constants[107] = 1.0e20
    constants[108] = 1.0e20
    constants[109] = 1.0e20
    constants[110] = 1.0e20
    constants[111] = 1.0e20
    constants[112] = 1.0e20
    constants[113] = 1.0e20
    constants[114] = 1.0e20
    constants[115] = 1.0e20
    constants[116] = 1.0e20
    constants[117] = 1.0e20
    constants[118] = 1.0e20
    constants[119] = 1.0e20
    constants[120] = 1.0e20
    constants[121] = 1.0e20
    constants[122] = 1.0e20
    constants[123] = 1.0e20
    constants[124] = 1.0e20
    constants[125] = 1.0e20
    constants[126] = 1.0e20
    constants[127] = 1.0e20
    constants[128] = 1.0e20
    constants[129] = 1.0e20
    constants[130] = 1.0e20
    constants[131] = 1.0e20
    constants[132] = 1.0e20
    constants[133] = 1.0e20
    constants[134] = 1.0e20
    constants[135] = 1.0e20
    constants[136] = 1.0e20
    constants[137] = 1.0e20
    constants[138] = 1.0e20
    constants[139] = 1.0e20
    constants[140] = 1.0e20
    constants[141] = 1.0e20
    constants[142] = 1.0e20
    constants[143] = 40.2e-6
    constants[144] = 40.0e-6
    constants[145] = 38.3e-6
    constants[146] = 9.9e-6
    constants[147] = 60.7e-6
    constants[148] = 1.0e-32
    constants[149] = 1600.0e-6
    constants[150] = 140.0e-6
    constants[151] = 67.0e-6
    constants[152] = 6000.0e-6
    constants[153] = 1800.0e-6
    constants[154] = 900.0e-6
    constants[155] = 14.0e-6
    constants[156] = 4.0e-6
    constants[157] = 3.33e-6
    constants[158] = 1161.0e-6
    constants[159] = 434.0e-6
    constants[160] = 91.0e-6
    constants[161] = 50.0e-6
    constants[162] = 29.0e-6
    constants[163] = 3.0
    constants[164] = 23.8e-6
    constants[165] = 74.0e-6
    constants[166] = 183.0e-6
    constants[167] = 1.0e-32
    constants[168] = 50.0e-6
    constants[169] = 100.0e-6
    constants[170] = 1.0e3
    constants[171] = 6.010527470838273e-7
    constants[172] = 21.0e-6
    constants[173] = 6.9e-6
    constants[174] = 55.0e-6
    constants[175] = 80.0e-6
    constants[176] = 1.0e-32
    constants[177] = 660.0e-6
    constants[178] = 100.0e-6
    constants[179] = 5.5e-6
    constants[180] = 11.1e-6
    constants[181] = 3000.0e-6
    constants[182] = 20.0e-6
    constants[183] = 20.0e-6
    constants[184] = 16.0e-6
    constants[185] = 2000.0e-6
    constants[186] = 11.1e-6
    constants[187] = 55.0e-6
    constants[188] = 880.0e-6
    constants[189] = 480.0e-6
    constants[190] = 120.0e-6
    constants[191] = 1275.0e-6
    constants[192] = 2.45e-6
    constants[193] = 375.0e-6
    constants[194] = 450.0e-6
    constants[195] = 1.5e-6
    constants[196] = 467.0e-6
    constants[197] = 1200.0e-6
    constants[198] = 44.7e-6
    constants[199] = 197.7e-6
    constants[200] = 330.0e-6
    constants[201] = 80.0e-6
    constants[202] = 400.0e-6
    constants[203] = 40.0e-6
    constants[204] = 3500.0e-6
    constants[205] = 250.0e-6
    constants[206] = 279.0e-6
    constants[207] = 6.128e-6
    constants[208] = 3.18e-6
    constants[209] = 420.0e-6
    constants[210] = 394.4e-6
    constants[211] = 183.2e-6
    constants[212] = 360.0e-6
    constants[213] = 5.5e-6
    constants[214] = 90.55e-6
    constants[215] = 2.58e-6
    constants[216] = 100.0e-6
    constants[217] = 170.0e-6
    constants[218] = 146.6e-6
    constants[219] = 278.0e-6
    constants[220] = 650.0e-6
    constants[221] = 156.5e-6
    constants[222] = 111.0e-6
    constants[223] = 260.0e-6
    constants[224] = 1.0e-32
    constants[225] = 143.6e-6
    constants[226] = 430.0e-6
    constants[227] = 3480.0e-6
    constants[228] = 50.0e-6
    constants[229] = 8900.0e-6
    constants[230] = 16.6e-3
    constants[231] = 8400.0e-6
    constants[232] = 3900.0e-6
    constants[233] = 88.0e-6
    constants[234] = 1.0e-32
    constants[235] = 710.0e-6
    constants[236] = 0.3e-3
    constants[237] = 0.7e-3
    constants[238] = 0.17e-3
    constants[239] = 1.4e-3
    constants[240] = 6.5
    constants[241] = 1.6e-3
    constants[242] = 1.8
    constants[243] = 180.0e-6
    constants[244] = 28.0e-6
    constants[245] = 2.8e-3
    constants[246] = 0.0
    constants[247] = 1.0e-32
    constants[248] = 1.0e-32
    constants[249] = 1.0e-9
    constants[250] = 1.0e-9
    constants[251] = 47.0e-6
    constants[252] = 10.0e-6
    constants[253] = 47.0e-6
    constants[254] = 1.0e-3
    constants[255] = 47.0e-6
    constants[256] = 1.0e-3
    constants[257] = 1.0e-3
    constants[258] = 47.0e-6
    constants[259] = 1.0e-3
    constants[260] = 1.0e7
    constants[261] = 1.0e7
    constants[262] = 0.0
    constants[263] = 0.0
    constants[264] = 0.0
    constants[265] = 1.0
    constants[266] = 1.0
    constants[267] = 1.0
    constants[268] = 1.0
    constants[269] = 0.0
    constants[270] = 0.0
    constants[271] = 1.0e-7
    constants[272] = 0.02
    computed_constants[5] = 1.0*pow(10.0, -6.59)
    computed_constants[6] = 1.0*pow(10.0, -3.82)
    computed_constants[7] = 1.0*pow(10.0, -1.013)
    computed_constants[8] = 1.0*pow(10.0, -6.42)
    computed_constants[9] = 1.0*pow(10.0, -2.79)
    computed_constants[10] = 1.0*pow(10.0, -0.882)
    computed_constants[11] = 1.0*pow(10.0, -6.22)
    computed_constants[12] = 1.0*pow(10.0, -1.86)
    computed_constants[13] = 1.0*pow(10.0, -0.6215)
    computed_constants[20] = 1.0*pow(10.0, -6.71)
    computed_constants[21] = 1.0*pow(10.0, -1.69)
    computed_constants[22] = 1.0*pow(10.0, 0.0074)
    computed_constants[23] = 1.0*pow(10.0, -8.13)
    computed_constants[24] = 1.0*pow(10.0, -0.8629)
    computed_constants[25] = 1.0*pow(10.0, -5.63)
    computed_constants[26] = 1.0*pow(10.0, -3.37)
    computed_constants[27] = 1.0*pow(10.0, -0.339)
    computed_constants[28] = 1.0*pow(10.0, -5.64)
    computed_constants[29] = 1.0*pow(10.0, -2.46)
    computed_constants[30] = 1.0*pow(10.0, -3.96)
    computed_constants[31] = 1.0*pow(10.0, -5.13)
    computed_constants[32] = 1.0*pow(10.0, -1.17)
    computed_constants[33] = 1.0*pow(10.0, -0.3525)
    computed_constants[34] = 1.0*pow(10.0, -4.1)
    computed_constants[35] = 1.0*pow(10.0, -4.75)
    computed_constants[36] = 1.0*pow(10.0, -1.55)
    computed_constants[37] = 1.0*pow(10.0, 0.107)
    computed_constants[38] = 1.0*pow(10.0, -9.82)
    computed_constants[39] = 1.0*pow(10.0, -1.02)
    computed_constants[40] = 1.0*pow(10.0, -5.91)
    computed_constants[41] = 1.0*pow(10.0, -4.06)
    computed_constants[42] = 1.0*pow(10.0, -1.82)
    computed_constants[43] = 1.0*pow(10.0, -3.65)
    computed_constants[44] = 1.0*pow(10.0, -2.32)
    computed_constants[45] = 1.0
    computed_constants[46] = 1.0
    computed_constants[47] = 1.0
    computed_constants[48] = 1.0
    computed_constants[49] = 1.0
    computed_constants[50] = 1.0
    computed_constants[51] = 1.0
    computed_constants[52] = 1.0
    computed_constants[53] = 1.0
    computed_constants[54] = 1.0
    computed_constants[55] = 1.0
    computed_constants[56] = 1.0
    computed_constants[57] = 1.0
    computed_constants[105] = 0.0
    computed_constants[106] = 0.0
    computed_constants[107] = 0.0
    computed_constants[108] = 0.0


def compute_computed_constants(voi, states, rates, constants, computed_constants, algebraic_variables):
    computed_constants[0] = 80.0 if eq_func(constants[0], 1.0) else 800.0 if eq_func(constants[0], 2.0) else 0.807*1.044 if or_func(eq_func(constants[0], 3.0), eq_func(constants[0], 4.0)) else 80.0
    computed_constants[1] = 0.2882 if eq_func(constants[0], 3.0) else 0.056 if eq_func(constants[0], 4.0) else 0.0
    computed_constants[2] = 0.6801 if eq_func(constants[0], 3.0) else 0.894 if eq_func(constants[0], 4.0) else 1.0
    computed_constants[3] = 0.10710811279097 if and_func(eq_func(constants[0], 1.0), eq_func(constants[1], 3.0)) else 0.0
    computed_constants[4] = 8.314*(28.0+273.15)/1.0e3 if eq_func(constants[0], 1.0) else 8.314*(37.0+273.15)/1.0e3
    computed_constants[14] = computed_constants[5]
    computed_constants[15] = computed_constants[6]
    computed_constants[16] = computed_constants[7]
    computed_constants[17] = computed_constants[8]
    computed_constants[18] = computed_constants[9]
    computed_constants[19] = computed_constants[10]
    computed_constants[58] = constants[83]+constants[72]+constants[55]-constants[84]-constants[71]-constants[56]-constants[53]
    computed_constants[59] = 1.0*exp(-computed_constants[58]/computed_constants[4])
    computed_constants[60] = constants[71]+constants[74]-constants[72]-constants[73]-constants[53]
    computed_constants[61] = 1.0*exp(-computed_constants[60]/computed_constants[4])
    computed_constants[62] = constants[75]-constants[74]
    computed_constants[63] = exp(-computed_constants[62]/computed_constants[4])
    computed_constants[64] = constants[76]+constants[55]+constants[83]-constants[75]-constants[56]-constants[53]
    computed_constants[65] = 1.0*exp(-computed_constants[64]/computed_constants[4])
    computed_constants[66] = constants[83]+constants[77]+constants[55]-constants[76]-constants[71]-constants[56]-constants[53]
    computed_constants[67] = 1.0*exp(-computed_constants[66]/computed_constants[4])
    computed_constants[68] = constants[71]+constants[78]+constants[62]-constants[63]-constants[77]-constants[66]
    computed_constants[69] = 1.0*exp(-computed_constants[68]/computed_constants[4])
    computed_constants[70] = constants[57]+constants[79]-constants[78]-constants[58]
    computed_constants[71] = exp(-computed_constants[70]/computed_constants[4])
    computed_constants[72] = constants[80]-constants[79]-constants[53]
    computed_constants[73] = exp(-computed_constants[72]/computed_constants[4])
    computed_constants[74] = constants[73]+constants[55]-constants[56]-constants[80]
    computed_constants[75] = 1.0*exp(-computed_constants[74]/computed_constants[4])
    computed_constants[76] = constants[63]+constants[59]-constants[62]-constants[60]
    computed_constants[77] = exp(-computed_constants[76]/computed_constants[4])
    computed_constants[78] = constants[73]+constants[82]-constants[81]-constants[76]
    computed_constants[79] = exp(-computed_constants[78]/computed_constants[4])
    computed_constants[80] = 1.0*pow(10.0, -constants[240])
    computed_constants[81] = constants[56]+constants[57]-constants[55]-constants[58]
    computed_constants[82] = constants[58]+2.0*constants[64]-constants[57]-2.0*constants[65]
    computed_constants[83] = 2.0*constants[65]+constants[53]-2.0*constants[64]-0.5*constants[54]
    computed_constants[84] = constants[59]+constants[53]-constants[60]-constants[66]
    computed_constants[85] = constants[86]+constants[60]-constants[85]-constants[59]
    computed_constants[86] = 1.0*exp(-computed_constants[85]/computed_constants[4])
    computed_constants[87] = exp(50.78/computed_constants[4])/1.0
    computed_constants[88] = constants[59]+constants[61]-2.0*constants[60]
    computed_constants[89] = exp(-computed_constants[88]/computed_constants[4])
    computed_constants[90] = 0.0 if or_func(eq_func(constants[1], 0.0), or_func(eq_func(constants[0], 3.0), or_func(eq_func(constants[0], 4.0), eq_func(constants[0], 5.0)))) else 1.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 6.0))) else computed_constants[1]/computed_constants[2]
    computed_constants[91] = 0.0 if or_func(eq_func(constants[1], 0.0), eq_func(constants[0], 5.0)) else 1.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 6.0))) else computed_constants[1]/computed_constants[2]
    computed_constants[92] = 0.0 if or_func(eq_func(constants[1], 0.0), eq_func(constants[0], 5.0)) else 1.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 6.0))) else computed_constants[1]/computed_constants[2]
    computed_constants[93] = 0.0 if or_func(eq_func(constants[1], 0.0), eq_func(constants[0], 5.0)) else 1.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 6.0))) else computed_constants[1]/computed_constants[2]
    computed_constants[94] = 0.0 if or_func(eq_func(constants[1], 0.0), eq_func(constants[0], 5.0)) else 1.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 6.0))) else computed_constants[1]/computed_constants[2]
    computed_constants[95] = 0.0 if or_func(eq_func(constants[1], 0.0), eq_func(constants[0], 5.0)) else 1.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 6.0))) else computed_constants[1]/computed_constants[2]
    computed_constants[96] = 0.0 if or_func(eq_func(constants[1], 0.0), eq_func(constants[0], 5.0)) else 1.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 6.0))) else computed_constants[1]/computed_constants[2]
    computed_constants[97] = 1.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), or_func(eq_func(constants[0], 5.0), eq_func(constants[0], 6.0)))) else computed_constants[1]/computed_constants[2]
    computed_constants[98] = 1.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), or_func(eq_func(constants[0], 5.0), eq_func(constants[0], 6.0)))) else computed_constants[1]/computed_constants[2]
    computed_constants[99] = computed_constants[1]/computed_constants[2]
    computed_constants[100] = computed_constants[1]/computed_constants[2]
    computed_constants[101] = computed_constants[1]/computed_constants[2]
    computed_constants[102] = computed_constants[1]/computed_constants[2]
    computed_constants[103] = constants[20]/2.0
    computed_constants[104] = constants[20]-computed_constants[103]


def compute_rates(voi, states, rates, constants, computed_constants, algebraic_variables):
    algebraic_variables[3] = states[5]
    algebraic_variables[67] = 1.0+states[2]/computed_constants[41]+states[1]/computed_constants[42]
    algebraic_variables[70] = 1.0+states[2]/computed_constants[43]+states[1]/computed_constants[44]
    algebraic_variables[2] = states[4]
    algebraic_variables[71] = 1.0+algebraic_variables[3]/computed_constants[43]+algebraic_variables[2]/computed_constants[44]
    algebraic_variables[68] = 1.0+algebraic_variables[3]/computed_constants[41]+algebraic_variables[2]/computed_constants[42]
    algebraic_variables[122] = exp(-constants[2]*states[36]/computed_constants[4])*algebraic_variables[70]*algebraic_variables[68]/(algebraic_variables[71]*algebraic_variables[67])
    algebraic_variables[123] = constants[40]*(algebraic_variables[122]*states[37]*states[30]*states[2]-states[31]*states[33]*algebraic_variables[3])/(algebraic_variables[122]*constants[244]*constants[241]*computed_constants[80]*(2.0*constants[242]+constants[242]*states[37]/constants[244]+states[37]*states[30]*states[2]/(constants[244]*constants[241]*computed_constants[80])+constants[242]*states[31]*algebraic_variables[3]/(constants[245]*computed_constants[80])+states[31]*states[33]*algebraic_variables[3]/(constants[245]*constants[243]*computed_constants[80])+constants[242]*states[31]/constants[245]+constants[242]*states[37]*states[2]/(constants[244]*computed_constants[80])+constants[242]*states[2]/computed_constants[80]+constants[242]*states[33]*algebraic_variables[3]/(constants[243]*computed_constants[80])+constants[242]*algebraic_variables[3]/computed_constants[80]+constants[242]*states[30]*states[2]/(constants[241]*computed_constants[80])))
    algebraic_variables[156] = constants[51]*states[36]*(algebraic_variables[3]*exp(constants[2]*states[36]/computed_constants[4])-states[2])/(exp(constants[2]*states[36]/computed_constants[4])-1.0) if gt_func(fabs(states[36]), constants[250]) else constants[51]*computed_constants[4]*(algebraic_variables[3]-states[2])/constants[2]
    algebraic_variables[0] = 1.0+states[2]/computed_constants[5]+states[1]/computed_constants[6]+states[0]/computed_constants[7]
    algebraic_variables[8] = 1.0+states[2]/computed_constants[8]+states[1]/computed_constants[9]+states[0]/computed_constants[10]
    algebraic_variables[1] = states[3]
    algebraic_variables[9] = 1.0+algebraic_variables[3]/computed_constants[8]+algebraic_variables[2]/computed_constants[9]+algebraic_variables[1]/computed_constants[10]
    algebraic_variables[4] = 1.0+algebraic_variables[3]/computed_constants[5]+algebraic_variables[2]/computed_constants[6]+algebraic_variables[1]/computed_constants[7]
    algebraic_variables[154] = constants[47]*(states[50]/algebraic_variables[9]/(states[50]/algebraic_variables[9]+states[51]/algebraic_variables[4]*exp(constants[12]*constants[2]*states[36]/computed_constants[4]))-states[8]/algebraic_variables[8]/(states[8]/algebraic_variables[8]+states[6]/algebraic_variables[0]*exp(constants[12]*(constants[2]-1.0)*states[36]/computed_constants[4])))*states[50]/algebraic_variables[9]/(states[50]/algebraic_variables[9]+constants[11]) if and_func(gt_func(states[50], constants[249]), gt_func(states[6], constants[249])) else 0.0
    algebraic_variables[25] = 1.0+states[2]/computed_constants[20]+states[1]/computed_constants[21]+states[0]/computed_constants[22]
    algebraic_variables[151] = exp(-(computed_constants[84]-constants[7]*constants[2]*states[36])/computed_constants[4])/1.0
    algebraic_variables[152] = algebraic_variables[151]*pow(algebraic_variables[3], constants[7])/pow(states[2], constants[7]-1.0)*algebraic_variables[0]/(algebraic_variables[8]*algebraic_variables[25])
    algebraic_variables[153] = constants[46]*(algebraic_variables[152]*states[8]*states[13]-states[6])
    algebraic_variables[149] = states[56] if gt_func(states[56], constants[248]) else constants[248]
    algebraic_variables[145] = constants[16]-states[55]
    algebraic_variables[147] = exp(-(computed_constants[83]+4.0*constants[2]*states[36])/computed_constants[4])
    algebraic_variables[148] = algebraic_variables[147]*pow(states[2], 4.0)/(pow(algebraic_variables[3], 2.0)*pow(1.0, 2.0))
    algebraic_variables[150] = constants[45]*algebraic_variables[149]/(algebraic_variables[149]+constants[13])*exp(constants[2]*states[36]/computed_constants[4])*states[55]/constants[16]*(pow(algebraic_variables[148], 1.0/2.0)*states[55]*pow(algebraic_variables[149]/1.0, 1.0/4.0)-algebraic_variables[145])
    algebraic_variables[143] = states[28] if gt_func(states[28], constants[247]) else constants[247]
    algebraic_variables[141] = 1.0*exp(-(computed_constants[82]+2.0*constants[2]*states[36])/computed_constants[4])
    algebraic_variables[142] = algebraic_variables[141]*pow(states[2], 2.0)/pow(states[2], 4.0)
    algebraic_variables[97] = constants[15]-states[28]
    algebraic_variables[144] = algebraic_variables[97] if gt_func(algebraic_variables[97], constants[247]) else constants[247]
    algebraic_variables[146] = constants[42]*(1.0+states[13]/constants[43])/(1.0+states[13]/constants[44])*(sqrt(algebraic_variables[142])*algebraic_variables[145]*sqrt(algebraic_variables[143])-states[55]*sqrt(algebraic_variables[144]))
    algebraic_variables[76] = constants[14]-states[18]
    algebraic_variables[138] = 1.0*exp(-(computed_constants[81]+4.0*constants[2]*states[36])/computed_constants[4])
    algebraic_variables[139] = algebraic_variables[138]*pow(states[2], 5.0)/pow(algebraic_variables[3], 4.0)
    algebraic_variables[140] = constants[41]*(algebraic_variables[139]*states[18]*algebraic_variables[97]-algebraic_variables[76]*states[28])
    rates[36] = (4.0*algebraic_variables[140]+2.0*algebraic_variables[146]+4.0*algebraic_variables[150]-constants[7]*algebraic_variables[153]-algebraic_variables[154]-algebraic_variables[156]+algebraic_variables[123])/constants[21]
    algebraic_variables[17] = algebraic_variables[0]
    algebraic_variables[21] = algebraic_variables[8]
    algebraic_variables[107] = computed_constants[77]*algebraic_variables[21]*algebraic_variables[0]/(algebraic_variables[17]*algebraic_variables[8])
    algebraic_variables[108] = constants[32]*constants[219]*constants[218]/(algebraic_variables[107]*constants[217]*constants[216])
    algebraic_variables[13] = 1.0+states[2]/computed_constants[11]+states[1]/computed_constants[12]+states[0]/computed_constants[13]
    algebraic_variables[16] = states[10]*(1.0+states[2]/computed_constants[11])/algebraic_variables[13]
    algebraic_variables[109] = 1.0+algebraic_variables[16]/constants[220]
    algebraic_variables[110] = constants[32]*algebraic_variables[108]/algebraic_variables[109]*states[11]*states[8]/(algebraic_variables[108]*constants[216]*states[11]+algebraic_variables[108]*constants[222]*states[8]+constants[32]*constants[219]*states[12]/algebraic_variables[107]+constants[32]*constants[223]*states[6]/algebraic_variables[107]+algebraic_variables[108]*states[11]*states[8]+constants[32]*constants[219]*states[11]*states[12]/(algebraic_variables[107]*constants[217])+constants[32]*states[12]*states[6]/algebraic_variables[107]+algebraic_variables[108]*constants[222]*states[8]*states[6]/constants[221]) if and_func(gt_func(states[11], constants[224]), gt_func(states[8], constants[224])) else 0.0
    algebraic_variables[111] = algebraic_variables[110]-constants[32]*algebraic_variables[108]/algebraic_variables[109]*states[12]*states[6]/algebraic_variables[107]/(algebraic_variables[108]*constants[216]*states[11]+algebraic_variables[108]*constants[222]*states[8]+constants[32]*constants[219]*states[12]/algebraic_variables[107]+constants[32]*constants[223]*states[6]/algebraic_variables[107]+algebraic_variables[108]*states[11]*states[8]+constants[32]*constants[219]*states[11]*states[12]/(algebraic_variables[107]*constants[217])+constants[32]*states[12]*states[6]/algebraic_variables[107]+algebraic_variables[108]*constants[222]*states[8]*states[6]/constants[221]) if and_func(gt_func(states[12], constants[224]), gt_func(states[6], constants[224])) else algebraic_variables[110]
    rates[6] = (algebraic_variables[111]+algebraic_variables[153]-algebraic_variables[154])/constants[3]
    rates[8] = (-algebraic_variables[111]-algebraic_variables[153]+algebraic_variables[154])/constants[3]
    rates[10] = 0.0
    algebraic_variables[46] = 1.0+states[2]/computed_constants[30]
    algebraic_variables[49] = 1.0+states[2]/computed_constants[31]+states[1]/computed_constants[32]+states[0]/computed_constants[33]
    algebraic_variables[30] = 1.0+states[2]/computed_constants[23]
    algebraic_variables[91] = computed_constants[69]*algebraic_variables[30]*algebraic_variables[49]*algebraic_variables[17]/(states[2]*algebraic_variables[21]*algebraic_variables[46]*algebraic_variables[25])
    algebraic_variables[92] = constants[28]*constants[182]*constants[181]*constants[180]/(algebraic_variables[91]*constants[179]*constants[178]*constants[177])
    algebraic_variables[93] = constants[28]*algebraic_variables[92]*(states[12]*states[22]*states[13]-states[19]*states[26]*states[11]/algebraic_variables[91])/(algebraic_variables[92]*constants[179]*constants[178]*constants[177]+algebraic_variables[92]*constants[178]*constants[177]*states[12]+algebraic_variables[92]*constants[179]*constants[187]*states[13]+algebraic_variables[92]*constants[177]*states[12]*states[22]+algebraic_variables[92]*constants[187]*states[12]*states[13]+algebraic_variables[92]*constants[184]*states[22]*states[13]+algebraic_variables[92]*states[12]*states[22]*states[13]+constants[28]*constants[180]*constants[188]*states[19]/algebraic_variables[91]+constants[28]*constants[181]*constants[182]*states[11]/algebraic_variables[91]+constants[28]*constants[186]*states[19]*states[26]/algebraic_variables[91]+constants[28]*constants[188]*states[19]*states[11]/algebraic_variables[91]+constants[28]*constants[182]*states[26]*states[11]/algebraic_variables[91]+constants[28]*states[19]*states[26]*states[11]/algebraic_variables[91]+constants[28]*constants[188]*constants[180]*states[12]*states[19]/(constants[179]*algebraic_variables[91])+algebraic_variables[92]*constants[179]*constants[187]*states[13]*states[11]/constants[180]+constants[28]*constants[188]*constants[180]*states[12]*states[22]*states[19]/(constants[179]*constants[178]*algebraic_variables[91])+algebraic_variables[92]*constants[184]*states[22]*states[13]*states[11]/constants[180]+constants[28]*constants[186]*states[12]*states[19]*states[26]/(constants[179]*algebraic_variables[91])+algebraic_variables[92]*constants[179]*constants[187]*states[13]*states[26]*states[11]/(constants[181]*constants[180])+constants[28]*constants[180]*constants[188]*states[12]*states[22]*states[13]*states[19]/(constants[179]*constants[178]*constants[185]*algebraic_variables[91])+constants[28]*constants[183]*constants[186]*states[12]*states[22]*states[13]*states[26]/(constants[179]*constants[178]*constants[185]*algebraic_variables[91])+constants[28]*constants[186]*states[12]*states[22]*states[19]*states[26]/(constants[179]*constants[178]*algebraic_variables[91])+algebraic_variables[92]*constants[184]*states[22]*states[13]*states[26]*states[11]/(constants[181]*constants[180])+algebraic_variables[92]*constants[184]*constants[185]*states[22]*states[19]*states[26]*states[11]/(constants[183]*constants[181]*constants[180])+algebraic_variables[92]*constants[179]*constants[187]*states[13]*states[19]*states[26]*states[11]/(constants[183]*constants[181]*constants[180])+constants[28]*constants[186]*states[12]*states[22]*states[13]*states[19]*states[26]/(constants[179]*constants[178]*constants[185]*algebraic_variables[91])+algebraic_variables[92]*constants[184]*states[22]*states[13]*states[19]*states[26]*states[11]/(constants[183]*constants[181]*constants[180]))
    rates[11] = (algebraic_variables[93]-algebraic_variables[111])/constants[3]
    rates[12] = (-algebraic_variables[93]+algebraic_variables[111])/constants[3]
    algebraic_variables[55] = 1.0+states[2]/computed_constants[35]+states[1]/computed_constants[36]+states[0]/computed_constants[37]
    algebraic_variables[26] = 1.0+algebraic_variables[3]/computed_constants[20]+algebraic_variables[2]/computed_constants[21]+algebraic_variables[1]/computed_constants[22]
    algebraic_variables[56] = 1.0+algebraic_variables[3]/computed_constants[35]+algebraic_variables[2]/computed_constants[36]+algebraic_variables[1]/computed_constants[37]
    algebraic_variables[121] = constants[39]*(states[34]/algebraic_variables[56]*states[13]/algebraic_variables[25]-states[29]/algebraic_variables[55]*states[14]/algebraic_variables[26])
    algebraic_variables[28] = states[13]*states[2]/computed_constants[20]/algebraic_variables[25]
    algebraic_variables[29] = states[14]*algebraic_variables[3]/computed_constants[20]/algebraic_variables[26]
    algebraic_variables[155] = constants[48]*(algebraic_variables[29]*algebraic_variables[3]-algebraic_variables[28]*states[2])/(constants[49]*(1.0+algebraic_variables[29]/constants[49])*(1.0+algebraic_variables[28]/constants[49]))
    rates[13] = (-algebraic_variables[93]-algebraic_variables[153]+algebraic_variables[155]-algebraic_variables[121])/constants[3]
    algebraic_variables[33] = 1.0+states[1]/computed_constants[24]
    algebraic_variables[103] = computed_constants[75]*algebraic_variables[33]*computed_constants[47]/(states[2]*algebraic_variables[55]*computed_constants[46])
    algebraic_variables[104] = constants[31]*constants[208]*constants[207]/(algebraic_variables[103]*constants[206]*constants[205])
    algebraic_variables[11] = states[8]*(1.0+states[2]/computed_constants[8])/algebraic_variables[8]
    algebraic_variables[6] = states[6]*(1.0+states[2]/computed_constants[5])/algebraic_variables[0]
    algebraic_variables[105] = 1.0+algebraic_variables[6]/constants[211]+algebraic_variables[11]/constants[210]+algebraic_variables[16]/constants[209]
    algebraic_variables[106] = constants[31]*algebraic_variables[104]*(algebraic_variables[76]*states[29]-states[23]*states[18]/algebraic_variables[103])/(algebraic_variables[104]*constants[206]*constants[205]*algebraic_variables[105]+algebraic_variables[104]*constants[205]*algebraic_variables[76]+algebraic_variables[104]*constants[214]*algebraic_variables[105]*states[29]+constants[31]*constants[215]*algebraic_variables[105]*states[23]/algebraic_variables[103]+constants[31]*constants[207]*states[18]/algebraic_variables[103]+algebraic_variables[104]*algebraic_variables[76]*states[29]+constants[31]*constants[215]*algebraic_variables[76]*states[23]/(algebraic_variables[103]*constants[206])+constants[31]*states[23]*states[18]/algebraic_variables[103]+algebraic_variables[104]*constants[214]*states[29]*states[18]/constants[208]+algebraic_variables[104]*algebraic_variables[76]*states[29]*states[23]/constants[213]+constants[31]*states[29]*states[23]*states[18]/(constants[212]*algebraic_variables[103]))
    algebraic_variables[89] = 1.0+constants[169]/algebraic_variables[11]*(1.0+algebraic_variables[6]/constants[168])
    algebraic_variables[58] = 1.0+states[2]/computed_constants[38]
    algebraic_variables[88] = computed_constants[67]*algebraic_variables[58]*algebraic_variables[46]*computed_constants[47]/(states[2]*algebraic_variables[30]*computed_constants[51]*computed_constants[46])
    algebraic_variables[90] = constants[26]*(1.0-states[21]*states[22]*states[18]/(algebraic_variables[88]*states[25]*states[19]*algebraic_variables[76]))/(1.0+constants[175]/states[25]*algebraic_variables[89]+constants[174]/states[19]*(1.0+states[22]/constants[173])+constants[172]/algebraic_variables[76]*(1.0+states[18]/constants[171]))/(1.0+states[18]/constants[170]) if and_func(gt_func(states[25], constants[176]), and_func(gt_func(states[19], constants[176]), gt_func(algebraic_variables[76], constants[176]))) else 0.0
    algebraic_variables[86] = 1.0+constants[161]/algebraic_variables[11]*(1.0+algebraic_variables[6]/constants[160])
    algebraic_variables[43] = 1.0+states[2]/computed_constants[28]+states[1]/computed_constants[29]
    algebraic_variables[85] = computed_constants[65]*algebraic_variables[58]*computed_constants[51]*computed_constants[47]/(pow(states[2], 2.0)*computed_constants[46]*algebraic_variables[43])
    algebraic_variables[87] = constants[25]*(1.0-states[21]*states[25]*states[18]/(algebraic_variables[85]*algebraic_variables[76]*states[24]))/(1.0+pow(constants[166]/states[24], constants[163])*algebraic_variables[86]+constants[165]/algebraic_variables[76]*(1.0+pow(constants[164]/states[24], constants[163])*algebraic_variables[86]+states[18]*algebraic_variables[86]/constants[162])) if and_func(gt_func(algebraic_variables[76], constants[167]), gt_func(states[24], constants[167])) else 0.0
    algebraic_variables[74] = 1.0+states[17]/constants[143]
    algebraic_variables[75] = 1.0+states[18]/constants[144]
    algebraic_variables[61] = 1.0+states[1]/computed_constants[39]
    algebraic_variables[73] = computed_constants[59]*algebraic_variables[58]*computed_constants[50]*computed_constants[47]/(states[2]*algebraic_variables[61]*algebraic_variables[30]*computed_constants[46])
    algebraic_variables[77] = constants[22]*(states[20]*states[19]*algebraic_variables[76]-states[21]*states[17]*states[18]/algebraic_variables[73])/(constants[147]*algebraic_variables[75]*states[20]*states[19]+constants[146]*algebraic_variables[74]*states[20]*algebraic_variables[76]+constants[145]*states[19]*algebraic_variables[76]+states[20]*states[19]*algebraic_variables[76]) if and_func(gt_func(states[20], constants[148]), and_func(gt_func(states[19], constants[148]), gt_func(algebraic_variables[76], constants[148]))) else 0.0
    rates[18] = (algebraic_variables[77]+algebraic_variables[87]+algebraic_variables[90]+algebraic_variables[106]-algebraic_variables[140])/constants[3]
    algebraic_variables[52] = 1.0+states[2]/computed_constants[34]
    algebraic_variables[94] = computed_constants[71]*algebraic_variables[52]*computed_constants[48]/(algebraic_variables[49]*computed_constants[49])
    algebraic_variables[95] = constants[29]*constants[192]*constants[191]/(algebraic_variables[94]*constants[190]*constants[189])
    algebraic_variables[96] = (1.0+states[23]/constants[195]+states[26]/constants[194]+states[27]/constants[193])/(1.0+states[26]/constants[194]+states[27]/constants[193])
    algebraic_variables[98] = constants[29]*algebraic_variables[95]*(states[26]*algebraic_variables[97]-states[28]*states[27]/algebraic_variables[94])/(algebraic_variables[95]*constants[190]*constants[189]*algebraic_variables[96]+algebraic_variables[95]*constants[189]*states[26]+algebraic_variables[95]*constants[196]*algebraic_variables[96]*algebraic_variables[97]+constants[29]*constants[197]*algebraic_variables[96]*states[28]/algebraic_variables[94]+constants[29]*constants[192]*states[27]/algebraic_variables[94]+algebraic_variables[95]*states[26]*algebraic_variables[97]+constants[29]*constants[197]*states[26]*states[28]/(algebraic_variables[94]*constants[190])+algebraic_variables[95]*constants[196]*algebraic_variables[97]*states[27]/constants[191]+constants[29]*states[28]*states[27]/algebraic_variables[94])
    rates[28] = (algebraic_variables[98]+algebraic_variables[140]-algebraic_variables[146])/constants[3]
    algebraic_variables[62] = 1.0+algebraic_variables[2]/computed_constants[39]
    algebraic_variables[117] = constants[34]*(states[32]/algebraic_variables[62]*algebraic_variables[3]-states[20]/algebraic_variables[61]*states[2])
    rates[20] = (-algebraic_variables[77]+algebraic_variables[117])/constants[3]
    algebraic_variables[80] = 1.0+algebraic_variables[6]/constants[154]+algebraic_variables[11]/constants[153]+algebraic_variables[16]/constants[152]+states[19]/constants[151]+states[22]/constants[150]
    algebraic_variables[36] = 1.0+states[2]/computed_constants[25]+states[1]/computed_constants[26]+states[0]/computed_constants[27]
    algebraic_variables[39] = states[15]*(1.0+states[2]/computed_constants[25])/algebraic_variables[36]
    algebraic_variables[79] = 1.0+algebraic_variables[39]/constants[149]
    algebraic_variables[78] = computed_constants[61]*algebraic_variables[36]*algebraic_variables[30]/(pow(states[2], 2.0)*computed_constants[50]*algebraic_variables[33])
    algebraic_variables[81] = constants[23]*(states[17]*states[23]-states[19]*states[15]/algebraic_variables[78])/(constants[157]*constants[155]*algebraic_variables[79]+constants[156]*algebraic_variables[79]*states[17]+constants[155]*algebraic_variables[80]*states[23]+states[23]*states[17])
    rates[17] = (algebraic_variables[77]-algebraic_variables[81])/constants[3]
    algebraic_variables[82] = computed_constants[63]*algebraic_variables[43]/algebraic_variables[36]
    algebraic_variables[83] = constants[24]*constants[159]/(constants[158]*algebraic_variables[82])
    algebraic_variables[84] = constants[24]*algebraic_variables[83]*(states[15]-states[24]/algebraic_variables[82])/(constants[158]*algebraic_variables[83]+algebraic_variables[83]*states[15]+constants[24]*states[24]/algebraic_variables[82])
    algebraic_variables[41] = states[15]*states[2]/computed_constants[25]/algebraic_variables[36]
    algebraic_variables[37] = 1.0+algebraic_variables[3]/computed_constants[25]+algebraic_variables[2]/computed_constants[26]+algebraic_variables[1]/computed_constants[27]
    algebraic_variables[42] = states[16]*algebraic_variables[3]/computed_constants[25]/algebraic_variables[37]
    algebraic_variables[119] = constants[36]*(algebraic_variables[42]*states[29]/algebraic_variables[55]-algebraic_variables[41]*states[34]/algebraic_variables[56])
    rates[15] = (-algebraic_variables[84]+algebraic_variables[119]+algebraic_variables[81])/constants[3]
    rates[24] = (algebraic_variables[84]-algebraic_variables[87])/constants[3]
    algebraic_variables[120] = constants[37]*(states[35]*states[29]-states[25]*states[34])/(constants[236]*constants[237]*(2.0+states[34]/constants[239]+states[29]/constants[237]+states[35]/constants[236]+states[25]/constants[238]+states[34]*states[25]/(constants[239]*constants[238])+states[29]*states[35]/(constants[237]*constants[236])))
    algebraic_variables[112] = computed_constants[79]*algebraic_variables[67]*algebraic_variables[33]/(algebraic_variables[70]*computed_constants[51])
    algebraic_variables[113] = constants[33]*constants[229]*constants[228]/(algebraic_variables[112]*constants[227]*constants[226])
    algebraic_variables[114] = 1.0+states[25]/constants[230]
    algebraic_variables[115] = constants[33]*algebraic_variables[113]*states[31]*states[25]/(algebraic_variables[113]*constants[226]*states[31]+algebraic_variables[113]*constants[232]*algebraic_variables[114]*states[25]+constants[33]*constants[229]*algebraic_variables[114]*states[23]/algebraic_variables[112]+constants[33]*constants[233]*states[30]/algebraic_variables[112]+algebraic_variables[113]*states[31]*states[25]+constants[33]*constants[229]*states[31]*states[23]/(algebraic_variables[112]*constants[227])+constants[33]*states[23]*states[30]/algebraic_variables[112]+algebraic_variables[113]*constants[232]*states[25]*states[30]/constants[231]) if and_func(gt_func(states[31], constants[234]), gt_func(states[25], constants[234])) else 0.0
    algebraic_variables[116] = algebraic_variables[115]-constants[33]*algebraic_variables[113]*states[23]*states[30]/algebraic_variables[112]/(algebraic_variables[113]*constants[226]*states[31]+algebraic_variables[113]*constants[232]*algebraic_variables[114]*states[25]+constants[33]*constants[229]*algebraic_variables[114]*states[23]/algebraic_variables[112]+constants[33]*constants[233]*states[30]/algebraic_variables[112]+algebraic_variables[113]*states[31]*states[25]+constants[33]*constants[229]*states[31]*states[23]/(algebraic_variables[112]*constants[227])+constants[33]*states[23]*states[30]/algebraic_variables[112]+algebraic_variables[113]*constants[232]*states[25]*states[30]/constants[231]) if and_func(gt_func(states[23], constants[234]), gt_func(states[30], constants[234])) else algebraic_variables[115]
    rates[25] = (algebraic_variables[87]-algebraic_variables[90]-algebraic_variables[116]+algebraic_variables[120])/constants[3]
    rates[22] = (algebraic_variables[90]-algebraic_variables[93])/constants[3]
    rates[19] = (-algebraic_variables[77]-algebraic_variables[90]+algebraic_variables[93]+algebraic_variables[81])/constants[3]
    algebraic_variables[50] = 1.0+algebraic_variables[3]/computed_constants[31]+algebraic_variables[2]/computed_constants[32]+algebraic_variables[1]/computed_constants[33]
    algebraic_variables[124] = constants[38]*(states[38]/algebraic_variables[50]*states[29]/algebraic_variables[55]-states[26]/algebraic_variables[49]*states[34]/algebraic_variables[56])
    rates[26] = (algebraic_variables[93]-algebraic_variables[98]+algebraic_variables[124])/constants[3]
    algebraic_variables[99] = computed_constants[73]*algebraic_variables[55]/algebraic_variables[52]
    algebraic_variables[100] = constants[30]*constants[199]/(algebraic_variables[99]*constants[198])
    algebraic_variables[24] = states[12]*(1.0+states[2]/computed_constants[17])/algebraic_variables[21]
    algebraic_variables[20] = states[11]*(1.0+states[2]/computed_constants[14])/algebraic_variables[17]
    algebraic_variables[101] = 1.0+states[15]/constants[204]+algebraic_variables[6]/constants[203]+algebraic_variables[11]/constants[202]+algebraic_variables[20]/constants[201]+algebraic_variables[24]/constants[200]
    algebraic_variables[102] = algebraic_variables[100]*constants[30]*(states[27]-states[29]/algebraic_variables[99])/(constants[198]*algebraic_variables[100]*algebraic_variables[101]+algebraic_variables[100]*states[27]+constants[30]*states[29]/algebraic_variables[99])
    rates[27] = (algebraic_variables[98]-algebraic_variables[102])/constants[3]
    rates[29] = (algebraic_variables[102]-algebraic_variables[106]+algebraic_variables[121]-algebraic_variables[120]-algebraic_variables[119]-algebraic_variables[124])/constants[3]
    rates[23] = (-algebraic_variables[81]+algebraic_variables[106]+algebraic_variables[116])/constants[3]
    algebraic_variables[118] = constants[35]*(states[33]/algebraic_variables[68]*algebraic_variables[3]-states[30]/algebraic_variables[67]*states[2])
    rates[30] = (algebraic_variables[116]+algebraic_variables[118]-algebraic_variables[123])/constants[3]
    rates[31] = (-algebraic_variables[116]+algebraic_variables[123])/constants[3]
    rates[56] = 0.0
    rates[21] = 0.0
    rates[55] = (2.0*algebraic_variables[146]-2.0*algebraic_variables[150])/constants[4]
    algebraic_variables[135] = constants[5]*constants[9]*(states[7]-states[51])
    algebraic_variables[14] = 1.0+algebraic_variables[3]/computed_constants[11]+algebraic_variables[2]/computed_constants[12]+algebraic_variables[1]/computed_constants[13]
    algebraic_variables[163] = computed_constants[89]*algebraic_variables[4]*algebraic_variables[14]/(algebraic_variables[9]*algebraic_variables[9])
    algebraic_variables[165] = 0.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 5.0))) else constants[261]*(algebraic_variables[163]*states[50]*states[50]-states[52]*states[51])
    rates[51] = (algebraic_variables[135]+algebraic_variables[154]+algebraic_variables[165])/constants[4]
    algebraic_variables[134] = constants[5]*constants[9]*(states[9]-states[50])
    rates[50] = (algebraic_variables[134]-algebraic_variables[154]-2.0*algebraic_variables[165])/constants[4]
    algebraic_variables[136] = constants[5]*constants[9]*(states[53]-states[52])
    rates[52] = (algebraic_variables[136]+algebraic_variables[165])/constants[4]
    algebraic_variables[137] = constants[5]*constants[8]*(states[54]-states[14])
    rates[14] = (-algebraic_variables[155]+algebraic_variables[137]+algebraic_variables[121])/constants[4]
    algebraic_variables[125] = constants[5]*constants[10]*(states[39]-states[32])
    rates[32] = (-algebraic_variables[117]+algebraic_variables[125])/constants[4]
    algebraic_variables[126] = constants[5]*constants[10]*(states[40]-states[16])
    rates[16] = (-algebraic_variables[119]+algebraic_variables[126])/constants[4]
    algebraic_variables[133] = constants[5]*constants[10]*(states[49]-states[48])
    rates[48] = algebraic_variables[133]/constants[4]
    algebraic_variables[128] = constants[5]*constants[10]*(states[42]-states[35])
    rates[35] = (-algebraic_variables[120]+algebraic_variables[128])/constants[4]
    algebraic_variables[129] = constants[5]*constants[10]*(states[43]-states[38])
    rates[38] = (algebraic_variables[129]-algebraic_variables[124])/constants[4]
    algebraic_variables[132] = constants[5]*constants[246]*(states[47]-states[46])
    rates[46] = algebraic_variables[132]/constants[4]
    algebraic_variables[127] = constants[5]*constants[10]*(states[41]-states[34])
    rates[34] = (-algebraic_variables[121]+algebraic_variables[127]+algebraic_variables[120]+algebraic_variables[119]+algebraic_variables[124])/constants[4]
    algebraic_variables[130] = constants[5]*constants[10]*(states[44]-states[33])
    rates[33] = (-algebraic_variables[118]+algebraic_variables[123]+algebraic_variables[130])/constants[4]
    algebraic_variables[131] = constants[5]*constants[10]*(states[45]-states[37])
    rates[37] = (-algebraic_variables[123]+algebraic_variables[131])/constants[4]
    rates[39] = -computed_constants[90]*algebraic_variables[125]/computed_constants[0]
    rates[40] = -computed_constants[91]*algebraic_variables[126]/computed_constants[0]
    rates[49] = -computed_constants[92]*algebraic_variables[133]/computed_constants[0]
    rates[42] = -computed_constants[93]*algebraic_variables[128]/computed_constants[0]
    rates[43] = -computed_constants[94]*algebraic_variables[129]/computed_constants[0]
    rates[47] = -computed_constants[95]*algebraic_variables[132]/computed_constants[0]
    rates[41] = -computed_constants[96]*algebraic_variables[127]/computed_constants[0]
    rates[44] = -computed_constants[97]*algebraic_variables[130]/computed_constants[0]
    rates[45] = -computed_constants[98]*algebraic_variables[131]/computed_constants[0]
    rates[5] = 0.0
    rates[4] = 0.0
    rates[3] = 0.0
    rates[54] = -algebraic_variables[137]*constants[265]/computed_constants[0] if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), or_func(eq_func(constants[0], 5.0), eq_func(constants[0], 6.0)))) else (computed_constants[99]*algebraic_variables[137]+constants[52])/computed_constants[0]
    algebraic_variables[10] = 1.0+states[5]/computed_constants[8]+states[4]/computed_constants[9]+states[3]/computed_constants[10]
    algebraic_variables[12] = states[9]*states[4]/computed_constants[9]/algebraic_variables[10]
    algebraic_variables[5] = 1.0+states[5]/computed_constants[5]+states[4]/computed_constants[6]+states[3]/computed_constants[7]
    algebraic_variables[7] = states[7]*states[4]/computed_constants[6]/algebraic_variables[5]
    algebraic_variables[66] = 1.0+states[5]/computed_constants[40]
    algebraic_variables[158] = computed_constants[86]*algebraic_variables[66]*algebraic_variables[10]/(states[5]*algebraic_variables[5]*computed_constants[45])
    algebraic_variables[159] = algebraic_variables[158]*computed_constants[6]*algebraic_variables[5]/(computed_constants[9]*algebraic_variables[10])
    algebraic_variables[160] = computed_constants[3]/(constants[251]*constants[256])*(algebraic_variables[7]*states[57]-states[58]*algebraic_variables[12]/algebraic_variables[159])/(1.0+algebraic_variables[7]/constants[257]+states[57]/constants[251]+algebraic_variables[7]*states[57]/(constants[251]*constants[256])+states[58]/constants[255]+algebraic_variables[12]/constants[254]+states[58]*algebraic_variables[12]/(constants[254]*constants[253])+states[58]*states[57]/(constants[252]*constants[251]))
    algebraic_variables[15] = 1.0+states[5]/computed_constants[11]+states[4]/computed_constants[12]+states[3]/computed_constants[13]
    algebraic_variables[164] = computed_constants[89]*algebraic_variables[5]*algebraic_variables[15]/(algebraic_variables[10]*algebraic_variables[10])
    algebraic_variables[166] = 0.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 5.0))) else constants[261]*(algebraic_variables[164]*states[9]*states[9]-states[53]*states[7])
    algebraic_variables[161] = constants[18]-states[59]
    algebraic_variables[162] = 0.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 5.0))) else constants[260]*(computed_constants[87]*states[9]/algebraic_variables[10]*states[59]*states[5]-states[7]/algebraic_variables[5]*algebraic_variables[161])
    rates[7] = (-(1.0+computed_constants[0]/1.0)*algebraic_variables[160]-constants[266]*algebraic_variables[135])/computed_constants[0] if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), or_func(eq_func(constants[0], 5.0), eq_func(constants[0], 6.0)))) else (-computed_constants[100]*algebraic_variables[135]+algebraic_variables[162]+constants[266]*algebraic_variables[166]-constants[52])/computed_constants[0]
    rates[9] = ((1.0+computed_constants[0]/1.0)*algebraic_variables[160]-constants[267]*algebraic_variables[134])/computed_constants[0] if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), or_func(eq_func(constants[0], 5.0), eq_func(constants[0], 6.0)))) else (-computed_constants[101]*algebraic_variables[134]-algebraic_variables[162]-2.0*constants[267]*algebraic_variables[166]+constants[52])/computed_constants[0]
    rates[57] = -(1.0+computed_constants[0]/1.0)*algebraic_variables[160]/computed_constants[0] if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), or_func(eq_func(constants[0], 5.0), eq_func(constants[0], 6.0)))) else 0.0
    rates[58] = (1.0+computed_constants[0]/1.0)*algebraic_variables[160]/computed_constants[0] if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), or_func(eq_func(constants[0], 5.0), eq_func(constants[0], 6.0)))) else 0.0
    rates[59] = 0.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), or_func(eq_func(constants[0], 5.0), eq_func(constants[0], 6.0)))) else -algebraic_variables[162]/computed_constants[0]
    rates[53] = 0.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), or_func(eq_func(constants[0], 5.0), eq_func(constants[0], 6.0)))) else (-computed_constants[102]*algebraic_variables[136]+constants[268]*algebraic_variables[166])/computed_constants[0]
    algebraic_variables[201] = -(states[0]*states[2]/(constants[136]*constants[134]*pow(computed_constants[55], 2.0))+states[0]*states[6]/(computed_constants[7]*computed_constants[5]*pow(algebraic_variables[0], 2.0))+states[0]*states[8]/(computed_constants[10]*computed_constants[8]*pow(algebraic_variables[8], 2.0))+states[0]*states[10]/(computed_constants[13]*computed_constants[11]*pow(algebraic_variables[13], 2.0))+states[0]*states[11]/(computed_constants[7]*computed_constants[5]*pow(algebraic_variables[17], 2.0))+states[0]*states[12]/(computed_constants[10]*computed_constants[8]*pow(algebraic_variables[21], 2.0))+states[0]*states[13]/(computed_constants[22]*computed_constants[20]*pow(algebraic_variables[25], 2.0))+states[0]*states[18]/(constants[112]*constants[110]*pow(computed_constants[47], 2.0))+states[0]*algebraic_variables[76]/(constants[109]*constants[107]*pow(computed_constants[46], 2.0))+states[0]*states[28]/(constants[115]*constants[113]*pow(computed_constants[48], 2.0))+states[0]*algebraic_variables[97]/(constants[118]*constants[116]*pow(computed_constants[49], 2.0))+states[0]*states[20]/(constants[99]*constants[98]*pow(algebraic_variables[61], 2.0))+states[0]*states[23]/(constants[90]*constants[89]*pow(algebraic_variables[33], 2.0))+states[0]*states[17]/(constants[121]*constants[119]*pow(computed_constants[50], 2.0))+states[0]*states[15]/(computed_constants[27]*computed_constants[25]*pow(algebraic_variables[36], 2.0))+states[0]*states[24]/(constants[91]*computed_constants[28]*pow(algebraic_variables[43], 2.0))+states[0]*states[25]/(constants[124]*constants[122]*pow(computed_constants[51], 2.0))+states[0]*states[22]/(constants[93]*computed_constants[30]*pow(algebraic_variables[46], 2.0))+states[0]*states[19]/(constants[88]*computed_constants[23]*pow(algebraic_variables[30], 2.0))+states[0]*states[26]/(computed_constants[33]*computed_constants[31]*pow(algebraic_variables[49], 2.0))+states[0]*states[27]/(constants[95]*computed_constants[34]*pow(algebraic_variables[52], 2.0))+states[0]*states[29]/(computed_constants[37]*computed_constants[35]*pow(algebraic_variables[55], 2.0))+states[0]*states[30]/(constants[102]*computed_constants[41]*pow(algebraic_variables[67], 2.0))+states[0]*states[31]/(constants[103]*computed_constants[43]*pow(algebraic_variables[70], 2.0))+states[0]*states[0]/(constants[142]*constants[140]*pow(computed_constants[57], 2.0))+states[0]*states[1]/(constants[139]*constants[137]*pow(computed_constants[56], 2.0))+states[0]*states[56]/(constants[127]*constants[125]*pow(computed_constants[52], 2.0))+states[0]*computed_constants[103]/(constants[130]*constants[128]*pow(computed_constants[53], 2.0))+states[0]*computed_constants[104]/(constants[133]*constants[131]*pow(computed_constants[54], 2.0))+states[0]*states[21]/(constants[97]*computed_constants[38]*pow(algebraic_variables[58], 2.0)))
    algebraic_variables[191] = -(states[1]*states[2]/(constants[135]*constants[136]*pow(computed_constants[55], 2.0))+states[1]*states[6]/(computed_constants[6]*computed_constants[7]*pow(algebraic_variables[0], 2.0))+states[1]*states[8]/(computed_constants[9]*computed_constants[10]*pow(algebraic_variables[8], 2.0))+states[1]*states[10]/(computed_constants[12]*computed_constants[13]*pow(algebraic_variables[13], 2.0))+states[1]*states[11]/(computed_constants[6]*computed_constants[7]*pow(algebraic_variables[17], 2.0))+states[1]*states[12]/(computed_constants[9]*computed_constants[10]*pow(algebraic_variables[21], 2.0))+states[1]*states[13]/(computed_constants[21]*computed_constants[22]*pow(algebraic_variables[25], 2.0))+states[1]*states[18]/(constants[111]*constants[112]*pow(computed_constants[47], 2.0))+states[1]*algebraic_variables[76]/(constants[108]*constants[109]*pow(computed_constants[46], 2.0))+states[1]*states[28]/(constants[114]*constants[115]*pow(computed_constants[48], 2.0))+states[1]*algebraic_variables[97]/(constants[117]*constants[118]*pow(computed_constants[49], 2.0))+states[1]*states[20]/(computed_constants[39]*constants[99]*pow(algebraic_variables[61], 2.0))+states[1]*states[23]/(computed_constants[24]*constants[90]*pow(algebraic_variables[33], 2.0))+states[1]*states[17]/(constants[120]*constants[121]*pow(computed_constants[50], 2.0))+states[1]*states[15]/(computed_constants[26]*computed_constants[27]*pow(algebraic_variables[36], 2.0))+states[1]*states[24]/(computed_constants[29]*constants[91]*pow(algebraic_variables[43], 2.0))+states[1]*states[25]/(constants[123]*constants[124]*pow(computed_constants[51], 2.0))+states[1]*states[22]/(constants[92]*constants[93]*pow(algebraic_variables[46], 2.0))+states[1]*states[19]/(constants[87]*constants[88]*pow(algebraic_variables[30], 2.0))+states[1]*states[26]/(computed_constants[32]*computed_constants[33]*pow(algebraic_variables[49], 2.0))+states[1]*states[27]/(constants[94]*constants[95]*pow(algebraic_variables[52], 2.0))+states[1]*states[29]/(computed_constants[36]*computed_constants[37]*pow(algebraic_variables[55], 2.0))+states[1]*states[30]/(computed_constants[42]*constants[102]*pow(algebraic_variables[67], 2.0))+states[1]*states[31]/(computed_constants[44]*constants[103]*pow(algebraic_variables[70], 2.0))+states[1]*states[0]/(constants[141]*constants[142]*pow(computed_constants[57], 2.0))+states[1]*states[1]/(constants[138]*constants[139]*pow(computed_constants[56], 2.0))+states[1]*states[56]/(constants[126]*constants[127]*pow(computed_constants[52], 2.0))+states[1]*computed_constants[103]/(constants[129]*constants[130]*pow(computed_constants[53], 2.0))+states[1]*computed_constants[104]/(constants[132]*constants[133]*pow(computed_constants[54], 2.0))+states[1]*states[21]/(constants[96]*constants[97]*pow(algebraic_variables[58], 2.0)))
    algebraic_variables[192] = -(states[2]*states[2]/(constants[134]*constants[135]*pow(computed_constants[55], 2.0))+states[2]*states[6]/(computed_constants[5]*computed_constants[6]*pow(algebraic_variables[0], 2.0))+states[2]*states[8]/(computed_constants[8]*computed_constants[9]*pow(algebraic_variables[8], 2.0))+states[2]*states[10]/(computed_constants[11]*computed_constants[12]*pow(algebraic_variables[13], 2.0))+states[2]*states[11]/(computed_constants[5]*computed_constants[6]*pow(algebraic_variables[17], 2.0))+states[2]*states[12]/(computed_constants[8]*computed_constants[9]*pow(algebraic_variables[21], 2.0))+states[2]*states[13]/(computed_constants[20]*computed_constants[21]*pow(algebraic_variables[25], 2.0))+states[2]*states[18]/(constants[110]*constants[111]*pow(computed_constants[47], 2.0))+states[2]*algebraic_variables[76]/(constants[107]*constants[108]*pow(computed_constants[46], 2.0))+states[2]*states[28]/(constants[113]*constants[114]*pow(computed_constants[48], 2.0))+states[2]*algebraic_variables[97]/(constants[116]*constants[117]*pow(computed_constants[49], 2.0))+states[2]*states[20]/(constants[98]*computed_constants[39]*pow(algebraic_variables[61], 2.0))+states[2]*states[23]/(constants[89]*computed_constants[24]*pow(algebraic_variables[33], 2.0))+states[2]*states[17]/(constants[119]*constants[120]*pow(computed_constants[50], 2.0))+states[2]*states[15]/(computed_constants[25]*computed_constants[26]*pow(algebraic_variables[36], 2.0))+states[2]*states[24]/(computed_constants[28]*computed_constants[29]*pow(algebraic_variables[43], 2.0))+states[2]*states[25]/(constants[122]*constants[123]*pow(computed_constants[51], 2.0))+states[2]*states[22]/(computed_constants[30]*constants[92]*pow(algebraic_variables[46], 2.0))+states[2]*states[19]/(computed_constants[23]*constants[87]*pow(algebraic_variables[30], 2.0))+states[2]*states[26]/(computed_constants[31]*computed_constants[32]*pow(algebraic_variables[49], 2.0))+states[2]*states[27]/(computed_constants[34]*constants[94]*pow(algebraic_variables[52], 2.0))+states[2]*states[29]/(computed_constants[35]*computed_constants[36]*pow(algebraic_variables[55], 2.0))+states[2]*states[30]/(computed_constants[41]*computed_constants[42]*pow(algebraic_variables[67], 2.0))+states[2]*states[31]/(computed_constants[43]*computed_constants[44]*pow(algebraic_variables[70], 2.0))+states[2]*states[0]/(constants[140]*constants[141]*pow(computed_constants[57], 2.0))+states[2]*states[1]/(constants[137]*constants[138]*pow(computed_constants[56], 2.0))+states[2]*states[56]/(constants[125]*constants[126]*pow(computed_constants[52], 2.0))+states[2]*computed_constants[103]/(constants[128]*constants[129]*pow(computed_constants[53], 2.0))+states[2]*computed_constants[104]/(constants[131]*constants[132]*pow(computed_constants[54], 2.0))+states[2]*states[21]/(computed_constants[38]*constants[96]*pow(algebraic_variables[58], 2.0)))
    algebraic_variables[199] = -(states[1]*states[2]/(constants[135]*constants[134]*pow(computed_constants[55], 2.0))+states[1]*states[6]/(computed_constants[6]*computed_constants[5]*pow(algebraic_variables[0], 2.0))+states[1]*states[8]/(computed_constants[9]*computed_constants[8]*pow(algebraic_variables[8], 2.0))+states[1]*states[10]/(computed_constants[12]*computed_constants[11]*pow(algebraic_variables[13], 2.0))+states[1]*states[11]/(computed_constants[6]*computed_constants[5]*pow(algebraic_variables[17], 2.0))+states[1]*states[12]/(computed_constants[9]*computed_constants[8]*pow(algebraic_variables[21], 2.0))+states[1]*states[13]/(computed_constants[21]*computed_constants[20]*pow(algebraic_variables[25], 2.0))+states[1]*states[18]/(constants[111]*constants[110]*pow(computed_constants[47], 2.0))+states[1]*algebraic_variables[76]/(constants[108]*constants[107]*pow(computed_constants[46], 2.0))+states[1]*states[28]/(constants[114]*constants[113]*pow(computed_constants[48], 2.0))+states[1]*algebraic_variables[97]/(constants[117]*constants[116]*pow(computed_constants[49], 2.0))+states[1]*states[20]/(computed_constants[39]*constants[98]*pow(algebraic_variables[61], 2.0))+states[1]*states[23]/(computed_constants[24]*constants[89]*pow(algebraic_variables[33], 2.0))+states[1]*states[17]/(constants[120]*constants[119]*pow(computed_constants[50], 2.0))+states[1]*states[15]/(computed_constants[26]*computed_constants[25]*pow(algebraic_variables[36], 2.0))+states[1]*states[24]/(computed_constants[29]*computed_constants[28]*pow(algebraic_variables[43], 2.0))+states[1]*states[25]/(constants[123]*constants[122]*pow(computed_constants[51], 2.0))+states[1]*states[22]/(constants[92]*computed_constants[30]*pow(algebraic_variables[46], 2.0))+states[1]*states[19]/(constants[87]*computed_constants[23]*pow(algebraic_variables[30], 2.0))+states[1]*states[26]/(computed_constants[32]*computed_constants[31]*pow(algebraic_variables[49], 2.0))+states[1]*states[27]/(constants[94]*computed_constants[34]*pow(algebraic_variables[52], 2.0))+states[1]*states[29]/(computed_constants[36]*computed_constants[35]*pow(algebraic_variables[55], 2.0))+states[1]*states[30]/(computed_constants[42]*computed_constants[41]*pow(algebraic_variables[67], 2.0))+states[1]*states[31]/(computed_constants[44]*computed_constants[43]*pow(algebraic_variables[70], 2.0))+states[1]*states[0]/(constants[141]*constants[140]*pow(computed_constants[57], 2.0))+states[1]*states[1]/(constants[138]*constants[137]*pow(computed_constants[56], 2.0))+states[1]*states[56]/(constants[126]*constants[125]*pow(computed_constants[52], 2.0))+states[1]*computed_constants[103]/(constants[129]*constants[128]*pow(computed_constants[53], 2.0))+states[1]*computed_constants[104]/(constants[132]*constants[131]*pow(computed_constants[54], 2.0))+states[1]*states[21]/(constants[96]*computed_constants[38]*pow(algebraic_variables[58], 2.0)))
    algebraic_variables[196] = -(states[0]*states[2]/(constants[136]*constants[135]*pow(computed_constants[55], 2.0))+states[0]*states[6]/(computed_constants[7]*computed_constants[6]*pow(algebraic_variables[0], 2.0))+states[0]*states[8]/(computed_constants[10]*computed_constants[9]*pow(algebraic_variables[8], 2.0))+states[0]*states[10]/(computed_constants[13]*computed_constants[12]*pow(algebraic_variables[13], 2.0))+states[0]*states[11]/(computed_constants[7]*computed_constants[6]*pow(algebraic_variables[17], 2.0))+states[0]*states[12]/(computed_constants[10]*computed_constants[9]*pow(algebraic_variables[21], 2.0))+states[0]*states[13]/(computed_constants[22]*computed_constants[21]*pow(algebraic_variables[25], 2.0))+states[0]*states[18]/(constants[112]*constants[111]*pow(computed_constants[47], 2.0))+states[0]*algebraic_variables[76]/(constants[109]*constants[108]*pow(computed_constants[46], 2.0))+states[0]*states[28]/(constants[115]*constants[114]*pow(computed_constants[48], 2.0))+states[0]*algebraic_variables[97]/(constants[118]*constants[117]*pow(computed_constants[49], 2.0))+states[0]*states[20]/(constants[99]*computed_constants[39]*pow(algebraic_variables[61], 2.0))+states[0]*states[23]/(constants[90]*computed_constants[24]*pow(algebraic_variables[33], 2.0))+states[0]*states[17]/(constants[121]*constants[120]*pow(computed_constants[50], 2.0))+states[0]*states[15]/(computed_constants[27]*computed_constants[26]*pow(algebraic_variables[36], 2.0))+states[0]*states[24]/(constants[91]*computed_constants[29]*pow(algebraic_variables[43], 2.0))+states[0]*states[25]/(constants[124]*constants[123]*pow(computed_constants[51], 2.0))+states[0]*states[22]/(constants[93]*constants[92]*pow(algebraic_variables[46], 2.0))+states[0]*states[19]/(constants[88]*constants[87]*pow(algebraic_variables[30], 2.0))+states[0]*states[26]/(computed_constants[33]*computed_constants[32]*pow(algebraic_variables[49], 2.0))+states[0]*states[27]/(constants[95]*constants[94]*pow(algebraic_variables[52], 2.0))+states[0]*states[29]/(computed_constants[37]*computed_constants[36]*pow(algebraic_variables[55], 2.0))+states[0]*states[30]/(constants[102]*computed_constants[42]*pow(algebraic_variables[67], 2.0))+states[0]*states[31]/(constants[103]*computed_constants[44]*pow(algebraic_variables[70], 2.0))+states[0]*states[0]/(constants[142]*constants[141]*pow(computed_constants[57], 2.0))+states[0]*states[1]/(constants[139]*constants[138]*pow(computed_constants[56], 2.0))+states[0]*states[56]/(constants[127]*constants[126]*pow(computed_constants[52], 2.0))+states[0]*computed_constants[103]/(constants[130]*constants[129]*pow(computed_constants[53], 2.0))+states[0]*computed_constants[104]/(constants[133]*constants[132]*pow(computed_constants[54], 2.0))+states[0]*states[21]/(constants[97]*constants[96]*pow(algebraic_variables[58], 2.0)))
    algebraic_variables[193] = -(states[2]*states[2]/(constants[134]*constants[136]*pow(computed_constants[55], 2.0))+states[2]*states[6]/(computed_constants[5]*computed_constants[7]*pow(algebraic_variables[0], 2.0))+states[2]*states[8]/(computed_constants[8]*computed_constants[10]*pow(algebraic_variables[8], 2.0))+states[2]*states[10]/(computed_constants[11]*computed_constants[13]*pow(algebraic_variables[13], 2.0))+states[2]*states[11]/(computed_constants[5]*computed_constants[7]*pow(algebraic_variables[17], 2.0))+states[2]*states[12]/(computed_constants[8]*computed_constants[10]*pow(algebraic_variables[21], 2.0))+states[2]*states[13]/(computed_constants[20]*computed_constants[22]*pow(algebraic_variables[25], 2.0))+states[2]*states[18]/(constants[110]*constants[112]*pow(computed_constants[47], 2.0))+states[2]*algebraic_variables[76]/(constants[107]*constants[109]*pow(computed_constants[46], 2.0))+states[2]*states[28]/(constants[113]*constants[115]*pow(computed_constants[48], 2.0))+states[2]*algebraic_variables[97]/(constants[116]*constants[118]*pow(computed_constants[49], 2.0))+states[2]*states[20]/(constants[98]*constants[99]*pow(algebraic_variables[61], 2.0))+states[2]*states[23]/(constants[89]*constants[90]*pow(algebraic_variables[33], 2.0))+states[2]*states[17]/(constants[119]*constants[121]*pow(computed_constants[50], 2.0))+states[2]*states[15]/(computed_constants[25]*computed_constants[27]*pow(algebraic_variables[36], 2.0))+states[2]*states[24]/(computed_constants[28]*constants[91]*pow(algebraic_variables[43], 2.0))+states[2]*states[25]/(constants[122]*constants[124]*pow(computed_constants[51], 2.0))+states[2]*states[22]/(computed_constants[30]*constants[93]*pow(algebraic_variables[46], 2.0))+states[2]*states[19]/(computed_constants[23]*constants[88]*pow(algebraic_variables[30], 2.0))+states[2]*states[26]/(computed_constants[31]*computed_constants[33]*pow(algebraic_variables[49], 2.0))+states[2]*states[27]/(computed_constants[34]*constants[95]*pow(algebraic_variables[52], 2.0))+states[2]*states[29]/(computed_constants[35]*computed_constants[37]*pow(algebraic_variables[55], 2.0))+states[2]*states[30]/(computed_constants[41]*constants[102]*pow(algebraic_variables[67], 2.0))+states[2]*states[31]/(computed_constants[43]*constants[103]*pow(algebraic_variables[70], 2.0))+states[2]*states[0]/(constants[140]*constants[142]*pow(computed_constants[57], 2.0))+states[2]*states[1]/(constants[137]*constants[139]*pow(computed_constants[56], 2.0))+states[2]*states[56]/(constants[125]*constants[127]*pow(computed_constants[52], 2.0))+states[2]*computed_constants[103]/(constants[128]*constants[130]*pow(computed_constants[53], 2.0))+states[2]*computed_constants[104]/(constants[131]*constants[133]*pow(computed_constants[54], 2.0))+states[2]*states[21]/(computed_constants[38]*constants[97]*pow(algebraic_variables[58], 2.0)))
    algebraic_variables[202] = (1.0+states[1]/constants[135]+states[0]/constants[136])*states[2]/(constants[134]*pow(computed_constants[55], 2.0))+(1.0+states[1]/computed_constants[6]+states[0]/computed_constants[7])*states[6]/(computed_constants[5]*pow(algebraic_variables[0], 2.0))+(1.0+states[1]/computed_constants[9]+states[0]/computed_constants[10])*states[8]/(computed_constants[8]*pow(algebraic_variables[8], 2.0))+(1.0+states[1]/computed_constants[12]+states[0]/computed_constants[13])*states[10]/(computed_constants[11]*pow(algebraic_variables[13], 2.0))+(1.0+states[1]/computed_constants[6]+states[0]/computed_constants[7])*states[11]/(computed_constants[5]*pow(algebraic_variables[17], 2.0))+(1.0+states[1]/computed_constants[9]+states[0]/computed_constants[10])*states[12]/(computed_constants[8]*pow(algebraic_variables[21], 2.0))+(1.0+states[1]/computed_constants[21]+states[0]/computed_constants[22])*states[13]/(computed_constants[20]*pow(algebraic_variables[25], 2.0))+(1.0+states[1]/constants[111]+states[0]/constants[112])*states[18]/(constants[110]*pow(computed_constants[47], 2.0))+(1.0+states[1]/constants[108]+states[0]/constants[109])*algebraic_variables[76]/(constants[107]*pow(computed_constants[46], 2.0))+(1.0+states[1]/constants[114]+states[0]/constants[115])*states[28]/(constants[113]*pow(computed_constants[48], 2.0))+(1.0+states[1]/constants[117]+states[0]/constants[118])*algebraic_variables[97]/(constants[116]*pow(computed_constants[49], 2.0))+(1.0+states[1]/computed_constants[39]+states[0]/constants[99])*states[20]/(constants[98]*pow(algebraic_variables[61], 2.0))+(1.0+states[1]/computed_constants[24]+states[0]/constants[90])*states[23]/(constants[89]*pow(algebraic_variables[33], 2.0))+(1.0+states[1]/constants[120]+states[0]/constants[121])*states[17]/(constants[119]*pow(computed_constants[50], 2.0))+(1.0+states[1]/computed_constants[26]+states[0]/computed_constants[27])*states[15]/(computed_constants[25]*pow(algebraic_variables[36], 2.0))+(1.0+states[1]/computed_constants[29]+states[0]/constants[91])*states[24]/(computed_constants[28]*pow(algebraic_variables[43], 2.0))+(1.0+states[1]/constants[123]+states[0]/constants[124])*states[25]/(constants[122]*pow(computed_constants[51], 2.0))+(1.0+states[1]/constants[92]+states[0]/constants[93])*states[22]/(computed_constants[30]*pow(algebraic_variables[46], 2.0))+(1.0+states[1]/constants[87]+states[0]/constants[88])*states[19]/(computed_constants[23]*pow(algebraic_variables[30], 2.0))+(1.0+states[1]/computed_constants[32]+states[0]/computed_constants[33])*states[26]/(computed_constants[31]*pow(algebraic_variables[49], 2.0))+(1.0+states[1]/constants[94]+states[0]/constants[95])*states[27]/(computed_constants[34]*pow(algebraic_variables[52], 2.0))+(1.0+states[1]/computed_constants[36]+states[0]/computed_constants[37])*states[29]/(computed_constants[35]*pow(algebraic_variables[55], 2.0))+(1.0+states[1]/computed_constants[42]+states[0]/constants[102])*states[30]/(computed_constants[41]*pow(algebraic_variables[67], 2.0))+(1.0+states[1]/computed_constants[44]+states[0]/constants[103])*states[31]/(computed_constants[43]*pow(algebraic_variables[70], 2.0))+(1.0+states[1]/constants[141]+states[0]/constants[142])*states[0]/(constants[140]*pow(computed_constants[57], 2.0))+(1.0+states[1]/constants[138]+states[0]/constants[139])*states[1]/(constants[137]*pow(computed_constants[56], 2.0))+(1.0+states[1]/constants[126]+states[0]/constants[127])*states[56]/(constants[125]*pow(computed_constants[52], 2.0))+(1.0+states[1]/constants[129]+states[0]/constants[130])*computed_constants[103]/(constants[128]*pow(computed_constants[53], 2.0))+(1.0+states[1]/constants[132]+states[0]/constants[133])*computed_constants[104]/(constants[131]*pow(computed_constants[54], 2.0))+(1.0+states[1]/constants[96]+states[0]/constants[97])*states[21]/(computed_constants[38]*pow(algebraic_variables[58], 2.0))
    algebraic_variables[200] = 1.0+algebraic_variables[202]+constants[272]/(constants[271]*pow(1.0+states[2]/constants[271], 2.0))
    algebraic_variables[204] = (1.0+states[2]/constants[134]+states[1]/constants[135])*states[2]/(constants[136]*pow(computed_constants[55], 2.0))+(1.0+states[2]/computed_constants[5]+states[1]/computed_constants[6])*states[6]/(computed_constants[7]*pow(algebraic_variables[0], 2.0))+(1.0+states[2]/computed_constants[8]+states[1]/computed_constants[9])*states[8]/(computed_constants[10]*pow(algebraic_variables[8], 2.0))+(1.0+states[2]/computed_constants[11]+states[1]/computed_constants[12])*states[10]/(computed_constants[13]*pow(algebraic_variables[13], 2.0))+(1.0+states[2]/computed_constants[5]+states[1]/computed_constants[6])*states[11]/(computed_constants[7]*pow(algebraic_variables[17], 2.0))+(1.0+states[2]/computed_constants[8]+states[1]/computed_constants[9])*states[12]/(computed_constants[10]*pow(algebraic_variables[21], 2.0))+(1.0+states[2]/computed_constants[20]+states[1]/computed_constants[21])*states[13]/(computed_constants[22]*pow(algebraic_variables[25], 2.0))+(1.0+states[2]/constants[110]+states[1]/constants[111])*states[18]/(constants[112]*pow(computed_constants[47], 2.0))+(1.0+states[2]/constants[107]+states[1]/constants[108])*algebraic_variables[76]/(constants[109]*pow(computed_constants[46], 2.0))+(1.0+states[2]/constants[113]+states[1]/constants[114])*states[28]/(constants[115]*pow(computed_constants[48], 2.0))+(1.0+states[2]/constants[116]+states[1]/constants[117])*algebraic_variables[97]/(constants[118]*pow(computed_constants[49], 2.0))+(1.0+states[2]/constants[98]+states[1]/computed_constants[39])*states[20]/(constants[99]*pow(algebraic_variables[61], 2.0))+(1.0+states[2]/constants[89]+states[1]/computed_constants[24])*states[23]/(constants[90]*pow(algebraic_variables[33], 2.0))+(1.0+states[2]/constants[119]+states[1]/constants[120])*states[17]/(constants[121]*pow(computed_constants[50], 2.0))+(1.0+states[2]/computed_constants[25]+states[1]/computed_constants[26])*states[15]/(computed_constants[27]*pow(algebraic_variables[36], 2.0))+(1.0+states[2]/computed_constants[28]+states[1]/computed_constants[29])*states[24]/(constants[91]*pow(algebraic_variables[43], 2.0))+(1.0+states[2]/constants[122]+states[1]/constants[123])*states[25]/(constants[124]*pow(computed_constants[51], 2.0))+(1.0+states[2]/computed_constants[30]+states[1]/constants[92])*states[22]/(constants[93]*pow(algebraic_variables[46], 2.0))+(1.0+states[2]/computed_constants[23]+states[1]/constants[87])*states[19]/(constants[88]*pow(algebraic_variables[30], 2.0))+(1.0+states[2]/computed_constants[31]+states[1]/computed_constants[32])*states[26]/(computed_constants[33]*pow(algebraic_variables[49], 2.0))+(1.0+states[2]/computed_constants[34]+states[1]/constants[94])*states[27]/(constants[95]*pow(algebraic_variables[52], 2.0))+(1.0+states[2]/computed_constants[35]+states[1]/computed_constants[36])*states[29]/(computed_constants[37]*pow(algebraic_variables[55], 2.0))+(1.0+states[2]/computed_constants[41]+states[1]/computed_constants[42])*states[30]/(constants[102]*pow(algebraic_variables[67], 2.0))+(1.0+states[2]/computed_constants[43]+states[1]/computed_constants[44])*states[31]/(constants[103]*pow(algebraic_variables[70], 2.0))+(1.0+states[2]/constants[140]+states[1]/constants[141])*states[0]/(constants[142]*pow(computed_constants[57], 2.0))+(1.0+states[2]/constants[137]+states[1]/constants[138])*states[1]/(constants[139]*pow(computed_constants[56], 2.0))+(1.0+states[2]/constants[125]+states[1]/constants[126])*states[56]/(constants[127]*pow(computed_constants[52], 2.0))+(1.0+states[2]/constants[128]+states[1]/constants[129])*computed_constants[103]/(constants[130]*pow(computed_constants[53], 2.0))+(1.0+states[2]/constants[131]+states[1]/constants[132])*computed_constants[104]/(constants[133]*pow(computed_constants[54], 2.0))+(1.0+states[2]/computed_constants[38]+states[1]/constants[96])*states[21]/(constants[97]*pow(algebraic_variables[58], 2.0))
    algebraic_variables[197] = 1.0+algebraic_variables[204]
    algebraic_variables[203] = (1.0+states[2]/constants[134]+states[0]/constants[136])*states[2]/(constants[135]*pow(computed_constants[55], 2.0))+(1.0+states[2]/computed_constants[5]+states[0]/computed_constants[7])*states[6]/(computed_constants[6]*pow(algebraic_variables[0], 2.0))+(1.0+states[2]/computed_constants[8]+states[0]/computed_constants[10])*states[8]/(computed_constants[9]*pow(algebraic_variables[8], 2.0))+(1.0+states[2]/computed_constants[11]+states[0]/computed_constants[13])*states[10]/(computed_constants[12]*pow(algebraic_variables[13], 2.0))+(1.0+states[2]/computed_constants[5]+states[0]/computed_constants[7])*states[11]/(computed_constants[6]*pow(algebraic_variables[17], 2.0))+(1.0+states[2]/computed_constants[8]+states[0]/computed_constants[10])*states[12]/(computed_constants[9]*pow(algebraic_variables[21], 2.0))+(1.0+states[2]/computed_constants[20]+states[0]/computed_constants[22])*states[13]/(computed_constants[21]*pow(algebraic_variables[25], 2.0))+(1.0+states[2]/constants[110]+states[0]/constants[112])*states[18]/(constants[111]*pow(computed_constants[47], 2.0))+(1.0+states[2]/constants[107]+states[0]/constants[109])*algebraic_variables[76]/(constants[108]*pow(computed_constants[46], 2.0))+(1.0+states[2]/constants[113]+states[0]/constants[115])*states[28]/(constants[114]*pow(computed_constants[48], 2.0))+(1.0+states[2]/constants[116]+states[0]/constants[118])*algebraic_variables[97]/(constants[117]*pow(computed_constants[49], 2.0))+(1.0+states[2]/constants[98]+states[0]/constants[99])*states[20]/(computed_constants[39]*pow(algebraic_variables[61], 2.0))+(1.0+states[2]/constants[89]+states[0]/constants[90])*states[23]/(computed_constants[24]*pow(algebraic_variables[33], 2.0))+(1.0+states[2]/constants[119]+states[0]/constants[121])*states[17]/(constants[120]*pow(computed_constants[50], 2.0))+(1.0+states[2]/computed_constants[25]+states[0]/computed_constants[27])*states[15]/(computed_constants[26]*pow(algebraic_variables[36], 2.0))+(1.0+states[2]/computed_constants[28]+states[0]/constants[91])*states[24]/(computed_constants[29]*pow(algebraic_variables[43], 2.0))+(1.0+states[2]/constants[122]+states[0]/constants[124])*states[25]/(constants[123]*pow(computed_constants[51], 2.0))+(1.0+states[2]/computed_constants[30]+states[0]/constants[93])*states[22]/(constants[92]*pow(algebraic_variables[46], 2.0))+(1.0+states[2]/computed_constants[23]+states[0]/constants[88])*states[19]/(constants[87]*pow(algebraic_variables[30], 2.0))+(1.0+states[2]/computed_constants[31]+states[0]/computed_constants[33])*states[26]/(computed_constants[32]*pow(algebraic_variables[49], 2.0))+(1.0+states[2]/computed_constants[34]+states[0]/constants[95])*states[27]/(constants[94]*pow(algebraic_variables[52], 2.0))+(1.0+states[2]/computed_constants[35]+states[0]/computed_constants[37])*states[29]/(computed_constants[36]*pow(algebraic_variables[55], 2.0))+(1.0+states[2]/computed_constants[41]+states[0]/constants[102])*states[30]/(computed_constants[42]*pow(algebraic_variables[67], 2.0))+(1.0+states[2]/computed_constants[43]+states[0]/constants[103])*states[31]/(computed_constants[44]*pow(algebraic_variables[70], 2.0))+(1.0+states[2]/constants[140]+states[0]/constants[142])*states[0]/(constants[141]*pow(computed_constants[57], 2.0))+(1.0+states[2]/constants[137]+states[0]/constants[139])*states[1]/(constants[138]*pow(computed_constants[56], 2.0))+(1.0+states[2]/constants[125]+states[0]/constants[127])*states[56]/(constants[126]*pow(computed_constants[52], 2.0))+(1.0+states[2]/constants[128]+states[0]/constants[130])*computed_constants[103]/(constants[129]*pow(computed_constants[53], 2.0))+(1.0+states[2]/constants[131]+states[0]/constants[133])*computed_constants[104]/(constants[132]*pow(computed_constants[54], 2.0))+(1.0+states[2]/computed_constants[38]+states[0]/constants[97])*states[21]/(constants[96]*pow(algebraic_variables[58], 2.0))
    algebraic_variables[194] = 1.0+algebraic_variables[203]
    algebraic_variables[189] = algebraic_variables[200]*algebraic_variables[196]*algebraic_variables[191]+algebraic_variables[197]*algebraic_variables[192]*algebraic_variables[199]+algebraic_variables[194]*algebraic_variables[193]*algebraic_variables[201]-algebraic_variables[194]*algebraic_variables[197]*algebraic_variables[200]-algebraic_variables[193]*algebraic_variables[196]*algebraic_variables[199]-algebraic_variables[192]*algebraic_variables[191]*algebraic_variables[201]
    algebraic_variables[174] = (-algebraic_variables[93]+algebraic_variables[111])/constants[3]
    algebraic_variables[173] = (algebraic_variables[93]-algebraic_variables[111])/constants[3]
    algebraic_variables[157] = constants[50]*(algebraic_variables[1]*states[2]-states[0]*algebraic_variables[3])
    algebraic_variables[206] = algebraic_variables[157]/constants[3]
    algebraic_variables[188] = (-algebraic_variables[116]+algebraic_variables[123])/constants[3]
    algebraic_variables[187] = (algebraic_variables[116]+algebraic_variables[118]-algebraic_variables[123])/constants[3]
    algebraic_variables[185] = (algebraic_variables[102]-algebraic_variables[106]+algebraic_variables[121]-algebraic_variables[120]-algebraic_variables[119]-algebraic_variables[124])/constants[3]
    algebraic_variables[184] = (algebraic_variables[98]-algebraic_variables[102])/constants[3]
    algebraic_variables[183] = (algebraic_variables[93]-algebraic_variables[98]+algebraic_variables[124])/constants[3]
    algebraic_variables[182] = (-algebraic_variables[77]-algebraic_variables[90]+algebraic_variables[93]+algebraic_variables[81])/constants[3]
    algebraic_variables[181] = (algebraic_variables[90]-algebraic_variables[93])/constants[3]
    algebraic_variables[180] = (algebraic_variables[87]-algebraic_variables[90]-algebraic_variables[116]+algebraic_variables[120])/constants[3]
    algebraic_variables[179] = (algebraic_variables[84]-algebraic_variables[87])/constants[3]
    algebraic_variables[178] = (-algebraic_variables[84]+algebraic_variables[119]+algebraic_variables[81])/constants[3]
    algebraic_variables[177] = (algebraic_variables[77]-algebraic_variables[81])/constants[3]
    algebraic_variables[186] = (-algebraic_variables[81]+algebraic_variables[106]+algebraic_variables[116])/constants[3]
    algebraic_variables[176] = (-algebraic_variables[77]+algebraic_variables[117])/constants[3]
    algebraic_variables[169] = (algebraic_variables[98]+algebraic_variables[140]-algebraic_variables[146])/constants[3]
    algebraic_variables[167] = (algebraic_variables[77]+algebraic_variables[87]+algebraic_variables[90]+algebraic_variables[106]-algebraic_variables[140])/constants[3]
    algebraic_variables[175] = (-algebraic_variables[93]-algebraic_variables[153]+algebraic_variables[155]-algebraic_variables[121])/constants[3]
    algebraic_variables[172] = (-algebraic_variables[111]-algebraic_variables[153]+algebraic_variables[154])/constants[3]
    algebraic_variables[171] = (algebraic_variables[111]+algebraic_variables[153]-algebraic_variables[154])/constants[3]
    algebraic_variables[170] = -algebraic_variables[169]
    algebraic_variables[168] = -algebraic_variables[167]
    algebraic_variables[190] = -(states[0]*computed_constants[105]/(constants[136]*computed_constants[55])+states[0]*algebraic_variables[171]/(computed_constants[7]*algebraic_variables[0])+states[0]*algebraic_variables[172]/(computed_constants[10]*algebraic_variables[8])+states[0]*constants[262]/(computed_constants[13]*algebraic_variables[13])+states[0]*algebraic_variables[173]/(computed_constants[7]*algebraic_variables[17])+states[0]*algebraic_variables[174]/(computed_constants[10]*algebraic_variables[21])+states[0]*algebraic_variables[175]/(computed_constants[22]*algebraic_variables[25])+states[0]*algebraic_variables[167]/(constants[112]*computed_constants[47])+states[0]*algebraic_variables[168]/(constants[109]*computed_constants[46])+states[0]*algebraic_variables[169]/(constants[115]*computed_constants[48])+states[0]*algebraic_variables[170]/(constants[118]*computed_constants[49])+states[0]*algebraic_variables[176]/(constants[99]*algebraic_variables[61])+states[0]*algebraic_variables[186]/(constants[90]*algebraic_variables[33])+states[0]*algebraic_variables[177]/(constants[121]*computed_constants[50])+states[0]*algebraic_variables[178]/(computed_constants[27]*algebraic_variables[36])+states[0]*algebraic_variables[179]/(constants[91]*algebraic_variables[43])+states[0]*algebraic_variables[180]/(constants[124]*computed_constants[51])+states[0]*algebraic_variables[181]/(constants[93]*algebraic_variables[46])+states[0]*algebraic_variables[182]/(constants[88]*algebraic_variables[30])+states[0]*algebraic_variables[183]/(computed_constants[33]*algebraic_variables[49])+states[0]*algebraic_variables[184]/(constants[95]*algebraic_variables[52])+states[0]*algebraic_variables[185]/(computed_constants[37]*algebraic_variables[55])+states[0]*algebraic_variables[187]/(constants[102]*algebraic_variables[67])+states[0]*algebraic_variables[188]/(constants[103]*algebraic_variables[70])+states[0]*computed_constants[107]/(constants[142]*computed_constants[57])+states[0]*computed_constants[106]/(constants[139]*computed_constants[56])+states[0]*constants[263]/(constants[127]*computed_constants[52])+states[0]*constants[270]/(constants[130]*computed_constants[53])+states[0]*constants[269]/(constants[133]*computed_constants[54])+states[0]*constants[264]/(constants[97]*algebraic_variables[58]))+algebraic_variables[206]
    algebraic_variables[195] = -(states[1]*computed_constants[105]/(constants[135]*computed_constants[55])+states[1]*algebraic_variables[171]/(computed_constants[6]*algebraic_variables[0])+states[1]*algebraic_variables[172]/(computed_constants[9]*algebraic_variables[8])+states[1]*constants[262]/(computed_constants[12]*algebraic_variables[13])+states[1]*algebraic_variables[173]/(computed_constants[6]*algebraic_variables[17])+states[1]*algebraic_variables[174]/(computed_constants[9]*algebraic_variables[21])+states[1]*algebraic_variables[175]/(computed_constants[21]*algebraic_variables[25])+states[1]*algebraic_variables[167]/(constants[111]*computed_constants[47])+states[1]*algebraic_variables[168]/(constants[108]*computed_constants[46])+states[1]*algebraic_variables[169]/(constants[114]*computed_constants[48])+states[1]*algebraic_variables[170]/(constants[117]*computed_constants[49])+states[1]*algebraic_variables[176]/(computed_constants[39]*algebraic_variables[61])+states[1]*algebraic_variables[186]/(computed_constants[24]*algebraic_variables[33])+states[1]*algebraic_variables[177]/(constants[120]*computed_constants[50])+states[1]*algebraic_variables[178]/(computed_constants[26]*algebraic_variables[36])+states[1]*algebraic_variables[179]/(computed_constants[29]*algebraic_variables[43])+states[1]*algebraic_variables[180]/(constants[123]*computed_constants[51])+states[1]*algebraic_variables[181]/(constants[92]*algebraic_variables[46])+states[1]*algebraic_variables[182]/(constants[87]*algebraic_variables[30])+states[1]*algebraic_variables[183]/(computed_constants[32]*algebraic_variables[49])+states[1]*algebraic_variables[184]/(constants[94]*algebraic_variables[52])+states[1]*algebraic_variables[185]/(computed_constants[36]*algebraic_variables[55])+states[1]*algebraic_variables[187]/(computed_constants[42]*algebraic_variables[67])+states[1]*algebraic_variables[188]/(computed_constants[44]*algebraic_variables[70])+states[1]*computed_constants[107]/(constants[141]*computed_constants[57])+states[1]*computed_constants[106]/(constants[138]*computed_constants[56])+states[1]*constants[263]/(constants[126]*computed_constants[52])+states[1]*constants[270]/(constants[129]*computed_constants[53])+states[1]*constants[269]/(constants[132]*computed_constants[54])+states[1]*constants[264]/(constants[96]*algebraic_variables[58]))+computed_constants[108]
    algebraic_variables[205] = (-algebraic_variables[77]+2.0*algebraic_variables[81]-algebraic_variables[90]+algebraic_variables[93]+algebraic_variables[106]+algebraic_variables[117]+algebraic_variables[118]+algebraic_variables[119]-algebraic_variables[123]-5.0*algebraic_variables[140]-2.0*algebraic_variables[146]-4.0*algebraic_variables[150]+(constants[7]-1.0)*algebraic_variables[153]+2.0*algebraic_variables[155]+algebraic_variables[156]-algebraic_variables[157])/constants[3]
    algebraic_variables[198] = -(states[2]*computed_constants[105]/(constants[134]*computed_constants[55])+states[2]*algebraic_variables[171]/(computed_constants[5]*algebraic_variables[0])+states[2]*algebraic_variables[172]/(computed_constants[8]*algebraic_variables[8])+states[2]*constants[262]/(computed_constants[11]*algebraic_variables[13])+states[2]*algebraic_variables[173]/(computed_constants[5]*algebraic_variables[17])+states[2]*algebraic_variables[174]/(computed_constants[8]*algebraic_variables[21])+states[2]*algebraic_variables[175]/(computed_constants[20]*algebraic_variables[25])+states[2]*algebraic_variables[167]/(constants[110]*computed_constants[47])+states[2]*algebraic_variables[168]/(constants[107]*computed_constants[46])+states[2]*algebraic_variables[169]/(constants[113]*computed_constants[48])+states[2]*algebraic_variables[170]/(constants[116]*computed_constants[49])+states[2]*algebraic_variables[176]/(constants[98]*algebraic_variables[61])+states[2]*algebraic_variables[186]/(constants[89]*algebraic_variables[33])+states[2]*algebraic_variables[177]/(constants[119]*computed_constants[50])+states[2]*algebraic_variables[178]/(computed_constants[25]*algebraic_variables[36])+states[2]*algebraic_variables[179]/(computed_constants[28]*algebraic_variables[43])+states[2]*algebraic_variables[180]/(constants[122]*computed_constants[51])+states[2]*algebraic_variables[181]/(computed_constants[30]*algebraic_variables[46])+states[2]*algebraic_variables[182]/(computed_constants[23]*algebraic_variables[30])+states[2]*algebraic_variables[183]/(computed_constants[31]*algebraic_variables[49])+states[2]*algebraic_variables[184]/(computed_constants[34]*algebraic_variables[52])+states[2]*algebraic_variables[185]/(computed_constants[35]*algebraic_variables[55])+states[2]*algebraic_variables[187]/(computed_constants[41]*algebraic_variables[67])+states[2]*algebraic_variables[188]/(computed_constants[43]*algebraic_variables[70])+states[2]*computed_constants[107]/(constants[140]*computed_constants[57])+states[2]*computed_constants[106]/(constants[137]*computed_constants[56])+states[2]*constants[263]/(constants[125]*computed_constants[52])+states[2]*constants[270]/(constants[128]*computed_constants[53])+states[2]*constants[269]/(constants[131]*computed_constants[54])+states[2]*constants[264]/(computed_constants[38]*algebraic_variables[58]))+algebraic_variables[205]
    rates[2] = ((algebraic_variables[196]*algebraic_variables[191]-algebraic_variables[194]*algebraic_variables[197])*algebraic_variables[198]+(algebraic_variables[197]*algebraic_variables[192]-algebraic_variables[193]*algebraic_variables[196])*algebraic_variables[195]+(algebraic_variables[194]*algebraic_variables[193]-algebraic_variables[192]*algebraic_variables[191])*algebraic_variables[190])/algebraic_variables[189]
    rates[1] = ((algebraic_variables[197]*algebraic_variables[199]-algebraic_variables[201]*algebraic_variables[191])*algebraic_variables[198]+(algebraic_variables[201]*algebraic_variables[193]-algebraic_variables[200]*algebraic_variables[197])*algebraic_variables[195]+(algebraic_variables[200]*algebraic_variables[191]-algebraic_variables[193]*algebraic_variables[199])*algebraic_variables[190])/algebraic_variables[189]
    rates[0] = ((algebraic_variables[194]*algebraic_variables[201]-algebraic_variables[196]*algebraic_variables[199])*algebraic_variables[198]+(algebraic_variables[200]*algebraic_variables[196]-algebraic_variables[201]*algebraic_variables[192])*algebraic_variables[195]+(algebraic_variables[199]*algebraic_variables[192]-algebraic_variables[200]*algebraic_variables[194])*algebraic_variables[190])/algebraic_variables[189]


def compute_variables(voi, states, rates, constants, computed_constants, algebraic_variables):
    algebraic_variables[0] = 1.0+states[2]/computed_constants[5]+states[1]/computed_constants[6]+states[0]/computed_constants[7]
    algebraic_variables[1] = states[3]
    algebraic_variables[2] = states[4]
    algebraic_variables[3] = states[5]
    algebraic_variables[4] = 1.0+algebraic_variables[3]/computed_constants[5]+algebraic_variables[2]/computed_constants[6]+algebraic_variables[1]/computed_constants[7]
    algebraic_variables[5] = 1.0+states[5]/computed_constants[5]+states[4]/computed_constants[6]+states[3]/computed_constants[7]
    algebraic_variables[6] = states[6]*(1.0+states[2]/computed_constants[5])/algebraic_variables[0]
    algebraic_variables[7] = states[7]*states[4]/computed_constants[6]/algebraic_variables[5]
    algebraic_variables[8] = 1.0+states[2]/computed_constants[8]+states[1]/computed_constants[9]+states[0]/computed_constants[10]
    algebraic_variables[9] = 1.0+algebraic_variables[3]/computed_constants[8]+algebraic_variables[2]/computed_constants[9]+algebraic_variables[1]/computed_constants[10]
    algebraic_variables[10] = 1.0+states[5]/computed_constants[8]+states[4]/computed_constants[9]+states[3]/computed_constants[10]
    algebraic_variables[11] = states[8]*(1.0+states[2]/computed_constants[8])/algebraic_variables[8]
    algebraic_variables[12] = states[9]*states[4]/computed_constants[9]/algebraic_variables[10]
    algebraic_variables[13] = 1.0+states[2]/computed_constants[11]+states[1]/computed_constants[12]+states[0]/computed_constants[13]
    algebraic_variables[14] = 1.0+algebraic_variables[3]/computed_constants[11]+algebraic_variables[2]/computed_constants[12]+algebraic_variables[1]/computed_constants[13]
    algebraic_variables[15] = 1.0+states[5]/computed_constants[11]+states[4]/computed_constants[12]+states[3]/computed_constants[13]
    algebraic_variables[16] = states[10]*(1.0+states[2]/computed_constants[11])/algebraic_variables[13]
    algebraic_variables[17] = algebraic_variables[0]
    algebraic_variables[18] = algebraic_variables[4]
    algebraic_variables[19] = algebraic_variables[5]
    algebraic_variables[20] = states[11]*(1.0+states[2]/computed_constants[14])/algebraic_variables[17]
    algebraic_variables[21] = algebraic_variables[8]
    algebraic_variables[22] = algebraic_variables[9]
    algebraic_variables[23] = algebraic_variables[10]
    algebraic_variables[24] = states[12]*(1.0+states[2]/computed_constants[17])/algebraic_variables[21]
    algebraic_variables[25] = 1.0+states[2]/computed_constants[20]+states[1]/computed_constants[21]+states[0]/computed_constants[22]
    algebraic_variables[26] = 1.0+algebraic_variables[3]/computed_constants[20]+algebraic_variables[2]/computed_constants[21]+algebraic_variables[1]/computed_constants[22]
    algebraic_variables[27] = 1.0+states[5]/computed_constants[20]+states[4]/computed_constants[21]+states[3]/computed_constants[22]
    algebraic_variables[28] = states[13]*states[2]/computed_constants[20]/algebraic_variables[25]
    algebraic_variables[29] = states[14]*algebraic_variables[3]/computed_constants[20]/algebraic_variables[26]
    algebraic_variables[30] = 1.0+states[2]/computed_constants[23]
    algebraic_variables[31] = 1.0+algebraic_variables[3]/computed_constants[23]
    algebraic_variables[32] = 1.0+states[5]/computed_constants[23]
    algebraic_variables[33] = 1.0+states[1]/computed_constants[24]
    algebraic_variables[34] = 1.0+algebraic_variables[2]/computed_constants[24]
    algebraic_variables[35] = 1.0+states[4]/computed_constants[24]
    algebraic_variables[36] = 1.0+states[2]/computed_constants[25]+states[1]/computed_constants[26]+states[0]/computed_constants[27]
    algebraic_variables[37] = 1.0+algebraic_variables[3]/computed_constants[25]+algebraic_variables[2]/computed_constants[26]+algebraic_variables[1]/computed_constants[27]
    algebraic_variables[38] = 1.0+states[5]/computed_constants[25]+states[4]/computed_constants[26]+states[3]/computed_constants[27]
    algebraic_variables[39] = states[15]*(1.0+states[2]/computed_constants[25])/algebraic_variables[36]
    algebraic_variables[40] = states[16]*(1.0+algebraic_variables[3]/computed_constants[25])/algebraic_variables[37]
    algebraic_variables[41] = states[15]*states[2]/computed_constants[25]/algebraic_variables[36]
    algebraic_variables[42] = states[16]*algebraic_variables[3]/computed_constants[25]/algebraic_variables[37]
    algebraic_variables[43] = 1.0+states[2]/computed_constants[28]+states[1]/computed_constants[29]
    algebraic_variables[44] = 1.0+algebraic_variables[3]/computed_constants[28]+algebraic_variables[2]/computed_constants[29]
    algebraic_variables[45] = 1.0+states[5]/computed_constants[28]+states[4]/computed_constants[29]
    algebraic_variables[46] = 1.0+states[2]/computed_constants[30]
    algebraic_variables[47] = 1.0+algebraic_variables[3]/computed_constants[30]
    algebraic_variables[48] = 1.0+states[5]/computed_constants[30]
    algebraic_variables[49] = 1.0+states[2]/computed_constants[31]+states[1]/computed_constants[32]+states[0]/computed_constants[33]
    algebraic_variables[50] = 1.0+algebraic_variables[3]/computed_constants[31]+algebraic_variables[2]/computed_constants[32]+algebraic_variables[1]/computed_constants[33]
    algebraic_variables[51] = 1.0+states[5]/computed_constants[31]+states[4]/computed_constants[32]+states[3]/computed_constants[33]
    algebraic_variables[52] = 1.0+states[2]/computed_constants[34]
    algebraic_variables[53] = 1.0+algebraic_variables[3]/computed_constants[34]
    algebraic_variables[54] = 1.0+states[5]/computed_constants[34]
    algebraic_variables[55] = 1.0+states[2]/computed_constants[35]+states[1]/computed_constants[36]+states[0]/computed_constants[37]
    algebraic_variables[56] = 1.0+algebraic_variables[3]/computed_constants[35]+algebraic_variables[2]/computed_constants[36]+algebraic_variables[1]/computed_constants[37]
    algebraic_variables[57] = 1.0+states[5]/computed_constants[35]+states[4]/computed_constants[36]+states[3]/computed_constants[37]
    algebraic_variables[58] = 1.0+states[2]/computed_constants[38]
    algebraic_variables[59] = 1.0+algebraic_variables[3]/computed_constants[38]
    algebraic_variables[60] = 1.0+states[5]/computed_constants[38]
    algebraic_variables[61] = 1.0+states[1]/computed_constants[39]
    algebraic_variables[62] = 1.0+algebraic_variables[2]/computed_constants[39]
    algebraic_variables[63] = 1.0+states[4]/computed_constants[39]
    algebraic_variables[64] = 1.0+states[2]/computed_constants[40]
    algebraic_variables[65] = 1.0+algebraic_variables[3]/computed_constants[40]
    algebraic_variables[66] = 1.0+states[5]/computed_constants[40]
    algebraic_variables[67] = 1.0+states[2]/computed_constants[41]+states[1]/computed_constants[42]
    algebraic_variables[68] = 1.0+algebraic_variables[3]/computed_constants[41]+algebraic_variables[2]/computed_constants[42]
    algebraic_variables[69] = 1.0+states[5]/computed_constants[41]+states[4]/computed_constants[42]
    algebraic_variables[70] = 1.0+states[2]/computed_constants[43]+states[1]/computed_constants[44]
    algebraic_variables[71] = 1.0+algebraic_variables[3]/computed_constants[43]+algebraic_variables[2]/computed_constants[44]
    algebraic_variables[72] = 1.0+states[5]/computed_constants[43]+states[4]/computed_constants[44]
    algebraic_variables[73] = computed_constants[59]*algebraic_variables[58]*computed_constants[50]*computed_constants[47]/(states[2]*algebraic_variables[61]*algebraic_variables[30]*computed_constants[46])
    algebraic_variables[74] = 1.0+states[17]/constants[143]
    algebraic_variables[75] = 1.0+states[18]/constants[144]
    algebraic_variables[76] = constants[14]-states[18]
    algebraic_variables[77] = constants[22]*(states[20]*states[19]*algebraic_variables[76]-states[21]*states[17]*states[18]/algebraic_variables[73])/(constants[147]*algebraic_variables[75]*states[20]*states[19]+constants[146]*algebraic_variables[74]*states[20]*algebraic_variables[76]+constants[145]*states[19]*algebraic_variables[76]+states[20]*states[19]*algebraic_variables[76]) if and_func(gt_func(states[20], constants[148]), and_func(gt_func(states[19], constants[148]), gt_func(algebraic_variables[76], constants[148]))) else 0.0
    algebraic_variables[78] = computed_constants[61]*algebraic_variables[36]*algebraic_variables[30]/(pow(states[2], 2.0)*computed_constants[50]*algebraic_variables[33])
    algebraic_variables[79] = 1.0+algebraic_variables[39]/constants[149]
    algebraic_variables[80] = 1.0+algebraic_variables[6]/constants[154]+algebraic_variables[11]/constants[153]+algebraic_variables[16]/constants[152]+states[19]/constants[151]+states[22]/constants[150]
    algebraic_variables[81] = constants[23]*(states[17]*states[23]-states[19]*states[15]/algebraic_variables[78])/(constants[157]*constants[155]*algebraic_variables[79]+constants[156]*algebraic_variables[79]*states[17]+constants[155]*algebraic_variables[80]*states[23]+states[23]*states[17])
    algebraic_variables[82] = computed_constants[63]*algebraic_variables[43]/algebraic_variables[36]
    algebraic_variables[83] = constants[24]*constants[159]/(constants[158]*algebraic_variables[82])
    algebraic_variables[84] = constants[24]*algebraic_variables[83]*(states[15]-states[24]/algebraic_variables[82])/(constants[158]*algebraic_variables[83]+algebraic_variables[83]*states[15]+constants[24]*states[24]/algebraic_variables[82])
    algebraic_variables[85] = computed_constants[65]*algebraic_variables[58]*computed_constants[51]*computed_constants[47]/(pow(states[2], 2.0)*computed_constants[46]*algebraic_variables[43])
    algebraic_variables[86] = 1.0+constants[161]/algebraic_variables[11]*(1.0+algebraic_variables[6]/constants[160])
    algebraic_variables[87] = constants[25]*(1.0-states[21]*states[25]*states[18]/(algebraic_variables[85]*algebraic_variables[76]*states[24]))/(1.0+pow(constants[166]/states[24], constants[163])*algebraic_variables[86]+constants[165]/algebraic_variables[76]*(1.0+pow(constants[164]/states[24], constants[163])*algebraic_variables[86]+states[18]*algebraic_variables[86]/constants[162])) if and_func(gt_func(algebraic_variables[76], constants[167]), gt_func(states[24], constants[167])) else 0.0
    algebraic_variables[88] = computed_constants[67]*algebraic_variables[58]*algebraic_variables[46]*computed_constants[47]/(states[2]*algebraic_variables[30]*computed_constants[51]*computed_constants[46])
    algebraic_variables[89] = 1.0+constants[169]/algebraic_variables[11]*(1.0+algebraic_variables[6]/constants[168])
    algebraic_variables[90] = constants[26]*(1.0-states[21]*states[22]*states[18]/(algebraic_variables[88]*states[25]*states[19]*algebraic_variables[76]))/(1.0+constants[175]/states[25]*algebraic_variables[89]+constants[174]/states[19]*(1.0+states[22]/constants[173])+constants[172]/algebraic_variables[76]*(1.0+states[18]/constants[171]))/(1.0+states[18]/constants[170]) if and_func(gt_func(states[25], constants[176]), and_func(gt_func(states[19], constants[176]), gt_func(algebraic_variables[76], constants[176]))) else 0.0
    algebraic_variables[91] = computed_constants[69]*algebraic_variables[30]*algebraic_variables[49]*algebraic_variables[17]/(states[2]*algebraic_variables[21]*algebraic_variables[46]*algebraic_variables[25])
    algebraic_variables[92] = constants[28]*constants[182]*constants[181]*constants[180]/(algebraic_variables[91]*constants[179]*constants[178]*constants[177])
    algebraic_variables[93] = constants[28]*algebraic_variables[92]*(states[12]*states[22]*states[13]-states[19]*states[26]*states[11]/algebraic_variables[91])/(algebraic_variables[92]*constants[179]*constants[178]*constants[177]+algebraic_variables[92]*constants[178]*constants[177]*states[12]+algebraic_variables[92]*constants[179]*constants[187]*states[13]+algebraic_variables[92]*constants[177]*states[12]*states[22]+algebraic_variables[92]*constants[187]*states[12]*states[13]+algebraic_variables[92]*constants[184]*states[22]*states[13]+algebraic_variables[92]*states[12]*states[22]*states[13]+constants[28]*constants[180]*constants[188]*states[19]/algebraic_variables[91]+constants[28]*constants[181]*constants[182]*states[11]/algebraic_variables[91]+constants[28]*constants[186]*states[19]*states[26]/algebraic_variables[91]+constants[28]*constants[188]*states[19]*states[11]/algebraic_variables[91]+constants[28]*constants[182]*states[26]*states[11]/algebraic_variables[91]+constants[28]*states[19]*states[26]*states[11]/algebraic_variables[91]+constants[28]*constants[188]*constants[180]*states[12]*states[19]/(constants[179]*algebraic_variables[91])+algebraic_variables[92]*constants[179]*constants[187]*states[13]*states[11]/constants[180]+constants[28]*constants[188]*constants[180]*states[12]*states[22]*states[19]/(constants[179]*constants[178]*algebraic_variables[91])+algebraic_variables[92]*constants[184]*states[22]*states[13]*states[11]/constants[180]+constants[28]*constants[186]*states[12]*states[19]*states[26]/(constants[179]*algebraic_variables[91])+algebraic_variables[92]*constants[179]*constants[187]*states[13]*states[26]*states[11]/(constants[181]*constants[180])+constants[28]*constants[180]*constants[188]*states[12]*states[22]*states[13]*states[19]/(constants[179]*constants[178]*constants[185]*algebraic_variables[91])+constants[28]*constants[183]*constants[186]*states[12]*states[22]*states[13]*states[26]/(constants[179]*constants[178]*constants[185]*algebraic_variables[91])+constants[28]*constants[186]*states[12]*states[22]*states[19]*states[26]/(constants[179]*constants[178]*algebraic_variables[91])+algebraic_variables[92]*constants[184]*states[22]*states[13]*states[26]*states[11]/(constants[181]*constants[180])+algebraic_variables[92]*constants[184]*constants[185]*states[22]*states[19]*states[26]*states[11]/(constants[183]*constants[181]*constants[180])+algebraic_variables[92]*constants[179]*constants[187]*states[13]*states[19]*states[26]*states[11]/(constants[183]*constants[181]*constants[180])+constants[28]*constants[186]*states[12]*states[22]*states[13]*states[19]*states[26]/(constants[179]*constants[178]*constants[185]*algebraic_variables[91])+algebraic_variables[92]*constants[184]*states[22]*states[13]*states[19]*states[26]*states[11]/(constants[183]*constants[181]*constants[180]))
    algebraic_variables[94] = computed_constants[71]*algebraic_variables[52]*computed_constants[48]/(algebraic_variables[49]*computed_constants[49])
    algebraic_variables[95] = constants[29]*constants[192]*constants[191]/(algebraic_variables[94]*constants[190]*constants[189])
    algebraic_variables[96] = (1.0+states[23]/constants[195]+states[26]/constants[194]+states[27]/constants[193])/(1.0+states[26]/constants[194]+states[27]/constants[193])
    algebraic_variables[97] = constants[15]-states[28]
    algebraic_variables[98] = constants[29]*algebraic_variables[95]*(states[26]*algebraic_variables[97]-states[28]*states[27]/algebraic_variables[94])/(algebraic_variables[95]*constants[190]*constants[189]*algebraic_variables[96]+algebraic_variables[95]*constants[189]*states[26]+algebraic_variables[95]*constants[196]*algebraic_variables[96]*algebraic_variables[97]+constants[29]*constants[197]*algebraic_variables[96]*states[28]/algebraic_variables[94]+constants[29]*constants[192]*states[27]/algebraic_variables[94]+algebraic_variables[95]*states[26]*algebraic_variables[97]+constants[29]*constants[197]*states[26]*states[28]/(algebraic_variables[94]*constants[190])+algebraic_variables[95]*constants[196]*algebraic_variables[97]*states[27]/constants[191]+constants[29]*states[28]*states[27]/algebraic_variables[94])
    algebraic_variables[99] = computed_constants[73]*algebraic_variables[55]/algebraic_variables[52]
    algebraic_variables[100] = constants[30]*constants[199]/(algebraic_variables[99]*constants[198])
    algebraic_variables[101] = 1.0+states[15]/constants[204]+algebraic_variables[6]/constants[203]+algebraic_variables[11]/constants[202]+algebraic_variables[20]/constants[201]+algebraic_variables[24]/constants[200]
    algebraic_variables[102] = algebraic_variables[100]*constants[30]*(states[27]-states[29]/algebraic_variables[99])/(constants[198]*algebraic_variables[100]*algebraic_variables[101]+algebraic_variables[100]*states[27]+constants[30]*states[29]/algebraic_variables[99])
    algebraic_variables[103] = computed_constants[75]*algebraic_variables[33]*computed_constants[47]/(states[2]*algebraic_variables[55]*computed_constants[46])
    algebraic_variables[104] = constants[31]*constants[208]*constants[207]/(algebraic_variables[103]*constants[206]*constants[205])
    algebraic_variables[105] = 1.0+algebraic_variables[6]/constants[211]+algebraic_variables[11]/constants[210]+algebraic_variables[16]/constants[209]
    algebraic_variables[106] = constants[31]*algebraic_variables[104]*(algebraic_variables[76]*states[29]-states[23]*states[18]/algebraic_variables[103])/(algebraic_variables[104]*constants[206]*constants[205]*algebraic_variables[105]+algebraic_variables[104]*constants[205]*algebraic_variables[76]+algebraic_variables[104]*constants[214]*algebraic_variables[105]*states[29]+constants[31]*constants[215]*algebraic_variables[105]*states[23]/algebraic_variables[103]+constants[31]*constants[207]*states[18]/algebraic_variables[103]+algebraic_variables[104]*algebraic_variables[76]*states[29]+constants[31]*constants[215]*algebraic_variables[76]*states[23]/(algebraic_variables[103]*constants[206])+constants[31]*states[23]*states[18]/algebraic_variables[103]+algebraic_variables[104]*constants[214]*states[29]*states[18]/constants[208]+algebraic_variables[104]*algebraic_variables[76]*states[29]*states[23]/constants[213]+constants[31]*states[29]*states[23]*states[18]/(constants[212]*algebraic_variables[103]))
    algebraic_variables[107] = computed_constants[77]*algebraic_variables[21]*algebraic_variables[0]/(algebraic_variables[17]*algebraic_variables[8])
    algebraic_variables[108] = constants[32]*constants[219]*constants[218]/(algebraic_variables[107]*constants[217]*constants[216])
    algebraic_variables[109] = 1.0+algebraic_variables[16]/constants[220]
    algebraic_variables[110] = constants[32]*algebraic_variables[108]/algebraic_variables[109]*states[11]*states[8]/(algebraic_variables[108]*constants[216]*states[11]+algebraic_variables[108]*constants[222]*states[8]+constants[32]*constants[219]*states[12]/algebraic_variables[107]+constants[32]*constants[223]*states[6]/algebraic_variables[107]+algebraic_variables[108]*states[11]*states[8]+constants[32]*constants[219]*states[11]*states[12]/(algebraic_variables[107]*constants[217])+constants[32]*states[12]*states[6]/algebraic_variables[107]+algebraic_variables[108]*constants[222]*states[8]*states[6]/constants[221]) if and_func(gt_func(states[11], constants[224]), gt_func(states[8], constants[224])) else 0.0
    algebraic_variables[111] = algebraic_variables[110]-constants[32]*algebraic_variables[108]/algebraic_variables[109]*states[12]*states[6]/algebraic_variables[107]/(algebraic_variables[108]*constants[216]*states[11]+algebraic_variables[108]*constants[222]*states[8]+constants[32]*constants[219]*states[12]/algebraic_variables[107]+constants[32]*constants[223]*states[6]/algebraic_variables[107]+algebraic_variables[108]*states[11]*states[8]+constants[32]*constants[219]*states[11]*states[12]/(algebraic_variables[107]*constants[217])+constants[32]*states[12]*states[6]/algebraic_variables[107]+algebraic_variables[108]*constants[222]*states[8]*states[6]/constants[221]) if and_func(gt_func(states[12], constants[224]), gt_func(states[6], constants[224])) else algebraic_variables[110]
    algebraic_variables[112] = computed_constants[79]*algebraic_variables[67]*algebraic_variables[33]/(algebraic_variables[70]*computed_constants[51])
    algebraic_variables[113] = constants[33]*constants[229]*constants[228]/(algebraic_variables[112]*constants[227]*constants[226])
    algebraic_variables[114] = 1.0+states[25]/constants[230]
    algebraic_variables[115] = constants[33]*algebraic_variables[113]*states[31]*states[25]/(algebraic_variables[113]*constants[226]*states[31]+algebraic_variables[113]*constants[232]*algebraic_variables[114]*states[25]+constants[33]*constants[229]*algebraic_variables[114]*states[23]/algebraic_variables[112]+constants[33]*constants[233]*states[30]/algebraic_variables[112]+algebraic_variables[113]*states[31]*states[25]+constants[33]*constants[229]*states[31]*states[23]/(algebraic_variables[112]*constants[227])+constants[33]*states[23]*states[30]/algebraic_variables[112]+algebraic_variables[113]*constants[232]*states[25]*states[30]/constants[231]) if and_func(gt_func(states[31], constants[234]), gt_func(states[25], constants[234])) else 0.0
    algebraic_variables[116] = algebraic_variables[115]-constants[33]*algebraic_variables[113]*states[23]*states[30]/algebraic_variables[112]/(algebraic_variables[113]*constants[226]*states[31]+algebraic_variables[113]*constants[232]*algebraic_variables[114]*states[25]+constants[33]*constants[229]*algebraic_variables[114]*states[23]/algebraic_variables[112]+constants[33]*constants[233]*states[30]/algebraic_variables[112]+algebraic_variables[113]*states[31]*states[25]+constants[33]*constants[229]*states[31]*states[23]/(algebraic_variables[112]*constants[227])+constants[33]*states[23]*states[30]/algebraic_variables[112]+algebraic_variables[113]*constants[232]*states[25]*states[30]/constants[231]) if and_func(gt_func(states[23], constants[234]), gt_func(states[30], constants[234])) else algebraic_variables[115]
    algebraic_variables[117] = constants[34]*(states[32]/algebraic_variables[62]*algebraic_variables[3]-states[20]/algebraic_variables[61]*states[2])
    algebraic_variables[118] = constants[35]*(states[33]/algebraic_variables[68]*algebraic_variables[3]-states[30]/algebraic_variables[67]*states[2])
    algebraic_variables[119] = constants[36]*(algebraic_variables[42]*states[29]/algebraic_variables[55]-algebraic_variables[41]*states[34]/algebraic_variables[56])
    algebraic_variables[120] = constants[37]*(states[35]*states[29]-states[25]*states[34])/(constants[236]*constants[237]*(2.0+states[34]/constants[239]+states[29]/constants[237]+states[35]/constants[236]+states[25]/constants[238]+states[34]*states[25]/(constants[239]*constants[238])+states[29]*states[35]/(constants[237]*constants[236])))
    algebraic_variables[121] = constants[39]*(states[34]/algebraic_variables[56]*states[13]/algebraic_variables[25]-states[29]/algebraic_variables[55]*states[14]/algebraic_variables[26])
    algebraic_variables[122] = exp(-constants[2]*states[36]/computed_constants[4])*algebraic_variables[70]*algebraic_variables[68]/(algebraic_variables[71]*algebraic_variables[67])
    algebraic_variables[123] = constants[40]*(algebraic_variables[122]*states[37]*states[30]*states[2]-states[31]*states[33]*algebraic_variables[3])/(algebraic_variables[122]*constants[244]*constants[241]*computed_constants[80]*(2.0*constants[242]+constants[242]*states[37]/constants[244]+states[37]*states[30]*states[2]/(constants[244]*constants[241]*computed_constants[80])+constants[242]*states[31]*algebraic_variables[3]/(constants[245]*computed_constants[80])+states[31]*states[33]*algebraic_variables[3]/(constants[245]*constants[243]*computed_constants[80])+constants[242]*states[31]/constants[245]+constants[242]*states[37]*states[2]/(constants[244]*computed_constants[80])+constants[242]*states[2]/computed_constants[80]+constants[242]*states[33]*algebraic_variables[3]/(constants[243]*computed_constants[80])+constants[242]*algebraic_variables[3]/computed_constants[80]+constants[242]*states[30]*states[2]/(constants[241]*computed_constants[80])))
    algebraic_variables[124] = constants[38]*(states[38]/algebraic_variables[50]*states[29]/algebraic_variables[55]-states[26]/algebraic_variables[49]*states[34]/algebraic_variables[56])
    algebraic_variables[125] = constants[5]*constants[10]*(states[39]-states[32])
    algebraic_variables[126] = constants[5]*constants[10]*(states[40]-states[16])
    algebraic_variables[127] = constants[5]*constants[10]*(states[41]-states[34])
    algebraic_variables[128] = constants[5]*constants[10]*(states[42]-states[35])
    algebraic_variables[129] = constants[5]*constants[10]*(states[43]-states[38])
    algebraic_variables[130] = constants[5]*constants[10]*(states[44]-states[33])
    algebraic_variables[131] = constants[5]*constants[10]*(states[45]-states[37])
    algebraic_variables[132] = constants[5]*constants[246]*(states[47]-states[46])
    algebraic_variables[133] = constants[5]*constants[10]*(states[49]-states[48])
    algebraic_variables[134] = constants[5]*constants[9]*(states[9]-states[50])
    algebraic_variables[135] = constants[5]*constants[9]*(states[7]-states[51])
    algebraic_variables[136] = constants[5]*constants[9]*(states[53]-states[52])
    algebraic_variables[137] = constants[5]*constants[8]*(states[54]-states[14])
    algebraic_variables[138] = 1.0*exp(-(computed_constants[81]+4.0*constants[2]*states[36])/computed_constants[4])
    algebraic_variables[139] = algebraic_variables[138]*pow(states[2], 5.0)/pow(algebraic_variables[3], 4.0)
    algebraic_variables[140] = constants[41]*(algebraic_variables[139]*states[18]*algebraic_variables[97]-algebraic_variables[76]*states[28])
    algebraic_variables[141] = 1.0*exp(-(computed_constants[82]+2.0*constants[2]*states[36])/computed_constants[4])
    algebraic_variables[142] = algebraic_variables[141]*pow(states[2], 2.0)/pow(states[2], 4.0)
    algebraic_variables[143] = states[28] if gt_func(states[28], constants[247]) else constants[247]
    algebraic_variables[144] = algebraic_variables[97] if gt_func(algebraic_variables[97], constants[247]) else constants[247]
    algebraic_variables[145] = constants[16]-states[55]
    algebraic_variables[146] = constants[42]*(1.0+states[13]/constants[43])/(1.0+states[13]/constants[44])*(sqrt(algebraic_variables[142])*algebraic_variables[145]*sqrt(algebraic_variables[143])-states[55]*sqrt(algebraic_variables[144]))
    algebraic_variables[147] = exp(-(computed_constants[83]+4.0*constants[2]*states[36])/computed_constants[4])
    algebraic_variables[148] = algebraic_variables[147]*pow(states[2], 4.0)/(pow(algebraic_variables[3], 2.0)*pow(1.0, 2.0))
    algebraic_variables[149] = states[56] if gt_func(states[56], constants[248]) else constants[248]
    algebraic_variables[150] = constants[45]*algebraic_variables[149]/(algebraic_variables[149]+constants[13])*exp(constants[2]*states[36]/computed_constants[4])*states[55]/constants[16]*(pow(algebraic_variables[148], 1.0/2.0)*states[55]*pow(algebraic_variables[149]/1.0, 1.0/4.0)-algebraic_variables[145])
    algebraic_variables[151] = exp(-(computed_constants[84]-constants[7]*constants[2]*states[36])/computed_constants[4])/1.0
    algebraic_variables[152] = algebraic_variables[151]*pow(algebraic_variables[3], constants[7])/pow(states[2], constants[7]-1.0)*algebraic_variables[0]/(algebraic_variables[8]*algebraic_variables[25])
    algebraic_variables[153] = constants[46]*(algebraic_variables[152]*states[8]*states[13]-states[6])
    algebraic_variables[154] = constants[47]*(states[50]/algebraic_variables[9]/(states[50]/algebraic_variables[9]+states[51]/algebraic_variables[4]*exp(constants[12]*constants[2]*states[36]/computed_constants[4]))-states[8]/algebraic_variables[8]/(states[8]/algebraic_variables[8]+states[6]/algebraic_variables[0]*exp(constants[12]*(constants[2]-1.0)*states[36]/computed_constants[4])))*states[50]/algebraic_variables[9]/(states[50]/algebraic_variables[9]+constants[11]) if and_func(gt_func(states[50], constants[249]), gt_func(states[6], constants[249])) else 0.0
    algebraic_variables[155] = constants[48]*(algebraic_variables[29]*algebraic_variables[3]-algebraic_variables[28]*states[2])/(constants[49]*(1.0+algebraic_variables[29]/constants[49])*(1.0+algebraic_variables[28]/constants[49]))
    algebraic_variables[156] = constants[51]*states[36]*(algebraic_variables[3]*exp(constants[2]*states[36]/computed_constants[4])-states[2])/(exp(constants[2]*states[36]/computed_constants[4])-1.0) if gt_func(fabs(states[36]), constants[250]) else constants[51]*computed_constants[4]*(algebraic_variables[3]-states[2])/constants[2]
    algebraic_variables[157] = constants[50]*(algebraic_variables[1]*states[2]-states[0]*algebraic_variables[3])
    algebraic_variables[158] = computed_constants[86]*algebraic_variables[66]*algebraic_variables[10]/(states[5]*algebraic_variables[5]*computed_constants[45])
    algebraic_variables[159] = algebraic_variables[158]*computed_constants[6]*algebraic_variables[5]/(computed_constants[9]*algebraic_variables[10])
    algebraic_variables[160] = computed_constants[3]/(constants[251]*constants[256])*(algebraic_variables[7]*states[57]-states[58]*algebraic_variables[12]/algebraic_variables[159])/(1.0+algebraic_variables[7]/constants[257]+states[57]/constants[251]+algebraic_variables[7]*states[57]/(constants[251]*constants[256])+states[58]/constants[255]+algebraic_variables[12]/constants[254]+states[58]*algebraic_variables[12]/(constants[254]*constants[253])+states[58]*states[57]/(constants[252]*constants[251]))
    algebraic_variables[161] = constants[18]-states[59]
    algebraic_variables[162] = 0.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 5.0))) else constants[260]*(computed_constants[87]*states[9]/algebraic_variables[10]*states[59]*states[5]-states[7]/algebraic_variables[5]*algebraic_variables[161])
    algebraic_variables[163] = computed_constants[89]*algebraic_variables[4]*algebraic_variables[14]/(algebraic_variables[9]*algebraic_variables[9])
    algebraic_variables[164] = computed_constants[89]*algebraic_variables[5]*algebraic_variables[15]/(algebraic_variables[10]*algebraic_variables[10])
    algebraic_variables[165] = 0.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 5.0))) else constants[261]*(algebraic_variables[163]*states[50]*states[50]-states[52]*states[51])
    algebraic_variables[166] = 0.0 if or_func(eq_func(constants[0], 1.0), or_func(eq_func(constants[0], 2.0), eq_func(constants[0], 5.0))) else constants[261]*(algebraic_variables[164]*states[9]*states[9]-states[53]*states[7])
    algebraic_variables[167] = (algebraic_variables[77]+algebraic_variables[87]+algebraic_variables[90]+algebraic_variables[106]-algebraic_variables[140])/constants[3]
    algebraic_variables[168] = -algebraic_variables[167]
    algebraic_variables[169] = (algebraic_variables[98]+algebraic_variables[140]-algebraic_variables[146])/constants[3]
    algebraic_variables[170] = -algebraic_variables[169]
    algebraic_variables[171] = (algebraic_variables[111]+algebraic_variables[153]-algebraic_variables[154])/constants[3]
    algebraic_variables[172] = (-algebraic_variables[111]-algebraic_variables[153]+algebraic_variables[154])/constants[3]
    algebraic_variables[173] = (algebraic_variables[93]-algebraic_variables[111])/constants[3]
    algebraic_variables[174] = (-algebraic_variables[93]+algebraic_variables[111])/constants[3]
    algebraic_variables[175] = (-algebraic_variables[93]-algebraic_variables[153]+algebraic_variables[155]-algebraic_variables[121])/constants[3]
    algebraic_variables[176] = (-algebraic_variables[77]+algebraic_variables[117])/constants[3]
    algebraic_variables[177] = (algebraic_variables[77]-algebraic_variables[81])/constants[3]
    algebraic_variables[178] = (-algebraic_variables[84]+algebraic_variables[119]+algebraic_variables[81])/constants[3]
    algebraic_variables[179] = (algebraic_variables[84]-algebraic_variables[87])/constants[3]
    algebraic_variables[180] = (algebraic_variables[87]-algebraic_variables[90]-algebraic_variables[116]+algebraic_variables[120])/constants[3]
    algebraic_variables[181] = (algebraic_variables[90]-algebraic_variables[93])/constants[3]
    algebraic_variables[182] = (-algebraic_variables[77]-algebraic_variables[90]+algebraic_variables[93]+algebraic_variables[81])/constants[3]
    algebraic_variables[183] = (algebraic_variables[93]-algebraic_variables[98]+algebraic_variables[124])/constants[3]
    algebraic_variables[184] = (algebraic_variables[98]-algebraic_variables[102])/constants[3]
    algebraic_variables[185] = (algebraic_variables[102]-algebraic_variables[106]+algebraic_variables[121]-algebraic_variables[120]-algebraic_variables[119]-algebraic_variables[124])/constants[3]
    algebraic_variables[186] = (-algebraic_variables[81]+algebraic_variables[106]+algebraic_variables[116])/constants[3]
    algebraic_variables[187] = (algebraic_variables[116]+algebraic_variables[118]-algebraic_variables[123])/constants[3]
    algebraic_variables[188] = (-algebraic_variables[116]+algebraic_variables[123])/constants[3]
    algebraic_variables[192] = -(states[2]*states[2]/(constants[134]*constants[135]*pow(computed_constants[55], 2.0))+states[2]*states[6]/(computed_constants[5]*computed_constants[6]*pow(algebraic_variables[0], 2.0))+states[2]*states[8]/(computed_constants[8]*computed_constants[9]*pow(algebraic_variables[8], 2.0))+states[2]*states[10]/(computed_constants[11]*computed_constants[12]*pow(algebraic_variables[13], 2.0))+states[2]*states[11]/(computed_constants[5]*computed_constants[6]*pow(algebraic_variables[17], 2.0))+states[2]*states[12]/(computed_constants[8]*computed_constants[9]*pow(algebraic_variables[21], 2.0))+states[2]*states[13]/(computed_constants[20]*computed_constants[21]*pow(algebraic_variables[25], 2.0))+states[2]*states[18]/(constants[110]*constants[111]*pow(computed_constants[47], 2.0))+states[2]*algebraic_variables[76]/(constants[107]*constants[108]*pow(computed_constants[46], 2.0))+states[2]*states[28]/(constants[113]*constants[114]*pow(computed_constants[48], 2.0))+states[2]*algebraic_variables[97]/(constants[116]*constants[117]*pow(computed_constants[49], 2.0))+states[2]*states[20]/(constants[98]*computed_constants[39]*pow(algebraic_variables[61], 2.0))+states[2]*states[23]/(constants[89]*computed_constants[24]*pow(algebraic_variables[33], 2.0))+states[2]*states[17]/(constants[119]*constants[120]*pow(computed_constants[50], 2.0))+states[2]*states[15]/(computed_constants[25]*computed_constants[26]*pow(algebraic_variables[36], 2.0))+states[2]*states[24]/(computed_constants[28]*computed_constants[29]*pow(algebraic_variables[43], 2.0))+states[2]*states[25]/(constants[122]*constants[123]*pow(computed_constants[51], 2.0))+states[2]*states[22]/(computed_constants[30]*constants[92]*pow(algebraic_variables[46], 2.0))+states[2]*states[19]/(computed_constants[23]*constants[87]*pow(algebraic_variables[30], 2.0))+states[2]*states[26]/(computed_constants[31]*computed_constants[32]*pow(algebraic_variables[49], 2.0))+states[2]*states[27]/(computed_constants[34]*constants[94]*pow(algebraic_variables[52], 2.0))+states[2]*states[29]/(computed_constants[35]*computed_constants[36]*pow(algebraic_variables[55], 2.0))+states[2]*states[30]/(computed_constants[41]*computed_constants[42]*pow(algebraic_variables[67], 2.0))+states[2]*states[31]/(computed_constants[43]*computed_constants[44]*pow(algebraic_variables[70], 2.0))+states[2]*states[0]/(constants[140]*constants[141]*pow(computed_constants[57], 2.0))+states[2]*states[1]/(constants[137]*constants[138]*pow(computed_constants[56], 2.0))+states[2]*states[56]/(constants[125]*constants[126]*pow(computed_constants[52], 2.0))+states[2]*computed_constants[103]/(constants[128]*constants[129]*pow(computed_constants[53], 2.0))+states[2]*computed_constants[104]/(constants[131]*constants[132]*pow(computed_constants[54], 2.0))+states[2]*states[21]/(computed_constants[38]*constants[96]*pow(algebraic_variables[58], 2.0)))
    algebraic_variables[193] = -(states[2]*states[2]/(constants[134]*constants[136]*pow(computed_constants[55], 2.0))+states[2]*states[6]/(computed_constants[5]*computed_constants[7]*pow(algebraic_variables[0], 2.0))+states[2]*states[8]/(computed_constants[8]*computed_constants[10]*pow(algebraic_variables[8], 2.0))+states[2]*states[10]/(computed_constants[11]*computed_constants[13]*pow(algebraic_variables[13], 2.0))+states[2]*states[11]/(computed_constants[5]*computed_constants[7]*pow(algebraic_variables[17], 2.0))+states[2]*states[12]/(computed_constants[8]*computed_constants[10]*pow(algebraic_variables[21], 2.0))+states[2]*states[13]/(computed_constants[20]*computed_constants[22]*pow(algebraic_variables[25], 2.0))+states[2]*states[18]/(constants[110]*constants[112]*pow(computed_constants[47], 2.0))+states[2]*algebraic_variables[76]/(constants[107]*constants[109]*pow(computed_constants[46], 2.0))+states[2]*states[28]/(constants[113]*constants[115]*pow(computed_constants[48], 2.0))+states[2]*algebraic_variables[97]/(constants[116]*constants[118]*pow(computed_constants[49], 2.0))+states[2]*states[20]/(constants[98]*constants[99]*pow(algebraic_variables[61], 2.0))+states[2]*states[23]/(constants[89]*constants[90]*pow(algebraic_variables[33], 2.0))+states[2]*states[17]/(constants[119]*constants[121]*pow(computed_constants[50], 2.0))+states[2]*states[15]/(computed_constants[25]*computed_constants[27]*pow(algebraic_variables[36], 2.0))+states[2]*states[24]/(computed_constants[28]*constants[91]*pow(algebraic_variables[43], 2.0))+states[2]*states[25]/(constants[122]*constants[124]*pow(computed_constants[51], 2.0))+states[2]*states[22]/(computed_constants[30]*constants[93]*pow(algebraic_variables[46], 2.0))+states[2]*states[19]/(computed_constants[23]*constants[88]*pow(algebraic_variables[30], 2.0))+states[2]*states[26]/(computed_constants[31]*computed_constants[33]*pow(algebraic_variables[49], 2.0))+states[2]*states[27]/(computed_constants[34]*constants[95]*pow(algebraic_variables[52], 2.0))+states[2]*states[29]/(computed_constants[35]*computed_constants[37]*pow(algebraic_variables[55], 2.0))+states[2]*states[30]/(computed_constants[41]*constants[102]*pow(algebraic_variables[67], 2.0))+states[2]*states[31]/(computed_constants[43]*constants[103]*pow(algebraic_variables[70], 2.0))+states[2]*states[0]/(constants[140]*constants[142]*pow(computed_constants[57], 2.0))+states[2]*states[1]/(constants[137]*constants[139]*pow(computed_constants[56], 2.0))+states[2]*states[56]/(constants[125]*constants[127]*pow(computed_constants[52], 2.0))+states[2]*computed_constants[103]/(constants[128]*constants[130]*pow(computed_constants[53], 2.0))+states[2]*computed_constants[104]/(constants[131]*constants[133]*pow(computed_constants[54], 2.0))+states[2]*states[21]/(computed_constants[38]*constants[97]*pow(algebraic_variables[58], 2.0)))
    algebraic_variables[202] = (1.0+states[1]/constants[135]+states[0]/constants[136])*states[2]/(constants[134]*pow(computed_constants[55], 2.0))+(1.0+states[1]/computed_constants[6]+states[0]/computed_constants[7])*states[6]/(computed_constants[5]*pow(algebraic_variables[0], 2.0))+(1.0+states[1]/computed_constants[9]+states[0]/computed_constants[10])*states[8]/(computed_constants[8]*pow(algebraic_variables[8], 2.0))+(1.0+states[1]/computed_constants[12]+states[0]/computed_constants[13])*states[10]/(computed_constants[11]*pow(algebraic_variables[13], 2.0))+(1.0+states[1]/computed_constants[6]+states[0]/computed_constants[7])*states[11]/(computed_constants[5]*pow(algebraic_variables[17], 2.0))+(1.0+states[1]/computed_constants[9]+states[0]/computed_constants[10])*states[12]/(computed_constants[8]*pow(algebraic_variables[21], 2.0))+(1.0+states[1]/computed_constants[21]+states[0]/computed_constants[22])*states[13]/(computed_constants[20]*pow(algebraic_variables[25], 2.0))+(1.0+states[1]/constants[111]+states[0]/constants[112])*states[18]/(constants[110]*pow(computed_constants[47], 2.0))+(1.0+states[1]/constants[108]+states[0]/constants[109])*algebraic_variables[76]/(constants[107]*pow(computed_constants[46], 2.0))+(1.0+states[1]/constants[114]+states[0]/constants[115])*states[28]/(constants[113]*pow(computed_constants[48], 2.0))+(1.0+states[1]/constants[117]+states[0]/constants[118])*algebraic_variables[97]/(constants[116]*pow(computed_constants[49], 2.0))+(1.0+states[1]/computed_constants[39]+states[0]/constants[99])*states[20]/(constants[98]*pow(algebraic_variables[61], 2.0))+(1.0+states[1]/computed_constants[24]+states[0]/constants[90])*states[23]/(constants[89]*pow(algebraic_variables[33], 2.0))+(1.0+states[1]/constants[120]+states[0]/constants[121])*states[17]/(constants[119]*pow(computed_constants[50], 2.0))+(1.0+states[1]/computed_constants[26]+states[0]/computed_constants[27])*states[15]/(computed_constants[25]*pow(algebraic_variables[36], 2.0))+(1.0+states[1]/computed_constants[29]+states[0]/constants[91])*states[24]/(computed_constants[28]*pow(algebraic_variables[43], 2.0))+(1.0+states[1]/constants[123]+states[0]/constants[124])*states[25]/(constants[122]*pow(computed_constants[51], 2.0))+(1.0+states[1]/constants[92]+states[0]/constants[93])*states[22]/(computed_constants[30]*pow(algebraic_variables[46], 2.0))+(1.0+states[1]/constants[87]+states[0]/constants[88])*states[19]/(computed_constants[23]*pow(algebraic_variables[30], 2.0))+(1.0+states[1]/computed_constants[32]+states[0]/computed_constants[33])*states[26]/(computed_constants[31]*pow(algebraic_variables[49], 2.0))+(1.0+states[1]/constants[94]+states[0]/constants[95])*states[27]/(computed_constants[34]*pow(algebraic_variables[52], 2.0))+(1.0+states[1]/computed_constants[36]+states[0]/computed_constants[37])*states[29]/(computed_constants[35]*pow(algebraic_variables[55], 2.0))+(1.0+states[1]/computed_constants[42]+states[0]/constants[102])*states[30]/(computed_constants[41]*pow(algebraic_variables[67], 2.0))+(1.0+states[1]/computed_constants[44]+states[0]/constants[103])*states[31]/(computed_constants[43]*pow(algebraic_variables[70], 2.0))+(1.0+states[1]/constants[141]+states[0]/constants[142])*states[0]/(constants[140]*pow(computed_constants[57], 2.0))+(1.0+states[1]/constants[138]+states[0]/constants[139])*states[1]/(constants[137]*pow(computed_constants[56], 2.0))+(1.0+states[1]/constants[126]+states[0]/constants[127])*states[56]/(constants[125]*pow(computed_constants[52], 2.0))+(1.0+states[1]/constants[129]+states[0]/constants[130])*computed_constants[103]/(constants[128]*pow(computed_constants[53], 2.0))+(1.0+states[1]/constants[132]+states[0]/constants[133])*computed_constants[104]/(constants[131]*pow(computed_constants[54], 2.0))+(1.0+states[1]/constants[96]+states[0]/constants[97])*states[21]/(computed_constants[38]*pow(algebraic_variables[58], 2.0))
    algebraic_variables[199] = -(states[1]*states[2]/(constants[135]*constants[134]*pow(computed_constants[55], 2.0))+states[1]*states[6]/(computed_constants[6]*computed_constants[5]*pow(algebraic_variables[0], 2.0))+states[1]*states[8]/(computed_constants[9]*computed_constants[8]*pow(algebraic_variables[8], 2.0))+states[1]*states[10]/(computed_constants[12]*computed_constants[11]*pow(algebraic_variables[13], 2.0))+states[1]*states[11]/(computed_constants[6]*computed_constants[5]*pow(algebraic_variables[17], 2.0))+states[1]*states[12]/(computed_constants[9]*computed_constants[8]*pow(algebraic_variables[21], 2.0))+states[1]*states[13]/(computed_constants[21]*computed_constants[20]*pow(algebraic_variables[25], 2.0))+states[1]*states[18]/(constants[111]*constants[110]*pow(computed_constants[47], 2.0))+states[1]*algebraic_variables[76]/(constants[108]*constants[107]*pow(computed_constants[46], 2.0))+states[1]*states[28]/(constants[114]*constants[113]*pow(computed_constants[48], 2.0))+states[1]*algebraic_variables[97]/(constants[117]*constants[116]*pow(computed_constants[49], 2.0))+states[1]*states[20]/(computed_constants[39]*constants[98]*pow(algebraic_variables[61], 2.0))+states[1]*states[23]/(computed_constants[24]*constants[89]*pow(algebraic_variables[33], 2.0))+states[1]*states[17]/(constants[120]*constants[119]*pow(computed_constants[50], 2.0))+states[1]*states[15]/(computed_constants[26]*computed_constants[25]*pow(algebraic_variables[36], 2.0))+states[1]*states[24]/(computed_constants[29]*computed_constants[28]*pow(algebraic_variables[43], 2.0))+states[1]*states[25]/(constants[123]*constants[122]*pow(computed_constants[51], 2.0))+states[1]*states[22]/(constants[92]*computed_constants[30]*pow(algebraic_variables[46], 2.0))+states[1]*states[19]/(constants[87]*computed_constants[23]*pow(algebraic_variables[30], 2.0))+states[1]*states[26]/(computed_constants[32]*computed_constants[31]*pow(algebraic_variables[49], 2.0))+states[1]*states[27]/(constants[94]*computed_constants[34]*pow(algebraic_variables[52], 2.0))+states[1]*states[29]/(computed_constants[36]*computed_constants[35]*pow(algebraic_variables[55], 2.0))+states[1]*states[30]/(computed_constants[42]*computed_constants[41]*pow(algebraic_variables[67], 2.0))+states[1]*states[31]/(computed_constants[44]*computed_constants[43]*pow(algebraic_variables[70], 2.0))+states[1]*states[0]/(constants[141]*constants[140]*pow(computed_constants[57], 2.0))+states[1]*states[1]/(constants[138]*constants[137]*pow(computed_constants[56], 2.0))+states[1]*states[56]/(constants[126]*constants[125]*pow(computed_constants[52], 2.0))+states[1]*computed_constants[103]/(constants[129]*constants[128]*pow(computed_constants[53], 2.0))+states[1]*computed_constants[104]/(constants[132]*constants[131]*pow(computed_constants[54], 2.0))+states[1]*states[21]/(constants[96]*computed_constants[38]*pow(algebraic_variables[58], 2.0)))
    algebraic_variables[191] = -(states[1]*states[2]/(constants[135]*constants[136]*pow(computed_constants[55], 2.0))+states[1]*states[6]/(computed_constants[6]*computed_constants[7]*pow(algebraic_variables[0], 2.0))+states[1]*states[8]/(computed_constants[9]*computed_constants[10]*pow(algebraic_variables[8], 2.0))+states[1]*states[10]/(computed_constants[12]*computed_constants[13]*pow(algebraic_variables[13], 2.0))+states[1]*states[11]/(computed_constants[6]*computed_constants[7]*pow(algebraic_variables[17], 2.0))+states[1]*states[12]/(computed_constants[9]*computed_constants[10]*pow(algebraic_variables[21], 2.0))+states[1]*states[13]/(computed_constants[21]*computed_constants[22]*pow(algebraic_variables[25], 2.0))+states[1]*states[18]/(constants[111]*constants[112]*pow(computed_constants[47], 2.0))+states[1]*algebraic_variables[76]/(constants[108]*constants[109]*pow(computed_constants[46], 2.0))+states[1]*states[28]/(constants[114]*constants[115]*pow(computed_constants[48], 2.0))+states[1]*algebraic_variables[97]/(constants[117]*constants[118]*pow(computed_constants[49], 2.0))+states[1]*states[20]/(computed_constants[39]*constants[99]*pow(algebraic_variables[61], 2.0))+states[1]*states[23]/(computed_constants[24]*constants[90]*pow(algebraic_variables[33], 2.0))+states[1]*states[17]/(constants[120]*constants[121]*pow(computed_constants[50], 2.0))+states[1]*states[15]/(computed_constants[26]*computed_constants[27]*pow(algebraic_variables[36], 2.0))+states[1]*states[24]/(computed_constants[29]*constants[91]*pow(algebraic_variables[43], 2.0))+states[1]*states[25]/(constants[123]*constants[124]*pow(computed_constants[51], 2.0))+states[1]*states[22]/(constants[92]*constants[93]*pow(algebraic_variables[46], 2.0))+states[1]*states[19]/(constants[87]*constants[88]*pow(algebraic_variables[30], 2.0))+states[1]*states[26]/(computed_constants[32]*computed_constants[33]*pow(algebraic_variables[49], 2.0))+states[1]*states[27]/(constants[94]*constants[95]*pow(algebraic_variables[52], 2.0))+states[1]*states[29]/(computed_constants[36]*computed_constants[37]*pow(algebraic_variables[55], 2.0))+states[1]*states[30]/(computed_constants[42]*constants[102]*pow(algebraic_variables[67], 2.0))+states[1]*states[31]/(computed_constants[44]*constants[103]*pow(algebraic_variables[70], 2.0))+states[1]*states[0]/(constants[141]*constants[142]*pow(computed_constants[57], 2.0))+states[1]*states[1]/(constants[138]*constants[139]*pow(computed_constants[56], 2.0))+states[1]*states[56]/(constants[126]*constants[127]*pow(computed_constants[52], 2.0))+states[1]*computed_constants[103]/(constants[129]*constants[130]*pow(computed_constants[53], 2.0))+states[1]*computed_constants[104]/(constants[132]*constants[133]*pow(computed_constants[54], 2.0))+states[1]*states[21]/(constants[96]*constants[97]*pow(algebraic_variables[58], 2.0)))
    algebraic_variables[203] = (1.0+states[2]/constants[134]+states[0]/constants[136])*states[2]/(constants[135]*pow(computed_constants[55], 2.0))+(1.0+states[2]/computed_constants[5]+states[0]/computed_constants[7])*states[6]/(computed_constants[6]*pow(algebraic_variables[0], 2.0))+(1.0+states[2]/computed_constants[8]+states[0]/computed_constants[10])*states[8]/(computed_constants[9]*pow(algebraic_variables[8], 2.0))+(1.0+states[2]/computed_constants[11]+states[0]/computed_constants[13])*states[10]/(computed_constants[12]*pow(algebraic_variables[13], 2.0))+(1.0+states[2]/computed_constants[5]+states[0]/computed_constants[7])*states[11]/(computed_constants[6]*pow(algebraic_variables[17], 2.0))+(1.0+states[2]/computed_constants[8]+states[0]/computed_constants[10])*states[12]/(computed_constants[9]*pow(algebraic_variables[21], 2.0))+(1.0+states[2]/computed_constants[20]+states[0]/computed_constants[22])*states[13]/(computed_constants[21]*pow(algebraic_variables[25], 2.0))+(1.0+states[2]/constants[110]+states[0]/constants[112])*states[18]/(constants[111]*pow(computed_constants[47], 2.0))+(1.0+states[2]/constants[107]+states[0]/constants[109])*algebraic_variables[76]/(constants[108]*pow(computed_constants[46], 2.0))+(1.0+states[2]/constants[113]+states[0]/constants[115])*states[28]/(constants[114]*pow(computed_constants[48], 2.0))+(1.0+states[2]/constants[116]+states[0]/constants[118])*algebraic_variables[97]/(constants[117]*pow(computed_constants[49], 2.0))+(1.0+states[2]/constants[98]+states[0]/constants[99])*states[20]/(computed_constants[39]*pow(algebraic_variables[61], 2.0))+(1.0+states[2]/constants[89]+states[0]/constants[90])*states[23]/(computed_constants[24]*pow(algebraic_variables[33], 2.0))+(1.0+states[2]/constants[119]+states[0]/constants[121])*states[17]/(constants[120]*pow(computed_constants[50], 2.0))+(1.0+states[2]/computed_constants[25]+states[0]/computed_constants[27])*states[15]/(computed_constants[26]*pow(algebraic_variables[36], 2.0))+(1.0+states[2]/computed_constants[28]+states[0]/constants[91])*states[24]/(computed_constants[29]*pow(algebraic_variables[43], 2.0))+(1.0+states[2]/constants[122]+states[0]/constants[124])*states[25]/(constants[123]*pow(computed_constants[51], 2.0))+(1.0+states[2]/computed_constants[30]+states[0]/constants[93])*states[22]/(constants[92]*pow(algebraic_variables[46], 2.0))+(1.0+states[2]/computed_constants[23]+states[0]/constants[88])*states[19]/(constants[87]*pow(algebraic_variables[30], 2.0))+(1.0+states[2]/computed_constants[31]+states[0]/computed_constants[33])*states[26]/(computed_constants[32]*pow(algebraic_variables[49], 2.0))+(1.0+states[2]/computed_constants[34]+states[0]/constants[95])*states[27]/(constants[94]*pow(algebraic_variables[52], 2.0))+(1.0+states[2]/computed_constants[35]+states[0]/computed_constants[37])*states[29]/(computed_constants[36]*pow(algebraic_variables[55], 2.0))+(1.0+states[2]/computed_constants[41]+states[0]/constants[102])*states[30]/(computed_constants[42]*pow(algebraic_variables[67], 2.0))+(1.0+states[2]/computed_constants[43]+states[0]/constants[103])*states[31]/(computed_constants[44]*pow(algebraic_variables[70], 2.0))+(1.0+states[2]/constants[140]+states[0]/constants[142])*states[0]/(constants[141]*pow(computed_constants[57], 2.0))+(1.0+states[2]/constants[137]+states[0]/constants[139])*states[1]/(constants[138]*pow(computed_constants[56], 2.0))+(1.0+states[2]/constants[125]+states[0]/constants[127])*states[56]/(constants[126]*pow(computed_constants[52], 2.0))+(1.0+states[2]/constants[128]+states[0]/constants[130])*computed_constants[103]/(constants[129]*pow(computed_constants[53], 2.0))+(1.0+states[2]/constants[131]+states[0]/constants[133])*computed_constants[104]/(constants[132]*pow(computed_constants[54], 2.0))+(1.0+states[2]/computed_constants[38]+states[0]/constants[97])*states[21]/(constants[96]*pow(algebraic_variables[58], 2.0))
    algebraic_variables[201] = -(states[0]*states[2]/(constants[136]*constants[134]*pow(computed_constants[55], 2.0))+states[0]*states[6]/(computed_constants[7]*computed_constants[5]*pow(algebraic_variables[0], 2.0))+states[0]*states[8]/(computed_constants[10]*computed_constants[8]*pow(algebraic_variables[8], 2.0))+states[0]*states[10]/(computed_constants[13]*computed_constants[11]*pow(algebraic_variables[13], 2.0))+states[0]*states[11]/(computed_constants[7]*computed_constants[5]*pow(algebraic_variables[17], 2.0))+states[0]*states[12]/(computed_constants[10]*computed_constants[8]*pow(algebraic_variables[21], 2.0))+states[0]*states[13]/(computed_constants[22]*computed_constants[20]*pow(algebraic_variables[25], 2.0))+states[0]*states[18]/(constants[112]*constants[110]*pow(computed_constants[47], 2.0))+states[0]*algebraic_variables[76]/(constants[109]*constants[107]*pow(computed_constants[46], 2.0))+states[0]*states[28]/(constants[115]*constants[113]*pow(computed_constants[48], 2.0))+states[0]*algebraic_variables[97]/(constants[118]*constants[116]*pow(computed_constants[49], 2.0))+states[0]*states[20]/(constants[99]*constants[98]*pow(algebraic_variables[61], 2.0))+states[0]*states[23]/(constants[90]*constants[89]*pow(algebraic_variables[33], 2.0))+states[0]*states[17]/(constants[121]*constants[119]*pow(computed_constants[50], 2.0))+states[0]*states[15]/(computed_constants[27]*computed_constants[25]*pow(algebraic_variables[36], 2.0))+states[0]*states[24]/(constants[91]*computed_constants[28]*pow(algebraic_variables[43], 2.0))+states[0]*states[25]/(constants[124]*constants[122]*pow(computed_constants[51], 2.0))+states[0]*states[22]/(constants[93]*computed_constants[30]*pow(algebraic_variables[46], 2.0))+states[0]*states[19]/(constants[88]*computed_constants[23]*pow(algebraic_variables[30], 2.0))+states[0]*states[26]/(computed_constants[33]*computed_constants[31]*pow(algebraic_variables[49], 2.0))+states[0]*states[27]/(constants[95]*computed_constants[34]*pow(algebraic_variables[52], 2.0))+states[0]*states[29]/(computed_constants[37]*computed_constants[35]*pow(algebraic_variables[55], 2.0))+states[0]*states[30]/(constants[102]*computed_constants[41]*pow(algebraic_variables[67], 2.0))+states[0]*states[31]/(constants[103]*computed_constants[43]*pow(algebraic_variables[70], 2.0))+states[0]*states[0]/(constants[142]*constants[140]*pow(computed_constants[57], 2.0))+states[0]*states[1]/(constants[139]*constants[137]*pow(computed_constants[56], 2.0))+states[0]*states[56]/(constants[127]*constants[125]*pow(computed_constants[52], 2.0))+states[0]*computed_constants[103]/(constants[130]*constants[128]*pow(computed_constants[53], 2.0))+states[0]*computed_constants[104]/(constants[133]*constants[131]*pow(computed_constants[54], 2.0))+states[0]*states[21]/(constants[97]*computed_constants[38]*pow(algebraic_variables[58], 2.0)))
    algebraic_variables[196] = -(states[0]*states[2]/(constants[136]*constants[135]*pow(computed_constants[55], 2.0))+states[0]*states[6]/(computed_constants[7]*computed_constants[6]*pow(algebraic_variables[0], 2.0))+states[0]*states[8]/(computed_constants[10]*computed_constants[9]*pow(algebraic_variables[8], 2.0))+states[0]*states[10]/(computed_constants[13]*computed_constants[12]*pow(algebraic_variables[13], 2.0))+states[0]*states[11]/(computed_constants[7]*computed_constants[6]*pow(algebraic_variables[17], 2.0))+states[0]*states[12]/(computed_constants[10]*computed_constants[9]*pow(algebraic_variables[21], 2.0))+states[0]*states[13]/(computed_constants[22]*computed_constants[21]*pow(algebraic_variables[25], 2.0))+states[0]*states[18]/(constants[112]*constants[111]*pow(computed_constants[47], 2.0))+states[0]*algebraic_variables[76]/(constants[109]*constants[108]*pow(computed_constants[46], 2.0))+states[0]*states[28]/(constants[115]*constants[114]*pow(computed_constants[48], 2.0))+states[0]*algebraic_variables[97]/(constants[118]*constants[117]*pow(computed_constants[49], 2.0))+states[0]*states[20]/(constants[99]*computed_constants[39]*pow(algebraic_variables[61], 2.0))+states[0]*states[23]/(constants[90]*computed_constants[24]*pow(algebraic_variables[33], 2.0))+states[0]*states[17]/(constants[121]*constants[120]*pow(computed_constants[50], 2.0))+states[0]*states[15]/(computed_constants[27]*computed_constants[26]*pow(algebraic_variables[36], 2.0))+states[0]*states[24]/(constants[91]*computed_constants[29]*pow(algebraic_variables[43], 2.0))+states[0]*states[25]/(constants[124]*constants[123]*pow(computed_constants[51], 2.0))+states[0]*states[22]/(constants[93]*constants[92]*pow(algebraic_variables[46], 2.0))+states[0]*states[19]/(constants[88]*constants[87]*pow(algebraic_variables[30], 2.0))+states[0]*states[26]/(computed_constants[33]*computed_constants[32]*pow(algebraic_variables[49], 2.0))+states[0]*states[27]/(constants[95]*constants[94]*pow(algebraic_variables[52], 2.0))+states[0]*states[29]/(computed_constants[37]*computed_constants[36]*pow(algebraic_variables[55], 2.0))+states[0]*states[30]/(constants[102]*computed_constants[42]*pow(algebraic_variables[67], 2.0))+states[0]*states[31]/(constants[103]*computed_constants[44]*pow(algebraic_variables[70], 2.0))+states[0]*states[0]/(constants[142]*constants[141]*pow(computed_constants[57], 2.0))+states[0]*states[1]/(constants[139]*constants[138]*pow(computed_constants[56], 2.0))+states[0]*states[56]/(constants[127]*constants[126]*pow(computed_constants[52], 2.0))+states[0]*computed_constants[103]/(constants[130]*constants[129]*pow(computed_constants[53], 2.0))+states[0]*computed_constants[104]/(constants[133]*constants[132]*pow(computed_constants[54], 2.0))+states[0]*states[21]/(constants[97]*constants[96]*pow(algebraic_variables[58], 2.0)))
    algebraic_variables[204] = (1.0+states[2]/constants[134]+states[1]/constants[135])*states[2]/(constants[136]*pow(computed_constants[55], 2.0))+(1.0+states[2]/computed_constants[5]+states[1]/computed_constants[6])*states[6]/(computed_constants[7]*pow(algebraic_variables[0], 2.0))+(1.0+states[2]/computed_constants[8]+states[1]/computed_constants[9])*states[8]/(computed_constants[10]*pow(algebraic_variables[8], 2.0))+(1.0+states[2]/computed_constants[11]+states[1]/computed_constants[12])*states[10]/(computed_constants[13]*pow(algebraic_variables[13], 2.0))+(1.0+states[2]/computed_constants[5]+states[1]/computed_constants[6])*states[11]/(computed_constants[7]*pow(algebraic_variables[17], 2.0))+(1.0+states[2]/computed_constants[8]+states[1]/computed_constants[9])*states[12]/(computed_constants[10]*pow(algebraic_variables[21], 2.0))+(1.0+states[2]/computed_constants[20]+states[1]/computed_constants[21])*states[13]/(computed_constants[22]*pow(algebraic_variables[25], 2.0))+(1.0+states[2]/constants[110]+states[1]/constants[111])*states[18]/(constants[112]*pow(computed_constants[47], 2.0))+(1.0+states[2]/constants[107]+states[1]/constants[108])*algebraic_variables[76]/(constants[109]*pow(computed_constants[46], 2.0))+(1.0+states[2]/constants[113]+states[1]/constants[114])*states[28]/(constants[115]*pow(computed_constants[48], 2.0))+(1.0+states[2]/constants[116]+states[1]/constants[117])*algebraic_variables[97]/(constants[118]*pow(computed_constants[49], 2.0))+(1.0+states[2]/constants[98]+states[1]/computed_constants[39])*states[20]/(constants[99]*pow(algebraic_variables[61], 2.0))+(1.0+states[2]/constants[89]+states[1]/computed_constants[24])*states[23]/(constants[90]*pow(algebraic_variables[33], 2.0))+(1.0+states[2]/constants[119]+states[1]/constants[120])*states[17]/(constants[121]*pow(computed_constants[50], 2.0))+(1.0+states[2]/computed_constants[25]+states[1]/computed_constants[26])*states[15]/(computed_constants[27]*pow(algebraic_variables[36], 2.0))+(1.0+states[2]/computed_constants[28]+states[1]/computed_constants[29])*states[24]/(constants[91]*pow(algebraic_variables[43], 2.0))+(1.0+states[2]/constants[122]+states[1]/constants[123])*states[25]/(constants[124]*pow(computed_constants[51], 2.0))+(1.0+states[2]/computed_constants[30]+states[1]/constants[92])*states[22]/(constants[93]*pow(algebraic_variables[46], 2.0))+(1.0+states[2]/computed_constants[23]+states[1]/constants[87])*states[19]/(constants[88]*pow(algebraic_variables[30], 2.0))+(1.0+states[2]/computed_constants[31]+states[1]/computed_constants[32])*states[26]/(computed_constants[33]*pow(algebraic_variables[49], 2.0))+(1.0+states[2]/computed_constants[34]+states[1]/constants[94])*states[27]/(constants[95]*pow(algebraic_variables[52], 2.0))+(1.0+states[2]/computed_constants[35]+states[1]/computed_constants[36])*states[29]/(computed_constants[37]*pow(algebraic_variables[55], 2.0))+(1.0+states[2]/computed_constants[41]+states[1]/computed_constants[42])*states[30]/(constants[102]*pow(algebraic_variables[67], 2.0))+(1.0+states[2]/computed_constants[43]+states[1]/computed_constants[44])*states[31]/(constants[103]*pow(algebraic_variables[70], 2.0))+(1.0+states[2]/constants[140]+states[1]/constants[141])*states[0]/(constants[142]*pow(computed_constants[57], 2.0))+(1.0+states[2]/constants[137]+states[1]/constants[138])*states[1]/(constants[139]*pow(computed_constants[56], 2.0))+(1.0+states[2]/constants[125]+states[1]/constants[126])*states[56]/(constants[127]*pow(computed_constants[52], 2.0))+(1.0+states[2]/constants[128]+states[1]/constants[129])*computed_constants[103]/(constants[130]*pow(computed_constants[53], 2.0))+(1.0+states[2]/constants[131]+states[1]/constants[132])*computed_constants[104]/(constants[133]*pow(computed_constants[54], 2.0))+(1.0+states[2]/computed_constants[38]+states[1]/constants[96])*states[21]/(constants[97]*pow(algebraic_variables[58], 2.0))
    algebraic_variables[205] = (-algebraic_variables[77]+2.0*algebraic_variables[81]-algebraic_variables[90]+algebraic_variables[93]+algebraic_variables[106]+algebraic_variables[117]+algebraic_variables[118]+algebraic_variables[119]-algebraic_variables[123]-5.0*algebraic_variables[140]-2.0*algebraic_variables[146]-4.0*algebraic_variables[150]+(constants[7]-1.0)*algebraic_variables[153]+2.0*algebraic_variables[155]+algebraic_variables[156]-algebraic_variables[157])/constants[3]
    algebraic_variables[206] = algebraic_variables[157]/constants[3]
    algebraic_variables[198] = -(states[2]*computed_constants[105]/(constants[134]*computed_constants[55])+states[2]*algebraic_variables[171]/(computed_constants[5]*algebraic_variables[0])+states[2]*algebraic_variables[172]/(computed_constants[8]*algebraic_variables[8])+states[2]*constants[262]/(computed_constants[11]*algebraic_variables[13])+states[2]*algebraic_variables[173]/(computed_constants[5]*algebraic_variables[17])+states[2]*algebraic_variables[174]/(computed_constants[8]*algebraic_variables[21])+states[2]*algebraic_variables[175]/(computed_constants[20]*algebraic_variables[25])+states[2]*algebraic_variables[167]/(constants[110]*computed_constants[47])+states[2]*algebraic_variables[168]/(constants[107]*computed_constants[46])+states[2]*algebraic_variables[169]/(constants[113]*computed_constants[48])+states[2]*algebraic_variables[170]/(constants[116]*computed_constants[49])+states[2]*algebraic_variables[176]/(constants[98]*algebraic_variables[61])+states[2]*algebraic_variables[186]/(constants[89]*algebraic_variables[33])+states[2]*algebraic_variables[177]/(constants[119]*computed_constants[50])+states[2]*algebraic_variables[178]/(computed_constants[25]*algebraic_variables[36])+states[2]*algebraic_variables[179]/(computed_constants[28]*algebraic_variables[43])+states[2]*algebraic_variables[180]/(constants[122]*computed_constants[51])+states[2]*algebraic_variables[181]/(computed_constants[30]*algebraic_variables[46])+states[2]*algebraic_variables[182]/(computed_constants[23]*algebraic_variables[30])+states[2]*algebraic_variables[183]/(computed_constants[31]*algebraic_variables[49])+states[2]*algebraic_variables[184]/(computed_constants[34]*algebraic_variables[52])+states[2]*algebraic_variables[185]/(computed_constants[35]*algebraic_variables[55])+states[2]*algebraic_variables[187]/(computed_constants[41]*algebraic_variables[67])+states[2]*algebraic_variables[188]/(computed_constants[43]*algebraic_variables[70])+states[2]*computed_constants[107]/(constants[140]*computed_constants[57])+states[2]*computed_constants[106]/(constants[137]*computed_constants[56])+states[2]*constants[263]/(constants[125]*computed_constants[52])+states[2]*constants[270]/(constants[128]*computed_constants[53])+states[2]*constants[269]/(constants[131]*computed_constants[54])+states[2]*constants[264]/(computed_constants[38]*algebraic_variables[58]))+algebraic_variables[205]
    algebraic_variables[195] = -(states[1]*computed_constants[105]/(constants[135]*computed_constants[55])+states[1]*algebraic_variables[171]/(computed_constants[6]*algebraic_variables[0])+states[1]*algebraic_variables[172]/(computed_constants[9]*algebraic_variables[8])+states[1]*constants[262]/(computed_constants[12]*algebraic_variables[13])+states[1]*algebraic_variables[173]/(computed_constants[6]*algebraic_variables[17])+states[1]*algebraic_variables[174]/(computed_constants[9]*algebraic_variables[21])+states[1]*algebraic_variables[175]/(computed_constants[21]*algebraic_variables[25])+states[1]*algebraic_variables[167]/(constants[111]*computed_constants[47])+states[1]*algebraic_variables[168]/(constants[108]*computed_constants[46])+states[1]*algebraic_variables[169]/(constants[114]*computed_constants[48])+states[1]*algebraic_variables[170]/(constants[117]*computed_constants[49])+states[1]*algebraic_variables[176]/(computed_constants[39]*algebraic_variables[61])+states[1]*algebraic_variables[186]/(computed_constants[24]*algebraic_variables[33])+states[1]*algebraic_variables[177]/(constants[120]*computed_constants[50])+states[1]*algebraic_variables[178]/(computed_constants[26]*algebraic_variables[36])+states[1]*algebraic_variables[179]/(computed_constants[29]*algebraic_variables[43])+states[1]*algebraic_variables[180]/(constants[123]*computed_constants[51])+states[1]*algebraic_variables[181]/(constants[92]*algebraic_variables[46])+states[1]*algebraic_variables[182]/(constants[87]*algebraic_variables[30])+states[1]*algebraic_variables[183]/(computed_constants[32]*algebraic_variables[49])+states[1]*algebraic_variables[184]/(constants[94]*algebraic_variables[52])+states[1]*algebraic_variables[185]/(computed_constants[36]*algebraic_variables[55])+states[1]*algebraic_variables[187]/(computed_constants[42]*algebraic_variables[67])+states[1]*algebraic_variables[188]/(computed_constants[44]*algebraic_variables[70])+states[1]*computed_constants[107]/(constants[141]*computed_constants[57])+states[1]*computed_constants[106]/(constants[138]*computed_constants[56])+states[1]*constants[263]/(constants[126]*computed_constants[52])+states[1]*constants[270]/(constants[129]*computed_constants[53])+states[1]*constants[269]/(constants[132]*computed_constants[54])+states[1]*constants[264]/(constants[96]*algebraic_variables[58]))+computed_constants[108]
    algebraic_variables[190] = -(states[0]*computed_constants[105]/(constants[136]*computed_constants[55])+states[0]*algebraic_variables[171]/(computed_constants[7]*algebraic_variables[0])+states[0]*algebraic_variables[172]/(computed_constants[10]*algebraic_variables[8])+states[0]*constants[262]/(computed_constants[13]*algebraic_variables[13])+states[0]*algebraic_variables[173]/(computed_constants[7]*algebraic_variables[17])+states[0]*algebraic_variables[174]/(computed_constants[10]*algebraic_variables[21])+states[0]*algebraic_variables[175]/(computed_constants[22]*algebraic_variables[25])+states[0]*algebraic_variables[167]/(constants[112]*computed_constants[47])+states[0]*algebraic_variables[168]/(constants[109]*computed_constants[46])+states[0]*algebraic_variables[169]/(constants[115]*computed_constants[48])+states[0]*algebraic_variables[170]/(constants[118]*computed_constants[49])+states[0]*algebraic_variables[176]/(constants[99]*algebraic_variables[61])+states[0]*algebraic_variables[186]/(constants[90]*algebraic_variables[33])+states[0]*algebraic_variables[177]/(constants[121]*computed_constants[50])+states[0]*algebraic_variables[178]/(computed_constants[27]*algebraic_variables[36])+states[0]*algebraic_variables[179]/(constants[91]*algebraic_variables[43])+states[0]*algebraic_variables[180]/(constants[124]*computed_constants[51])+states[0]*algebraic_variables[181]/(constants[93]*algebraic_variables[46])+states[0]*algebraic_variables[182]/(constants[88]*algebraic_variables[30])+states[0]*algebraic_variables[183]/(computed_constants[33]*algebraic_variables[49])+states[0]*algebraic_variables[184]/(constants[95]*algebraic_variables[52])+states[0]*algebraic_variables[185]/(computed_constants[37]*algebraic_variables[55])+states[0]*algebraic_variables[187]/(constants[102]*algebraic_variables[67])+states[0]*algebraic_variables[188]/(constants[103]*algebraic_variables[70])+states[0]*computed_constants[107]/(constants[142]*computed_constants[57])+states[0]*computed_constants[106]/(constants[139]*computed_constants[56])+states[0]*constants[263]/(constants[127]*computed_constants[52])+states[0]*constants[270]/(constants[130]*computed_constants[53])+states[0]*constants[269]/(constants[133]*computed_constants[54])+states[0]*constants[264]/(constants[97]*algebraic_variables[58]))+algebraic_variables[206]
    algebraic_variables[200] = 1.0+algebraic_variables[202]+constants[272]/(constants[271]*pow(1.0+states[2]/constants[271], 2.0))
    algebraic_variables[194] = 1.0+algebraic_variables[203]
    algebraic_variables[197] = 1.0+algebraic_variables[204]
    algebraic_variables[189] = algebraic_variables[200]*algebraic_variables[196]*algebraic_variables[191]+algebraic_variables[197]*algebraic_variables[192]*algebraic_variables[199]+algebraic_variables[194]*algebraic_variables[193]*algebraic_variables[201]-algebraic_variables[194]*algebraic_variables[197]*algebraic_variables[200]-algebraic_variables[193]*algebraic_variables[196]*algebraic_variables[199]-algebraic_variables[192]*algebraic_variables[191]*algebraic_variables[201]
