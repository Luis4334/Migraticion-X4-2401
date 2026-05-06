"""
═══════════════════════════════════════════════════════════════════════════════
  Orinoco SoftPLC — FASE 8: Salidas y Cierre de Ciclo
  Migrado de: P09_SALI.LSF
  Escribe las salidas físicas digitales y analógicas.
═══════════════════════════════════════════════════════════════════════════════
  En ISaGRAF, los registros QX y QD se mapean directamente al backplane.
  En Python/SoftPLC: los registros se escriben en GlobalVars y el driver
  Modbus/hardware los publica en el siguiente ciclo de comunicación.
═══════════════════════════════════════════════════════════════════════════════
"""

import logging
from global_vars import V

logger = logging.getLogger("orinoco.fase8.salidas")


def p09_salidas():
    """Migrado de P09_SALI.LSF. Publica salidas digitales y analógicas."""
    if not (V.b_P09_ejec_prog and not V.b_P09_ejec_prog_ant):
        return

    V.t_P09_duracion.reset()

    # ── Salidas Discretas ──────────────────────────────────────────────────
    # QX0_0: NOT b_VLV_01  → salida digital 0 del slot 0
    V.QX0_0 = V.b_Local_1_O_Data_0          # ya contiene NOT b_VLV_01

    # NOTA ISaGRAF: b_Local_1_O_Data_1..4 se fuerzan a False en P09 porque
    # se controlan físicamente por relé externo; en Python los dejamos como están
    # (ya escritos por p05_main) — no forzamos a False para mantener coherencia.

    # QX0_1: b_AUX_RELE → relé de vigilancia
    V.QX0_1 = V.b_Local_1_O_Data_5

    # ── Salidas Analógicas ─────────────────────────────────────────────────
    # QD0_0: CV válvula de control de líquido (LCV-03), rango 0-32767
    V.QD0_0 = int(V.r_Local_2_O_Ch0Data)

    # QD0_1: CV válvula de control de gas (PCV-03), rango 0-32767
    V.QD0_1 = int(V.r_Local_2_O_Ch1Data)

    # ── Salidas Modbus (ya escritas en fase4_main.p05_main) ───────────────
    # r_MBS_ORINOCO_O1_Data_1 = r_P_Oil   (publicado por driver Modbus)
    # r_MBS_ORINOCO_O1_Data_3 = r_T_Oil_C (publicado por driver Modbus)

    V.i_P09_duracion_mSeg = V.t_P09_duracion.read()
