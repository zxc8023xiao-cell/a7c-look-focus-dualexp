/* BirdEyeA7C SMOD v2: persistent SD-card bird-eye model selector for ILCE-7C FW2.00.
 *
 * Auto-on. Mods -> 鸟眼模型 -> 识别模型: choose one of the 95-op 0x0E birds
 * (v5 graded-fallback default, v4 priority, v3, v2, C1) or the stock factory model. The mod:
 *   1. mounts a private 4MB tmpfs at /tmp_bt/birdmnt
 *   2. reads the selected .bin from SD via Sony Fsys (B:/BirdEye/*.bin)
 *   3. writes it to /tmp_bt/birdmnt/sa_aed.bin, bind-mounts it over /usr/sabin/sa_aed.bin
 *   4. rewrites the already-mapped UI string "动物" -> "鸟类" in this process's
 *      string-table mapping (and back for the stock model) through /proc/self/mem.
 *   5. stock selection simply removes the bind, exposing the untouched ROM file.
 * Nothing is written to flash here. Power cycle restores stock model + label.
 */
#include "mod_rt.h"

typedef unsigned char u8;
typedef unsigned int  u32;

#define MODEL_BYTES 1075588u
#define BIRD_TMPDIR "/tmp_bt/birdmnt"
#define BIRD_TMPBIN "/tmp_bt/birdmnt/sa_aed.bin"
#define BIRD_SA     "/usr/sabin/sa_aed.bin"
#define BIRD_STROFF 86460u
#define BIRD_SELMAX 5u   /* stock factory option index; 0..4 are SD models (v5,v4,v3,v2,c1) */

#define NR_lseek_sys  19
#define NR_mount_sys  21
#define NR_mkdir_sys  39
#define NR_umount2_sys 52
#define NR_chmod_sys  15
#define NR_chown_sys  182
#define MS_BIND_     4096
#define MNT_DETACH_  2
#define PROT_RWX_    7

/* Must be first in BSS: SMOD core writes the submenu selected indices here. */
__attribute__((section(".bss.zvccfg"), used)) static uint8_t bird_sel[8];

/* Writable state in the RWX code mapping (keep normal .bss empty). */
struct bird_ctx {
    u32 str_base;
    u32 tmpfs_ready;
    u32 last_sel;
    u32 fs_ready;
};
static struct bird_ctx bctx __attribute__((section(".text.mrdata")));

static inline long bird_sc5(long n, long a, long b, long c, long d, long e)
{
    register long r7 __asm__("r7") = n;
    register long r0 __asm__("r0") = a;
    register long r1 __asm__("r1") = b;
    register long r2 __asm__("r2") = c;
    register long r3 __asm__("r3") = d;
    register long r4 __asm__("r4") = e;
    __asm__ volatile("svc 0" : "+r"(r0)
                     : "r"(r7), "r"(r1), "r"(r2), "r"(r3), "r"(r4)
                     : "memory", "cc");
    return r0;
}

static int bird_get_strbase(void)
{
    char buf[1024];
    char line[256];
    u32 len = 0;
    long fd, got;
    if (bctx.str_base) return 1;
    fd = mr_sc3(MR_NR_open, (long)"/proc/self/maps", 0, 0);
    if (mr_err(fd)) return 0;
    while ((got = mr_sc3(MR_NR_read, fd, (long)buf, (long)sizeof buf)) > 0) {
        long k;
        for (k = 0; k < got; k++) {
            if (buf[k] != '\n') {
                if (len + 1u < sizeof line) line[len++] = buf[k];
                continue;
            }
            line[len] = 0;
            {
                u32 i = 0;
                u32 lo = mr_hexval(line, &i);
                int is_ours = 0;
                u32 j;
                for (j = 0; line[j]; j++) {
                    if (line[j] == '/' && mr_streq(line + j + 1, "string_simplifiedchinese_f.uxc"))
                        is_ours = 1;
                }
                if (is_ours && !bctx.str_base && lo) {
                    bctx.str_base = lo;
                    break;
                }
            }
            len = 0;
        }
        if (bctx.str_base) break;
    }
    (void)mr_sc3(MR_NR_close, fd, 0, 0);
    return bctx.str_base != 0;
}

