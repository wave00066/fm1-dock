#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""modules/hyp/hyp/ from HYP-1's own tree (github.com/RustyPawz/fm1-HYP1, RedtailWorks; a fork of AMB-1): its app
(app/: the project, the UI with its runner, its platform interface plat.h), its engine (dsp/: the pad, the drone, the
303 line, the grain, the drums and their patterns, the tape echo and the plate) and its drawing (gfx.c) unchanged, and
its fonts (felucca_font.h, made by HYP-1's tools/gen_font.py: Pillow with libraqm). One change for a module's RAM: the
.pool section (the firmware's second RAM region) is gone, a module's RAM is one region the host clears; two more make
the engine fit it (below). The platform under it is fm1-dock's: hyp_platform.inc. As modules/dub/take.py. Run it again on a new HYP-1:
    modules/hyp/take.py ~/src/fm1-HYP1 [FONT_H]        (HYP-1 1.5.0, 824316e)
FONT_H: gen_font.py's output made elsewhere when this Python's Pillow has no libraqm."""
import shutil
import subprocess
import sys
from pathlib import Path

src = Path(sys.argv[1])
fw = src / "firmware/src"
out = Path(__file__).resolve().parent / "hyp"
for d in ["app", "dsp"]:
    (out / d).mkdir(parents=True, exist_ok=True)
for f in ["app/app.h", "app/plat.h", "app/project.c", "app/runner.c", "app/ui.c", "dsp/amb.c", "dsp/amb.h",
          "dsp/fastmath.h", "dsp/pats.h", "gfx.c"]:
    shutil.copy(fw / f, out / f)
for f, to in [("LICENSE", "LICENSE"), ("LICENSING.md", "LICENSING.md"),
              ("assets/fonts/ChakraPetch-OFL.txt", "ChakraPetch-OFL.txt"),
              ("assets/fonts/Barlow-OFL.txt", "Barlow-OFL.txt"),
              ("assets/fonts/Terminus-LICENSE.txt", "Terminus-LICENSE.txt")]:
    shutil.copy(src / f, out / to)
if len(sys.argv) > 2:
    shutil.copy(sys.argv[2], out / "felucca_font.h")
else:
    subprocess.run([sys.executable, str(src / "tools/gen_font.py"), str(out / "felucca_font.h")], check=True)


def sub(name, old, new):
    t = (out / name).read_text()
    assert t.count(old) == 1, (name, old, t.count(old))
    (out / name).write_text(t.replace(old, new))


POOL = '__attribute__((section(".pool")))'
sub("app/plat.h", "#define EN_POOL " + POOL, "#define EN_POOL                        /* fm1-dock: one RAM region (take.py) */")
sub("dsp/amb.c", "#define EN_POOL " + POOL, "#define EN_POOL                        /* fm1-dock: one RAM region (take.py) */")
sub("gfx.c", "static uint16_t cv_px[CV_MAX] " + POOL + ";", "static uint16_t cv_px[CV_MAX];   /* fm1-dock: one RAM region (take.py) */")
# two things for a module's 272 KiB of RAM (HYP-1 on its own firmware has a 336 KiB pool beside its 96): the plate's
# delay lines in 16 bits (PL_Q: a float's 4 bytes to 2, as its tape keeps its samples; modules/amb/take.py's and
# modules/dub/take.py's change, the same plate), and the performance FX's ring settable (RB_N: 0.95 s on HYP-1; a
# loop too long for the ring already takes the next shorter length, so with a shorter ring beat repeat's longest
# loop is a quarter note where it was a half, and reverse plays back half a second)
sub("dsp/amb.c", "#define RB_N 21000\n",
    "#ifndef RB_N                                     /* fm1-dock: settable (take.py) */\n#define RB_N 21000\n#endif\n")
sub("dsp/amb.c", """static float pl_buf[DL_TOTAL] EN_POOL;
typedef struct {
    float *b;
    int n, i;
} dl_t;""", """#ifdef PL_Q                                       /* fm1-dock: the delay lines in 16 bits, PL_Q a unit (take.py) */
typedef int16_t pl_t;
static inline float pl_ld(pl_t v) { return (float)v * (1.0f / (float)PL_Q); }
static inline pl_t pl_st(float x)
{
    x *= (float)PL_Q;
    return (pl_t)(x > 32767.0f ? 32767.0f : x < -32767.0f ? -32767.0f : x + (x < 0.0f ? -0.5f : 0.5f));
}
#else
typedef float pl_t;
#define pl_ld(v) (v)
#define pl_st(x) (x)
#endif
static pl_t pl_buf[DL_TOTAL] EN_POOL;
typedef struct {
    pl_t *b;
    int n, i;
} dl_t;""")
sub("dsp/amb.c", """    return d->b[j < 0 ? j + d->n : j];
}""", """    return pl_ld(d->b[j < 0 ? j + d->n : j]);
}""")
sub("dsp/amb.c", """    d->b[d->i] = x;
    if (++d->i >= d->n)""", """    d->b[d->i] = pl_st(x);
    if (++d->i >= d->n)""")
sub("dsp/amb.c", """    float *p = pl_buf;
    int k, i;""", """    pl_t *p = pl_buf;
    int k, i;""")
sub("dsp/amb.c", """        pl_buf[i] = 0.0f;""", """        pl_buf[i] = 0;""")
import stems                                    # the USB stems (stems.py): the engine hands its dry layers over
stems.apply(out)
for f in out.rglob("*.[ch]"):
    assert POOL not in f.read_text(), f
print("hyp/: taken from", src)
