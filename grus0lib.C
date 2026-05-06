#include <tasy0def.h>


extern UFP uspdef_i_reset (char *name);
extern UFP uspdef_eep_b_r (char *name);
extern UFP uspdef_r_mb_adr (char *name);
extern UFP uspdef_retain_b (char *name);
extern UFP uspdef_retain_n (char *name);
extern UFP uspdef_retain_f (char *name);
extern UFP uspdef_int_real (char *name);
extern UFP uspdef_real_int (char *name);
extern UFP uspdef_wd_long (char *name);
extern UFP uspdef_f_creat (char *name);
extern UFP uspdef_f_end (char *name);
extern UFP uspdef_f_writ_s (char *name);
extern UFP uspdef_comready (char *name);
extern UFP uspdef_comary_w (char *name);
extern UFP uspdef_comary_r (char *name);
extern UFP uspdef_plc_mode (char *name);
extern UFP uspdef_s_mb_adr (char *name);
extern UFP uspdef_f_writ_f (char *name);
extern UFP uspdef_f_read_f (char *name);

UFP_LIST USPDEF[] = {
   uspdef_i_reset,
   uspdef_eep_b_r,
   uspdef_r_mb_adr,
   uspdef_retain_b,
   uspdef_retain_n,
   uspdef_retain_f,
   uspdef_int_real,
   uspdef_real_int,
   uspdef_wd_long,
   uspdef_f_creat,
   uspdef_f_end,
   uspdef_f_writ_s,
   uspdef_comready,
   uspdef_comary_w,
   uspdef_comary_r,
   uspdef_plc_mode,
   uspdef_s_mb_adr,
   uspdef_f_writ_f,
   uspdef_f_read_f,
NULL };