static int bird_set_label(int bird)
{
    u8 oldb[6];
    u8 newb[6];
    long fd, n;
    u32 addr;
    if (!bird_get_strbase()) { mr_log("bird-nostr", 1); return 0; }
    addr = bctx.str_base + BIRD_STROFF;
    fd = mr_sc3(MR_NR_open, (long)"/proc/self/mem", 2, 0);
    if (mr_err(fd)) { mr_log("bird-memopen", (u32)-fd); return 0; }
    if (mr_sc3(NR_lseek_sys, fd, (long)addr, 0) != (long)addr) {
        mr_log("bird-memseek", (u32)addr);
        mr_sc3(MR_NR_close, fd, 0, 0);
        return 0;
    }
    n = mr_sc3(MR_NR_read, fd, (long)oldb, 6);
    if (n != 6) { mr_log("bird-memread", (u32)n); mr_sc3(MR_NR_close, fd, 0, 0); return 0; }
    if (bird) {
        newb[0] = 0xe9; newb[1] = 0xb8; newb[2] = 0x9f;
        newb[3] = 0xe7; newb[4] = 0xb1; newb[5] = 0xbb; /* 鸟类 */
    } else {
        newb[0] = 0xe5; newb[1] = 0x8a; newb[2] = 0xa8;
        newb[3] = 0xe7; newb[4] = 0x89; newb[5] = 0xa9; /* 动物 */
    }
    if (mr_sc3(NR_lseek_sys, fd, (long)addr, 0) != (long)addr) {
        mr_sc3(MR_NR_close, fd, 0, 0); return 0;
    }
    n = mr_sc3(MR_NR_write, fd, (long)newb, 6);
    mr_sc3(MR_NR_close, fd, 0, 0);
    if (n != 6) { mr_log("bird-memwrite", (u32)n); return 0; }
    mr_log("bird-label", (u32)bird);
    return 1;
}

static int bird_ensure_tmpfs(void)
{
    long rc;
    if (bctx.tmpfs_ready) return 1;
    rc = mr_sc3(NR_mkdir_sys, (long)BIRD_TMPDIR, 0777, 0);
    if (mr_err(rc) && rc != -17) { mr_log("bird-mkdir", (u32)rc); return 0; }
    /* tmpfs mount: source, target, fstype, flags, data */
    rc = bird_sc5(NR_mount_sys, (long)"tmpfs", (long)BIRD_TMPDIR, (long)"tmpfs", 0,
                  (long)"size=4m");
    if (rc != 0 && rc != -16) { mr_log("bird-tmpfsmount", (u32)rc); return 0; }
    bctx.tmpfs_ready = 1;
    mr_log("bird-tmpfs-ok", (u32)rc);
    return 1;
}

typedef int (*bird_fopen_fn)(const char *, u32 *, u32);
typedef int (*bird_fread_fn)(u32, void *, u32);
typedef int (*bird_fclose_fn)(u32);

static const char *bird_model_path(u32 sel)
{
    switch (sel) {
    case 0: return "B:/BirdEye/v5.bin";
    case 1: return "B:/BirdEye/v4.bin";
    case 2: return "B:/BirdEye/v3.bin";
    case 3: return "B:/BirdEye/v2.bin";
    case 4: return "B:/BirdEye/c1.bin";
    default: return "B:/BirdEye/v5.bin";
    }
}

