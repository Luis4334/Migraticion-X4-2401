"""
Orinoco SoftPLC — Configuración y Constantes
Migrado de: F_Consta.LSF + F_Instal.LSF
"""

# ─── Constantes Generales ────────────────────────────────────────────────────
D_VOX_ANALIZER = -1071649436
R_PI = 3.141592654
R_SG_GAS = 0.86
R_D_W_REF = 0.9990121
R_MAX_MIN_TRANSBAJA = 10.0
R_T_DIL_C = 32.0
R_T1 = 30.0
R_T2 = 40.0
R_V1 = 100.0
R_V2 = 70.0
R_K1_PTOI = 1.0
R_K2_PTOI = 0.02
R_K4_PTOI = 0.08
R_PTOI_DS = 30.0

# ─── Constantes de Alarmas (retardo en segundos) ─────────────────────────────
ALARM_TIMES = {
    'DP_01': 2.0, 'FT_01': 2.0, 'FT_02': 2.0, 'FT_03': 2.0,
    'FT_04': 2.0, 'FT_05': 2.0, 'GVF': 2.0, 'LIT': 2.0,
    'PT_01': 2.0, 'PT_02': 2.0, 'TIT_01': 2.0, 'TIT_02': 2.0,
    'VIT': 2.0, 'WC': 2.0,
}

# ─── Escalamientos Analógicos ────────────────────────────────────────────────
# Formato: (RawMin, RawMax, EUMin, EUMax)
SCALE_LCV_03 = (0.0, 100.0, 32767.0, 6553.0)   # Válvula Líquido (invertida)
SCALE_PCV_03 = (0.0, 100.0, 6553.0, 32767.0)    # Válvula Gas
SCALE_GVF    = (6553.0, 32767.0, 0.0, 100.0)
SCALE_VIT    = (6553.0, 32767.0, 50.0, 25000.0)
SCALE_VORTEX_P = (6553.0, 32767.0, 0.0, 360.0)

# ─── Limitadores HLL ─────────────────────────────────────────────────────────
HLL_LIMITS = {
    'HLL_01_cd': (0.0, 32767.0), 'HLL_02_cd': (0.0, 32767.0),
    'HLL_03_cd': (0.0, 32767.0), 'HLL_06_cd': (0.0, 32767.0),
    'HLL_07_cd': (0.0, 32767.0), 'HLL_12_cd': (0.0, 10000000.0),
    'HLL_13_cd': (0.0, 32767.0), 'HLL_15_mp': (0.0, 10000.0),
    'HLL_18_mp': (0.0, 1000.0),
}

# ─── PID Defaults ────────────────────────────────────────────────────────────
LEVEL_PID_CV_OVERRIDE = 50.0
PRESS_PID_CV_OVERRIDE = 50.0

# ─── Rutas de archivos (originales ISaGRAF, adaptadas a OS) ─────────────────
LOGGER_PATH = "logs/logger/"
PBA_POZO_PATH = "logs/pba_pozo/"
LIST_COMBO_BOX_PATH = "logs/list_cb/"
FILE_EXT_CSV = ".csv"
FILE_EXT_TXT = ".txt"

# ─── Scan Engine ─────────────────────────────────────────────────────────────
SCAN_CYCLE_TARGET_MS = 100   # Objetivo de 100ms por scan (10 Hz)
CYCLE_1_MAX_MS = 1000        # Ciclo 1: cada 1 segundo
CYCLE_2_MAX_MS = 5000        # Ciclo 2: cada 5 segundos
CYCLE_3_MAX_MS = 10000       # Ciclo 3: cada 10 segundos

# ─── Fallas de presión (umbrales de seguridad) ───────────────────────────────
R_FALLA_PRESION_GAS = 500.0
R_FALLA_PRESION_CRUDO = 500.0
