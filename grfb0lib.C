#include <tasy0def.h>

extern ABP fbldef_sysdat_r (char *name, IBP *init, RBP *read);
extern ABP fbldef_systim_r (char *name, IBP *init, RBP *read);
extern ABP fbldef_get_sn (char *name, IBP *init, RBP *read);
extern ABP fbldef_get_ver (char *name, IBP *init, RBP *read);
extern ABP fbldef_pid_al (char *name, IBP *init, RBP *read);
extern ABP fbldef_wd_bit (char *name, IBP *init, RBP *read);
extern ABP fbldef_mbus_r1 (char *name, IBP *init, RBP *read);
extern ABP fbldef_long_wd (char *name, IBP *init, RBP *read);
extern ABP fbldef_mbus_n_w (char *name, IBP *init, RBP *read);
extern ABP fbldef_mbus_ar (char *name, IBP *init, RBP *read);
extern ABP fbldef_mbus24r1 (char *name, IBP *init, RBP *read);
extern ABP fbldef_mbus_xr1 (char *name, IBP *init, RBP *read);

FBL_LIST FBLDEF[] = {
   fbldef_sysdat_r,
   fbldef_systim_r,
   fbldef_get_sn,
   fbldef_get_ver,
   fbldef_pid_al,
   fbldef_wd_bit,
   fbldef_mbus_r1,
   fbldef_long_wd,
   fbldef_mbus_n_w,
   fbldef_mbus_ar,
   fbldef_mbus24r1,
   fbldef_mbus_xr1,
NULL };