static int bird_write_from_sd(u32 sel)
{
    bird_fopen_fn fo;
    bird_fread_fn fr;
    bird_fclose_fn fc;
    const char *path = bird_model_path(sel);
    u32 h = 0, total = 0;
    long out, w;
    int rc;
    char b[4096];
    u8 *xp;
    if (!mr_init()) { mr_log("bird-mrinitfail", 1); return 1; }
    if (!bctx.fs_ready) {
        fo = (bird_fopen_fn)mr_sym("Fsys_Open");
        fr = (bird_fread_fn)mr_sym("Fsys_Read");
        fc = (bird_fclose_fn)mr_sym("Fsys_Close");
    } else {
        fo = (bird_fopen_fn)mr_sym("Fsys_Open");
        fr = (bird_fread_fn)mr_sym("Fsys_Read");
        fc = (bird_fclose_fn)mr_sym("Fsys_Close");
    }
    if (!fo || !fr || !fc) { mr_log("bird-nofsys", 1); return 2; }
    rc = fo(path, &h, 1);
    mr_log("bird-openrc", (u32)rc);
    if (rc != 0 || !h) return 3;
    out = mr_sc3(MR_NR_open, (long)BIRD_TMPBIN, 0x241, 0644);
    if (mr_err(out)) { mr_log("bird-tmpopen", (u32)-out); (void)fc(h); return 4; }
    while (total < MODEL_BYTES) {
        int want = (int)(MODEL_BYTES - total);
        int n;
        if (want > (int)sizeof b) want = (int)sizeof b;
        n = fr(h, b, (u32)want);
        if (n <= 0) { mr_log("bird-readfail", (u32)n); break; }
        xp = (u8 *)b;
        w = 0;
        while (w < n) {
            long z = mr_sc3(MR_NR_write, out, (long)(xp + w), (long)(n - w));
            if (z <= 0) { mr_log("bird-writefail", (u32)z); break; }
            w += z;
        }
        if (w < n) break;
        total += (u32)n;
    }
    (void)fc(h);
    (void)mr_sc3(MR_NR_close, out, 0, 0);
    mr_log("bird-readtotal", total);
    if (total != MODEL_BYTES) return 5;
    (void)mr_sc3(NR_chmod_sys, (long)BIRD_TMPBIN, 0644, 0);
    (void)mr_sc3(NR_chown_sys, (long)BIRD_TMPBIN, 57285, 1000);
    mr_log("bird-file-ready", (u32)sel);
    return 0;
}

static void bird_apply(u32 sel)
{
    long u, m;
    int rc;
    if (sel > BIRD_SELMAX) sel = 0;
    if (sel == BIRD_SELMAX) {
        /* stock factory model: no proprietary copy is distributed; un-bind and
         * let the untouched ROM /usr/sabin/sa_aed.bin become visible again. */
        u = mr_sc3(NR_umount2_sys, (long)BIRD_SA, MNT_DETACH_, 0);
        mr_log("bird-stockum", (u32)u);
        (void)bird_set_label(0);
        bctx.last_sel = sel;
        mr_log("bird-applied", sel);
        return;
    }
    if (!bird_ensure_tmpfs()) return;
    /* Remove an old bind first. MNT_DETACH; no mount is EINVAL/EINVAL-like. */
    u = mr_sc3(NR_umount2_sys, (long)BIRD_SA, MNT_DETACH_, 0);
    mr_log("bird-umount", (u32)u);
    rc = bird_write_from_sd(sel);
    if (rc != 0) {
        mr_log("bird-abort", (u32)rc);
        (void)bird_set_label(0);
        bctx.last_sel = 0xffffffffu;
        return;
    }
    m = bird_sc5(NR_mount_sys, (long)BIRD_TMPBIN, (long)BIRD_SA, 0, MS_BIND_, 0);
    mr_log("bird-bindmount", (u32)m);
    if (m != 0) {
        bctx.last_sel = 0xffffffffu;
        return;
    }
    (void)bird_set_label(sel != BIRD_SELMAX);
    bctx.last_sel = sel;
    mr_log("bird-applied", sel);
}

__attribute__((section(".text.arri_life"), used)) void bird_life(int on)
{
    u32 sel;
    if (!on) {
        long u;
        mr_log("bird-off", 1);
        u = mr_sc3(NR_umount2_sys, (long)BIRD_SA, MNT_DETACH_, 0);
        mr_log("bird-offum", (u32)u);
        (void)bird_set_label(0);
        bctx.last_sel = 0xffffffffu;
        return;
    }
    if (!mr_init()) { mr_log("bird-initfail", 1); return; }
    sel = bird_sel[0];
    if (sel > BIRD_SELMAX) sel = 0;
    mr_log("bird-on-sel", sel);
    if (bctx.last_sel == sel) return;
    bird_apply(sel);
}

__attribute__((used)) void bird_cfg(int reason)
{
    u32 sel;
    if (reason != 2) return;
    if (!mr_init()) { mr_log("bird-cfgfail", 1); return; }
    sel = bird_sel[0];
    if (sel > BIRD_SELMAX) sel = 0;
    if (bctx.last_sel == sel) return;
    mr_log("bird-cfg-sel", sel);
    bird_apply(sel);
}
