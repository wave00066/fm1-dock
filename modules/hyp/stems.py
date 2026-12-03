#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""USB stems for HYP-1's engine (fm1-dock): the dry layers beside the mix, 8 channels of 16 bits in the host's buffer
(channel c at stems + c * EN_STEM_N: 0 1 pad L R, 2 3 noise L R, 4 drone, 5 acid, 6 7 drums L R). take.py runs apply()
after its own changes; run on its own it patches the tree that is there (nothing twice):
    modules/hyp/stems.py
The engine's render adds a layer at a time into mixl / mixr, so each stem is what its render added; the kick's pump and
the synths' gate are applied to them as to the mix, the master FX, reverb and echo are not (they belong to the mix). No
RAM of its own: the pad bus's two buffers, free once render_pad has returned, keep a snapshot."""
import sys
from pathlib import Path


def apply(out):
    def sub(name, old, new):
        p = out / name
        t = p.read_text()
        assert t.count(old) == 1, (name, old[:60], t.count(old))
        p.write_text(t.replace(old, new))

    amb = out / "dsp/amb.c"
    if "EN_STEM_N" in amb.read_text():
        print("stems: already in", out)
        return
    sub("dsp/amb.h", "void en_render(int32_t *out_lr, uint32_t n, uint32_t gain_q12);",
        """void en_render(int32_t *out_lr, uint32_t n, uint32_t gain_q12);
/* fm1-dock: the same render and, when stems is not 0, the dry layers into it (n == EN_STEM_N only): 8 channels of
 * EN_STEM_N frames, Q15, planar: pad L R, noise L R, drone, acid, drums L R */
#define EN_STEM_N 256u
void en_render_stems(int32_t *out_lr, uint32_t n, uint32_t gain_q12, int16_t *stems);""")
    sub("dsp/amb.c", "static void render_chunk(int32_t *out, uint32_t n, float gain)\n{",
        """/* fm1-dock (stems.py): the dry layers as USB stems, planar in the host's buffer (channel c at stem_dst +
 * c * EN_STEM_N): 0 1 pad L R, 2 3 noise L R, 4 drone, 5 acid (both mono), 6 7 drums L R. The mix's own scale (0.36,
 * the host's gain, Q23 -> Q15), the kick's pump and the gate on the synths as the mix has them, mutes and solos too
 * (they are in each layer); no reverb, echo or master FX (they are the mix's). Nothing here runs when the host has the
 * stems off (stem_dst 0). No RAM of its own: the pad bus's buffers keep a snapshot. */
static int16_t *stem_dst;                       /* the host's stems for this render, or 0 */
static uint32_t stem_pos;                       /* the chunk's first frame in the render */
/* A stem is 16 bit: a triangular dither of one step (two uniform draws, one xorshift) before the rounding, so the
 * tails of a reverb, a pad fading out, sound smooth and not grainy. A layer that is exactly silent stays silent. */
static uint32_t stem_rng = 2463534242u;
static inline int16_t stem_q(float v)
{
    uint32_t x = stem_rng;
    if (v == 0.0f)
        return 0;
    x ^= x << 13; x ^= x >> 17; x ^= x << 5;
    stem_rng = x;
    v += (float)(int32_t)((x & 0xFFFFu) - (x >> 16)) * (1.0f / 65536.0f);   /* -1 .. +1 step, triangular */
    return (int16_t)(v >= 32767.0f ? 32767 : v <= -32767.0f ? -32767 : (int32_t)(v + (v < 0.0f ? -0.5f : 0.5f)));
}

static void render_chunk(int32_t *out, uint32_t n, float gain)
{""")
    sub("dsp/amb.c", """    for (j = 0; j < n; j++)
        mixl[j] = mixr[j] = rsend[j] = esend[j] = 0.0f;
    render_pad(n);
    render_bass(n);
    render_acid(n);
    render_noise(n);""", """    int16_t *const sd = stem_dst ? stem_dst + stem_pos : 0;
    const float sk = 0.36f * gain * 32422.0f;
    for (j = 0; j < n; j++)
        mixl[j] = mixr[j] = rsend[j] = esend[j] = 0.0f;
    render_pad(n);
    if (sd)                                     /* the pad's, whole (the pump comes below); padl: the running total */
        for (j = 0; j < n; j++) {
            sd[j] = stem_q(mixl[j] * sk);
            sd[EN_STEM_N + j] = stem_q(mixr[j] * sk);
            padl[j] = mixl[j];
        }
    render_bass(n);
    if (sd)                                     /* the drone: what the bass added (mono) */
        for (j = 0; j < n; j++) {
            sd[4u * EN_STEM_N + j] = stem_q((mixl[j] - padl[j]) * sk);
            padl[j] = mixl[j];
        }
    render_acid(n);
    if (sd)
        for (j = 0; j < n; j++)
            sd[5u * EN_STEM_N + j] = stem_q((mixl[j] - padl[j]) * sk);
    render_noise(n);""")
    sub("dsp/amb.c", """        mixl[j] *= dk[j] * gg;
        mixr[j] *= dk[j] * gg;
        rsend[j] *= gg;
        esend[j] *= gg;
        {   /* the noise: its own pump, from none to deep */
            float pk = 1.0f - nz_pump * 0.95f * de * trk_g1[TR_KICK];""", """        mixl[j] *= dk[j] * gg;
        mixr[j] *= dk[j] * gg;
        rsend[j] *= gg;
        esend[j] *= gg;
        if (sd) {                               /* the same pump and gate on the synths' stems */
            const float m = dk[j] * gg;
            sd[j] = stem_q((float)sd[j] * m);
            sd[EN_STEM_N + j] = stem_q((float)sd[EN_STEM_N + j] * m);
            sd[4u * EN_STEM_N + j] = stem_q((float)sd[4u * EN_STEM_N + j] * m);
            sd[5u * EN_STEM_N + j] = stem_q((float)sd[5u * EN_STEM_N + j] * m);
        }
        {   /* the noise: its own pump, from none to deep */
            float pk = 1.0f - nz_pump * 0.95f * de * trk_g1[TR_KICK];
            if (sd) {
                sd[2u * EN_STEM_N + j] = stem_q(nzl[j] * pk * sk);
                sd[3u * EN_STEM_N + j] = stem_q(nzr[j] * pk * sk);
            }""")
    sub("dsp/amb.c", """    gate_g = gg;
    if (KK->crush > 0.0f) {""", """    gate_g = gg;
    if (sd)                                     /* the drums: what they add to the mix, snapshots in the pad bus's buffers */
        for (j = 0; j < n; j++) {
            padl[j] = mixl[j];
            padr[j] = mixr[j];
        }
    if (KK->crush > 0.0f) {""")
    sub("dsp/amb.c", """    duck_env = fm_flush(de);
    for (j = 0; j < n; j++) {
        float wl, wr, l, r, el, er, xl, xr;""", """    duck_env = fm_flush(de);
    if (sd)
        for (j = 0; j < n; j++) {
            sd[6u * EN_STEM_N + j] = stem_q((mixl[j] - padl[j]) * sk);
            sd[7u * EN_STEM_N + j] = stem_q((mixr[j] - padr[j]) * sk);
        }
    for (j = 0; j < n; j++) {
        float wl, wr, l, r, el, er, xl, xr;""")
    sub("dsp/amb.c", "void en_render(int32_t *out, uint32_t n, uint32_t gain_q12)\n{\n    float gain;",
        "void en_render_stems(int32_t *out, uint32_t n, uint32_t gain_q12, int16_t *stems)\n{\n    float gain;\n    uint32_t pos = 0;")
    sub("dsp/amb.c", """        control(k);
        render_chunk(out, k, gain);""", """        control(k);
        stem_dst = n0 == EN_STEM_N ? stems : 0;
        stem_pos = pos;
        render_chunk(out, k, gain);
        pos += k;""")
    sub("dsp/amb.c", """            out0[2 * j + 1] = (int32_t)((float)out0[2 * j + 1] * hush_g);
        }
    }""", """            out0[2 * j + 1] = (int32_t)((float)out0[2 * j + 1] * hush_g);
            if (stems && n0 == EN_STEM_N) {
                uint32_t c;
                for (c = 0; c < 8u; c++)
                    stems[c * EN_STEM_N + j] = (int16_t)((float)stems[c * EN_STEM_N + j] * hush_g);
            }
        }
    }""")
    amb.write_text(amb.read_text().rstrip("\n") + """

void en_render(int32_t *out, uint32_t n, uint32_t gain_q12)
{
    en_render_stems(out, n, gain_q12, 0);
}
""")
    print("stems: HYP-1's engine patched in", out)


if __name__ == "__main__":
    apply(Path(__file__).resolve().parent / "hyp")
