<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/media/fm1-dock-light.svg">
    <img src="docs/media/fm1-dock.svg" width="420" alt="fm1-dock">
  </picture>
</p>

<p align="center"><b>One firmware for the M-VAVE FM-1. Many synths.</b></p>

<p align="center">
  <a href="https://github.com/wave00066/fm1-dock/releases/latest"><img src="https://img.shields.io/github/v/release/wave00066/fm1-dock?label=this%20fork" alt="Latest release of this fork"></a>
  <a href="LICENSING.md"><img src="https://img.shields.io/badge/licence-GPL--3.0--only-blue" alt="Licence: GPL-3.0-only"></a>
</p>

<p align="center">
  <a href="#install-this-fork"><b>Install this fork</b></a> ·
  <a href="#recording-on-a-computer-this-fork">record on a computer</a> ·
  <a href="#usb-host-this-fork">USB HOST</a> ·
  <a href="#the-modules">the modules</a>
</p>

<p align="center">
  Upstream's <a href="https://joakimeriksson.github.io/fm1-dock/"><b>page</b></a>:
  <a href="https://joakimeriksson.github.io/fm1-dock/#install">install</a> ·
  <a href="https://joakimeriksson.github.io/fm1-dock/guide.html"><b>the player's guide</b></a> ·
  <a href="https://joakimeriksson.github.io/fm1-dock/#modules">the catalog</a> ·
  <a href="https://joakimeriksson.github.io/fm1-dock/#play">the video</a> ·
  <a href="https://joakimeriksson.github.io/fm1-dock/#console">the console</a> ·
  <a href="https://joakimeriksson.github.io/fm1-dock/#emulator">the emulator</a> ·
  <a href="https://thefirmwarehub.com/#fw-fm1dock">on the FM-1 Firmware Hub</a> ·
  <a href="ROADMAP.md">the roadmap</a>
</p>

> **This is a fork** of [joakimeriksson/fm1-dock](https://github.com/joakimeriksson/fm1-dock) for the M-VAVE FM-1.
> It adds:
>
> | since | what |
> | --- | --- |
> | `v0.8.2-usbhost1` | **[USB HOST](#usb-host-this-fork)**: the USB-C port as the host of a USB MIDI keyboard, controller or synth |
> | `v0.8.2-usbhost2` | **HYP-1** as a module, and another package: HYP-1, FM-106, FM6, PROPHET and the sine |
> | `v0.8.2-usbhost3` | **[USB MAC](#recording-on-a-computer-this-fork)**: the interface order some Macs need to show the FM-1's USB audio input |
> | `v0.8.2-usbhost4` | **[REC MUTE](#recording-on-a-computer-this-fork)**: the FM-1 silent while a computer records it |
>
> **How far it has been tried**, on one FM-1: the releases up to `usbhost2` were installed and reported working
> (HYP-1, FM6 and PROPHET among them); with `usbhost3`, USB audio into Ableton Live works at 48 kHz. **Not yet
> confirmed:** USB HOST with each kind of device, and REC MUTE. USB HOST, USB MAC and REC MUTE are the FM-1's only.
>
> Upstream's page and its install button write upstream's fm1-dock, **without** these additions. Modules, settings and
> presets stay when you move between the two, and upstream's catalog adds modules to this fork as to any fm1-dock.

**HYP-1** is [RustyPawz's hypnotic techno and acid machine](https://github.com/RustyPawz/fm1-HYP1) (RedtailWorks,
1.5.0), a whole firmware of its own, here as a module (`modules/hyp/`): its app and engine unchanged but for a module's
RAM. What differs from HYP-1 alone: **HOME held 1.5 s** opens fm1-dock's module list (a short HOME is HYP-1's TEMPO
page); MASTER, USB audio, MIDI THRU, Bluetooth and USB HOST are fm1-dock's; its saved pieces are kept in fm1-dock's
store, not where HYP-1 alone keeps them (they do not carry over); the performance FX's ring is 0.5 s where HYP-1 has
0.95 (beat repeat's longest loop is a quarter note, reverse plays back half a second), and the reverb's delay lines are
16-bit; no update mode on OCT− + OCT+ and no panel setup page (the host's).

fm1-dock is installed once. The synths are modules in its flash: hold HOME, pick another one, play. No reinstall.
Twenty synths so far, each its author's own code: in this fork's FM-1 package four come with it (and a sine), and the
others go in as modules, and out again. Every one can be tried first, without an FM-1: its card's **Try it** runs it in the emulator on the page. Your own module deploys the same way, over USB in seconds, and when something goes wrong, the log, the
crash record and the render load are one click away in the browser. It also runs on the M-Vave SMK-37 keyboards.

<p align="center">
  <img src="docs/media/screen_fm106.png" width="132" alt="FM-106: the preset A85 Rocket Men, the VCF's sliders and the oscilloscope">
  <img src="docs/media/screen_monk.png" width="132" alt="MONK-1: Jerry the monk singing, Vowel, Head, Breath and Glide">
  <img src="docs/media/screen_fimba.png" width="132" alt="FiMba-1: three tines ringing in C major and the chord keys">
  <img src="docs/media/screen_gator.png" width="132" alt="GATOR: the model WAVETABLE, its harmonics, timbre and morph">
  <img src="docs/media/screen_dub.png" width="132" alt="DUB-1: the Form page, the chord Fm7 in its ripples">
  <img src="docs/media/screen_fm1sid.png" width="132" alt="FM-1 SID: Arkanoid by Martin Galway, three voices and the filter">
  <br>
  <img src="docs/media/screen_cs1.png" width="132" alt="CS-1: its tone bars and the preset BLADE BRASS">
  <img src="docs/media/screen_scintilla.png" width="132" alt="Scintilla: the patch RING MOD., the laser harp">
  <img src="docs/media/screen_obervave.png" width="132" alt="OberVave: the PERFORM page">
  <img src="docs/media/screen_amb.png" width="132" alt="AMB-1: the Garden, D Dorian on Dm7">
  <img src="docs/media/screen_fomni.png" width="132" alt="FoMni: the chord C, the strings and the chord buttons">
  <img src="docs/media/screen_sine.png" width="132" alt="SINE: the note C4">
</p>

## Install (this fork)

1. From **[this fork's Releases](https://github.com/wave00066/fm1-dock/releases/latest)** download
   **`fm1-dock-0.8.2-usbhostN.fwsc`** (the file **without** `smk37` in its name is the FM-1's). For the installer, get
   [tools/fm1_install.py](tools/fm1_install.py) too.
2. Close the programs that use MIDI (the DAW, browser tabs).
3. Switch the FM-1 off, plug it into the computer with a USB **data** cable, **then switch it on**: the USB HOST line
   reads **PC**. (Or set **OPTIONS > USB HOST** to OFF.)
4. Install:

```sh
pip3 install mido python-rtmidi
python3 fm1_install.py fm1-dock-0.8.2-usbhostN.fwsc    # Windows: python; it asks before it writes
```

**`FM-1 not found`, `MIDI inputs: (none)`:** the computer does not see the FM-1. Most often the cable was plugged in
after power-on, with the port already a USB host (step 3). Otherwise try another data cable and port, without a hub,
or switch on holding **OCT−** (the USB rescue) and run the installer again.

**Keep your patches:** an install can wipe what the modules keep in the FM-1's flash (FM6's DX7 voices, PROPHET's
programs). Before it: `python3 tools/dock.py backup patches.bak` (the FM-1 as in step 3, then it asks nothing and
writes the file); after it: `python3 tools/dock.py restore patches.bak`. Each module is stopped for a moment while its
bank is written, then starts again. (Python 3.14 on a Mac: `python3.14`.)

**Going back:** install an earlier release the same way, or any other firmware with the
[FM-1 Firmware Hub](https://fm1.designburgapps.com). Installing firmware is at your own risk.

Releases are built from this source on GitHub by the Firmware Hub's shared workflow
([zvenson/fm1-build](https://github.com/zvenson/fm1-build)), with a build attestation:

```sh
gh attestation verify fm1-dock-0.8.2-usbhostN.fwsc -R wave00066/fm1-dock --signer-repo zvenson/fm1-build
```

**Upstream's fm1-dock** (without this fork's additions) installs from
[upstream's page](https://joakimeriksson.github.io/fm1-dock/#install) in Chrome or Edge.

**M-Vave SMK-37** (Pro, Elite, MKE-P37) and Donner Starrykey 37 Play: read [SMK37.md](SMK37.md) first. Each model has
its own package; the installers refuse an FM-1 package on an SMK-37, and the other way round. The SMK-37 packages
carry upstream's modules.

## Recording on a computer (this fork)

The FM-1 is a USB audio input (stereo, 44.1 or 48 kHz) and a USB MIDI port on one cable. The audio is the FM-1's one
mix, as the speaker plays it; separate tracks are possible only over MIDI.

1. Plug in the cable, then switch the FM-1 on (the USB HOST line reads **PC**).
2. **Mac:** in Audio MIDI Setup, **Felucca** (the FM-1's USB name) shows 2 inputs; pick 44.1 or 48 kHz.
3. **In the DAW** (Ableton Live): input **Felucca**, output your headphones or interface, an audio track from its
   inputs 1/2, **Monitor: In**, a small buffer (128 samples). If you listen on the FM-1 itself, set **Monitor: Off**.
4. **MASTER** also sets the recorded level.

On Windows, the FM-1 as input and another device as output with a short delay needs a driver that joins the two (for
example ASIO4ALL or FlexASIO).

| OPTIONS | |
| --- | --- |
| **USB MAC** | **ON by default**, kept. Some Macs (macOS 13–15) show the FM-1's MIDI port but no audio input; ON puts the audio streaming interface before the MIDI one (felucca-bsp's `FELUCCA_UAC_MIDI_LAST` layout; MIDI stays listed, 44.1 and 48 kHz). It applies to every computer, as the FM-1 cannot tell them apart; OFF: the usual order. A change restarts the USB connection at once. Windows may set the FM-1 up again and rename its input. **OCT+ at power-on** keeps the usual order that time (**HELD**). |
| **REC MUTE** | OFF by default, kept. ON: while a computer takes the USB audio, the FM-1's **speaker and headphone output** are silent, to listen on the computer only; the recording is unchanged. The sound is back when the stream stops (the program closed) or the cable is out. |
| **USB STEMS** | ON by default, kept (the USB reconnects when it changes). ON: the audio input has **8 channels** instead of 2, at 44.1 and 48 kHz: 1-2 pad, 3-4 noise, 5 drone, 6 acid (bass), 7-8 drums. HYP-1 only (another module sends its mix on 1-2). The stems are dry (no reverb, echo or master effects: add them in the DAW); kick pump, mutes, solos and MASTER apply. Set the input to 8 mono channels. For the best quality record at **44.1 kHz** (no conversion at all; at 48 kHz the stems go through a 6-tap resampler, flat within 0.5 dB to 15 kHz). The 16-bit stems carry a one-step triangular dither, so reverb tails fade smoothly. macOS: Audio MIDI Setup shows 8 channels; Windows may not accept a multichannel USB Audio 1.0 device. A safe boot (OCT+) keeps it off this time; OFF gives the usual stereo input. Untested on the chip: first build. |

Without REC MUTE, a plug in the FM-1's headphone socket switches its speaker off.

## New add-ons

On the page now, for 0.8.2 and later; an add-on needs no new firmware:

- **KEYS**: a clavinet, an electric piano and a piano from physical models, 24 voices in 20 KiB. Velocity shapes
  each: a brighter pluck, more of the tine's bark, a harder hammer.
- **ATEK303** (Animatek): a TB-303 style acid machine with its own pattern generator; press PLAY and a line plays.
- **FM6** (Melodee): a six-operator FM synth with 16 voices, its own 24 voices and DX7 SysEx over USB.
- **FMINI-1** (Ruppert): a three-oscillator monosynth in the classic Moog style, with its 200 factory patches and
  an arpeggiator.

## New in 0.8.2

- **Scintilla without the hard hit at a note's start** (its 0.3.2): Laser Harp and the other plucked sounds began
  each note too bright, the filter standing wide open for the first 20 ms. It now opens no further than 8.4 kHz, as
  two recordings of real Synthexes have it. Heard and measured on an SMK-37 Pro.

The [0.8.2 release notes](https://github.com/joakimeriksson/fm1-dock/releases/tag/v0.8.2).

## New in 0.8.1

- **Scintilla as its 0.3**: the Laser Harp without its click, the ring modulator and cross-mod read from the Synthex's
  voice-board schematic, one LFO per layer, and the forty ROM presets closer to a recording of the real instrument
  ([preset by preset](https://joakimeriksson.github.io/scintilla-fm1/tuning/)).
- **Newer FM-1s**: the units sold since autumn 2026 carry another flash chip (0xB36014). fm1-dock accepts it now;
  before, such a unit kept its saves in RAM only. Tested in fm1-emu, not yet on such a unit.
- **The SMK-37's own controls** reach a module that asks for them; Scintilla takes them.
- **OPTIONS > ABOUT**: the build, the board, the flash chip, the room left for add-ons.
- **[The player's guide](https://joakimeriksson.github.io/fm1-dock/guide.html)**.

The [0.8.1 release notes](https://github.com/joakimeriksson/fm1-dock/releases/tag/v0.8.1).

## New in 0.8

- **Four new synths**: PROPHET (a Prophet-5 on Melodee's engine), B3 ORGAN (a tonewheel organ after setBfree),
  Niagara Drift (two drones that drift) and ARTIHIVE (eight FM voices, drone or poly).
- **A lighter Scintilla**: its engine built for speed, the heaviest factory patches 5 to 10 points of a block lighter
  (measured in fm1-emu), and the module 58 KiB instead of 90 with its factory bank packed.
- **[Test MIDI](https://joakimeriksson.github.io/fm1-dock/midi.html)**: play the FM-1 from the browser over USB or
  Bluetooth, see what it sends, and test the TRS MIDI jack.
- **The Firmware Hub**: every module's card links its own firmware there.
- **The EQ is held** after a safe boot or a failed one, as Bluetooth is.

The whole list: the [0.8 release notes](https://github.com/joakimeriksson/fm1-dock/releases/tag/v0.8). Before that,
[0.7](https://github.com/joakimeriksson/fm1-dock/releases/tag/v0.7) brought Bluetooth MIDI that connects, the second
core, the master EQ, the MIDI options and five modules.

## The modules

Each module is its author's own code, taken by a `take.py` (or wrapped) and changed only where a module's 272 KiB of
RAM needs it. The originals are linked; their manuals apply.

**In this fork's FM-1 package:**

| | by | voices | size | |
| --- | --- | --- | --- | --- |
| **HYP-1** | RustyPawz (RedtailWorks) | its own parts and drums | 152 KiB | Hypnotic techno and acid: a breathing pad, a deep drone, a generative 303 line and a bed of grain over drums you sequence, in ten pieces. [The original](https://github.com/RustyPawz/fm1-HYP1). |
| **FM-106** | PatttF | 6, three on the second core | 100 KiB | The Roland Juno-106: the 128 factory presets, its BBD chorus, arpeggiator and sequencer. [The original](https://github.com/PatttF/fm-106), its app and DSP unchanged. |
| **FM6** | Kerem Kilic (Melodee) | 16, half on the second core (10 on one core) | 42 KiB | A DX7-style six-operator FM synth on Melodee's engine: 32 algorithms, feedback, DX7 envelopes, key scaling, LFO and pitch envelope, three renderers (MODERN, MARK I, OPL); the 24 voices of its own (Melodee's and Felucca's), a page per operator. No Yamaha voices are included: send your own DX7 SysEx (a 32-voice bank or single voices) with `tools/dock.py send FILE.syx`. [The original](https://github.com/keremimo/melodee), its engine unchanged. |
| **PROPHET** | Kerem Kilic (Melodee) | 8, half on the second core (5 on one core) | 31 KiB | A Prophet-5 Rev 4 on Melodee's engine: band-limited oscillators, Poly-Mod, two filter characters, both envelopes, glide, unison and Vintage; INIT and eight patches of its own. Sequential's factory programs are not included: send your own bank with `tools/dock.py send FILE.syx`. [The original](https://github.com/keremimo/melodee), its engine unchanged. |
| **SINE** | zvenson (Dinghy) | 4 | in the host | Dinghy's sine: the fallback when a module fails, and the smallest module to copy. |

**As files on this fork's releases** (`cs1.dock`, `obervave.dock`, `scintilla.dock`; in upstream's and the SMK-37's
packages). Add them with upstream's page console (**Choose .dock…**) or `tools/dock.py deploy obervave.dock`. OberVave,
CS-1 and FMINI-1 fit the added modules' room together, with 24 KiB to spare.

| | by | voices | size | |
| --- | --- | --- | --- | --- |
| **CS-1** | twochannels | 8, two layers each | 52 KiB | A CS-80-style polysynth: two layers, its tone bars, effects and user presets, velocity and aftertouch from the keys. Half its voices on the second core. [The original](https://github.com/twochannels/CS-1). |
| **Scintilla** | Joakim Eriksson | 8 | 58 KiB | The 1981 Elka Synthex: all 80 factory patches, the laser harp ("Ring mod.") among them. Half its voices on the second core. [Its page](https://joakimeriksson.github.io/scintilla-fm1/). |
| **OberVave** | zvenson | 8, shared by four tracks | 149 KiB | A four-track analog-style poly with arpeggiator, sequencer and effects. [The original](https://github.com/zvenson/obervave). |

**Added with one click on [the page](https://joakimeriksson.github.io/fm1-dock/#modules)**, or with `tools/dock.py deploy`:

| | by | voices | size | |
| --- | --- | --- | --- | --- |
| **MONK-1** | Charles Vestal | 1, up to 10 in unison | 240 KiB | Twelve singers on MonkSynth's formant voice, the mouth following the vowel; velocity and pressure from the keys. [The original](https://charlesvestal.github.io/fm1-monk/), unchanged in sound and screen (smaller buffers). |
| **FiMba-1** | Adam Sowers | 16 tines | 84 KiB | A kalimba by modal synthesis: tines on the white keys, thumb-roll chords on the black; its body, buzzers, the sound hole's wah under the keys' pressure, delay, plate reverb and tape. [The original](https://jadamsowers.github.io/fm1-fimba/), its screen drawn in strips. |
| **GATOR** | npi3pak | 1 (mono) | 185 KiB | A macro oscillator on Emilie Gillet's Plaits DSP: 24 models in 3 banks, a low-pass gate, two LFOs, an 8-slot modulation matrix and 16 presets. Not affiliated with Mutable Instruments. [The original](https://npi3pak.github.io/fm1-gator/). |
| **DUB-1** | sbegueria | 4 chord voices, 6 pings, a bass, 5 drums | 265 KiB | A generative dub techno machine, AMB-1's fork: chord stabs in a tape echo over a steady kick, eight pieces it plays by itself. [The original](https://sbegueria.github.io/fm1-dub/), its tape loop (4.2 s) and plate (16 bits) made to fit. |
| **FM-1 SID** | Joakim Eriksson | 3, the SID's | 266 KiB | C64 music: a cycle-exact 6510 and reSID, GoatTracker 2 songs and their editor; any `.sid` from [its page](https://joakimeriksson.github.io/fm1-emu/fm1-sid/) plays at once. [Write your first chiptune](https://github.com/joakimeriksson/fm1-sid#your-first-chiptune-step-by-step). |
| **AMB-1** | Charles Vestal | 4 pads, 6 bells, a bass, 3 drums | 76 KiB | A generative ambient machine after *Music for Airports*: it plays itself while you tend it. [The original](https://charlesvestal.github.io/fm1-amb/), its code unchanged. |
| **FoMni** | Charles Vestal | 16 strings, a 3-note chord, a bass | 139 KiB | A chord harp after the Omnichord: chords on the black keys, strummed on the white ones, with a rhythm box. [The original](https://charlesvestal.github.io/fm1-fomni/), its code unchanged. |
| **ARTIHIVE** | KHAV | 8, as four FM pairs | 84 KiB | An experimental drone and polyphonic synth: four interacting FM pairs on the white keys (DRONE) or all 27 keys (POLY), a Hyper LFO, stereo motion, a modulated two-line delay, distortion, compression, mutation and an arpeggiator. [The original](https://github.com/KHAVld/ARTIHIVE), its app and DSP unchanged; here its delay lines are 1 s (2 s there) and its six textured themes are plain. |
| **B3 ORGAN** | R-Jeb | every key, 91 tonewheels | 77 KiB | A tonewheel organ modelled on setBfree: nine drawbars, key click, vibrato and chorus, percussion, overdrive, reverb and a Leslie; setBfree's 110 programs and its MIDI controllers. [The original](https://github.com/R-Jeb/setBfree-fm1), its organ and screen unchanged. |
| **Niagara Drift** | Evan Yerburgh | 2 drones | 156 KiB | A drone synth after the SOMA Lyra-8, the Moog Subharmonicon and the Stylophone DS-2: two virtual-analog drones that breathe and drift, scenes on the white keys that the keys' pressure glides into, gestures, an LFO, a delay and a reverb. [The original](https://evanyerburgh.github.io/niagara-drift/), its code unchanged but for a module's RAM: the delay reaches 270 ms (450), the knob loop keeps 2048 events (4096). |
| **FMINI-1** | Ruppert | 1 (MONO, LEGATO) or 12 (POLY, half on the second core) | 61 KiB | FMini-1's monosynth in the style of the classic three-oscillator Moogs: three oscillators and noise into the mixer's soft overload, the 24 dB ladder with its own contour, glide and the mod wheel's vibrato; its 200 factory patches and your own, with FMini-1's own effects (DRIVE, CHORUS, a 1.5 s DELAY of seven kinds, five REVERBs) and an arpeggiator (UP, DOWN, UP-DOWN, RANDOM, AS PLAYED, 1-4 octaves, HOLD, MIDI clock). [The original](https://github.com/ruppert/fmini-1), its engine, patches and effects unchanged; its sequencer is not in the module. |
| **KEYS** | Joakim Eriksson | 24, half on the second core (16 on one core) | 20 KiB | A clavinet, an electric piano and a piano from physical models: a plucked string after Plaits' (Emilie Gillet) with two pickups, a resonant filter or a wah and the yarn damper; eight modes of a struck tine into a magnetic pickup that barks when hit hard; two stiff strings a voice with a felt hammer, over a soundboard. Ten presets, TONE, DECAY, PICKUP or HARDNESS and VOLUME on the knobs, the keys' velocity in all three. |
| **ATEK303** | Animatek | 1 (mono), its effects on the second core | 93 KiB | A TB-303 style acid machine: the ATEK303 voice from VCV Rack (Open303 with a diode ladder and a modelled oscillator, 14 oscillators on WAVE) and its own pattern generator, so PLAY plays a line; generate, mutate and edit up to 64 steps in a piano roll, drive, chorus or flanger, a synced ping-pong delay and a plate reverb, 12 factory presets in 32 slots. [The original](https://github.com/animatek/FM1-Animatek/tree/main/atek303), its app and DSP unchanged; here its plate keeps its lines in 16 bits. |

On upstream's page, **Try it** runs a catalog module in the emulator (not HYP-1).

The added modules share 296 KiB of flash on an FM-1 (416 KiB on an SMK-37, in two areas); the page's meter shows what
fits before you add one. FM-1 SID, MONK-1, DUB-1, GATOR and Niagara Drift are large: with one of them added, only
smaller ones fit beside it. The new modules of 0.8 have been played on an FM-1, both cores running: at their worst ARTIHIVE took 64 % of a block, PROPHET 53 %, Niagara Drift 33 %, Scintilla 46 % (its second core 35 %), with no overruns. Niagara Drift (156 KiB) leaves too little room in one piece for B3 ORGAN beside it and PROPHET: the free room can be split, and the page's meter shows the largest piece.

## Play it

<p align="center"><img src="docs/media/fm1-on-device.jpg" width="560" alt="The picker on a real FM-1"></p>

| | |
| --- | --- |
| **HOME** | the picker (in a module that owns the whole panel: hold HOME alone for 1.5 s) |
| **SELECT / PRESETS** | move in the picker; **PLAY**, **SEL** or **HOME** load the module |
| **OPTIONS** (past the picker's last module) | **SEL** changes the option, **HOME** goes back |

fm1-dock starts whatever played last. The options, for every module:

| | |
| --- | --- |
| **CC7 VOLUME** | ON: MIDI CC 7 sets the level of whatever plays, on top of MASTER ((v/127)², back to 127 at every start). OFF (the default): CC 7 goes to the module, as before |
| **MASTER CC7** | ON: turning MASTER sends CC 7 on the keys' channel, over USB and BLE-MIDI |
| **MIDI CH** | ALL (the default), or 1..16: only that channel, which the module hears as channel 1, and the keys send on it. OberVave's tracks want ALL |
| **LOCAL** | OFF: the keys only send MIDI, so a computer playing them back gives no doubled notes. ON by default |
| **EQ** | LOW (a 150 Hz shelf), MID (a 1 kHz peak), HIGH (a 6 kHz shelf), ±12 dB each, before MASTER, in the chip's hardware EQ (about 3 % of a block). **SELECT** picks a band, **ALGORITHM** or **KNOB1..3** turn it, **SEL** switches the EQ ON / OFF or puts a band back to 0 dB. OFF by default; a boost can clip a loud module |
| **KNOBS CC** | ON: KNOB1..4 send CC 74, 71, 73, 72 (cutoff, resonance, attack, release) over USB and BLE-MIDI instead of turning the module's knobs. OFF by default |
| **AFTERTOUCH** | How the keys' pressure (and an external keyboard's poly or channel aftertouch) reaches the synth: **AS IS** (default) as it comes, per key; **CHANNEL** as channel pressure; **MOD WHL** as CC 1; **FILTER** as CC 74. The last three send the hardest-pressed key's pressure, for synths that do nothing with poly pressure. The MIDI sent out stays poly |
| **MIDI THRU** | ON: the TRS MIDI jack's input (not clock or SysEx) goes on to USB-MIDI and BLE-MIDI, and the module plays it too. OFF by default |
| **USB HOST** (the FM-1 only; this fork) | ON (the default, and kept): the USB-C port is the host of a USB MIDI device, [below](#usb-host-this-fork). OFF: the port is always a device, as in fm1-dock |
| **USB MAC** (the FM-1 only; this fork) | ON (the default, and kept): the USB interface order some Macs need for the audio input, [above](#recording-on-a-computer-this-fork) |
| **REC MUTE** (the FM-1 only; this fork) | ON: the FM-1 silent while a computer records it, [above](#recording-on-a-computer-this-fork). OFF by default, kept |
| **ABOUT** | **SEL**: a page with the version (a release's `0.8.2 (abc1234)` with its source; any other build's is its source, git's short hash, `+` with changes not committed), the board and model, 1CPU / 2CPU, the chip, the flash chip's JEDEC id and size, the module RAM, the add-ons' free flash (all and the largest piece), the BLE address, and each module's name, version and KiB. **SELECT / PRESETS** scroll, **HOME** goes back |
| **BLUETOOTH** | BLE-MIDI, OFF by default (below) |

### Bluetooth MIDI

Switch **BLUETOOTH** ON in OPTIONS. A computer, phone or controller connects to `FM1-DOCK xxxx` without pairing, and
notes go both ways. The radio calibrates itself every time it starts, so the sound pauses for about 0.2 s; both CPU
cores keep running. A link that dies is let go and the FM-1 advertises again.

- **Mac**: Audio MIDI Setup → Window → Show MIDI Studio → the Bluetooth button → **Connect** on `FM1-DOCK xxxx`.
- **iPhone, iPad**: in an app that does Bluetooth MIDI, e.g. GarageBand → Settings → Advanced → Bluetooth MIDI Devices.
- **Android**: a BLE-MIDI connect app, then any MIDI app.
- **Windows**: most programs see no Bluetooth MIDI on their own; they need Windows MIDI Services or a bridge such as
  KORG BLE-MIDI Driver or MIDIberry.

[Test MIDI](https://joakimeriksson.github.io/fm1-dock/midi.html) plays the FM-1 from Chrome or Edge over USB or Bluetooth
(no Audio MIDI Setup), shows what it sends back, and tests the TRS jack with MIDI THRU ON: notes out of a USB-MIDI
interface into the jack, timed as they come back over USB.

### USB HOST (this fork)

The FM-1's USB-C port can be the host of a class-compliant USB MIDI device instead of talking to a computer: a
keyboard or a controller plays the module, and the FM-1's keys, knobs (KNOBS CC), MASTER CC7 and MIDI THRU go out to
a synth on the port. **USB HOST** in OPTIONS is **ON by default and kept**: you do not switch it on again after
every power-on.

- **The port is not powered.** The FM-1 gives no 5 V, so what hangs on the port needs power of its own: a powered
  hub or a powered USB-C OTG adapter. Full-speed devices only, a hub and one hub behind it. Two FM-1s on a plain
  USB-C cable play each other: one with USB HOST ON, the other a device (OFF here, or any other firmware).
- **A computer still finds the FM-1.** At power-on the port starts as a device, as ever, and becomes a host only
  2.5 s later if no computer has spoken to it. So with the cable in a computer (or a phone) when you switch on, the
  FM-1 stays a device until power-off and the line reads **PC**: the installer, the catalog, deploys, the console
  and USB audio work as before. A computer plugged in *later*, with the port already a host, is not noticed: switch
  USB HOST **OFF** (a device again within a second, no restart) or switch off and on.
- **The line** reads **ON** (a host, looking), **MIDI** (a device plays), **PC** (a computer was found at power-on),
  **HELD** (a safe start, or the start after a failed one: a device this time) or **OFF**. With the line selected,
  the screen's last line says what the port sees: `LOOKING FOR A MIDI DEVICE`, `MIDI DEVICE CONNECTED`,
  `NOTHING THERE: POWERED HUB?`, `NOT A USB MIDI DEVICE`, `DEVICE NOT ANSWERING`, `LOW-SPEED USB: NOT SUPPORTED`,
  `HUB: NOTHING ON IT`, `HUB: NO MIDI DEVICE ON IT`. The log (the console) has the same, with what the search met.
- **SEL** switches at once, either way. From **PC** or **HELD** the first SEL is OFF, the second makes the port a
  host whatever is on the cable.
- **In**: notes, program changes, CCs, pitch bend, aftertouch, clock and start / continue / stop, as over USB MIDI
  from a computer (MIDI CH, CC7 VOLUME and AFTERTOUCH apply). **Out**: what the FM-1 sends over USB MIDI. SysEx is
  not passed either way. A device unplugged with notes or the pedal held has them let go.
- **While the port looks at a new device** (a second or two after plugging it in, up to about five for one that does
  not answer) the keys and the screen wait; the sound goes on. A plain charger is recognised and left alone.
- **The way back**, should the port misbehave: **OCT+ at power-on** (a safe start: a device, USB HOST held), **OCT−
  at power-on** (the USB rescue), or USB HOST OFF. An update never runs with the port a host.
- **Not on the SMK-37.**

The driver is Melodee's (Kerem Kilic, Ellic Studio, with recursivefieldinstruments' enumeration and descriptor
parsing), as ChoralRoot 0.31 (Quixotic7) carries it, where the option is never kept; ported here, with the option
kept and the power-on check for a computer. `tests/run_usb_host.sh` runs it on a computer against a model of the USB
controller, a keyboard, hubs, a stick and a charger. **On a unit:** this fork's firmware has been installed and run
on an FM-1; which devices work on the port is not yet recorded here. ChoralRoot reports
its own on units with two FM-1s on a cable, and not yet with keyboards or hubs.

### The second core

The second core starts at power-on and helps the modules that use it: CS-1 plays half its voices there, FM-106 three
of its six. The top line shows **2CPU** or **1CPU**. After a crash with both cores, fm1-dock runs on one until
power-off instead of crashing again.

### Safety nets

| | |
| --- | --- |
| **OCT+ at power-on** | safe start: the sine only, the radio not started, the USB port a device (USB HOST held), the usual USB order (USB MAC held) |
| **OCT− at power-on** | the USB rescue: no sound, only the updater, for any install |
| **HOME at power-on** | fm1-dock stays, even with a firmware in its boot slot |

Hold the keys from before you switch on until the screen shows something. A module that crashes twice in a row is
skipped at boot until you pick it again. One that renders slower than real time is stopped and the sine plays, so
USB and the updater keep working.

The boot slot (`tools/hbboot.py`, `tools/dock.py deploy --boot`) is a developer's tool: a whole firmware that takes
over at every power-on, with its own USB. Besides HOME at power-on, switching off while **STARTING** shows, twice in a
row, makes the third start stay in fm1-dock. Only put a firmware there that answers the installers.

## Your own module

A module is a table of functions (`render`, `note`, `ui`, `draw`, ...) at the start of its image. It links against
nothing of the host's, and the host checks its header, ABI and CRC before anything of it runs. Start from
[modules/sine/sine.c](modules/sine/sine.c) (about 150 lines); [firmware/dock/hb_module.h](firmware/dock/hb_module.h)
has every call the host gives it.

```sh
python3 tools/hbmod.py modules/mysynth                                        # -> build/modules/mysynth.dock
uv run --with python-rtmidi tools/dock.py deploy build/modules/mysynth.dock   # into the FM-1, running
uv run --with python-rtmidi tools/dock.py modules | logs | select NAME | delete NAME
uv run --with python-rtmidi tools/dock.py info                                # the build, the board, the flash chip, the room (ABOUT's)
uv run --with python-rtmidi tools/dock.py send FILE [--arg N]                 # a file into the RAM of the module playing
```

Or drop the `.dock` on the [console](https://joakimeriksson.github.io/fm1-dock/#console). A module has 272 KiB of RAM,
16 KiB of RAM code, a settings record and flash banks for presets; a deploy file is up to 272 KiB. A module that sets
`HB_F_DATA` gets what the computer sends it in its `data()` call, never written to flash: FM-1 SID takes a `.sid` that
way and plays it at once. One that sets `HB_F_XBTN` also gets an SMK-37's own buttons (KNOB BANK, FADER BANK, <,
>) as `HB_BTN_KNOB_BANK` .. `HB_BTN_RIGHT` (14..17), and lights them with `HB_LED_XBTN(id)`; an FM-1 never sends
them ([SMK37.md](SMK37.md)). A module ported to fm1-dock comes to the page's catalog with an entry in
[docs/modules/modules.json](docs/modules/modules.json), its `.dock` and a screenshot.

**Probes** measure the real chip: a small C program run once from RAM inside fm1-dock, its result back as JSON, and
the same probe in [fm1-emu](https://github.com/joakimeriksson/fm1-emu) for comparison:

```sh
tools/probe.py run probes/timing.c --on emu,fm1
```

## Build it

You need Linux on x86-64 (or macOS / Windows with Docker or WSL), Python 3 with Pillow, the JieLi toolchain and three
files of the JieLi AC79 SDK:

```sh
pip3 install Pillow mido python-rtmidi
tools/get_toolchain.sh                      # JieLi's clang for the chip, to ~/.jieli/toolchain
git clone --depth 1 --branch AC79NN_SDK_V1.2.1_2023-12-13 \
    https://gitee.com/Jieli-Tech/fw-AC79_AIoT_SDK.git ~/fw-AC79_AIoT_SDK
./build.sh      # -> build/fm1-dock.fwsc with HYP-1, FM-106, FM6, PROPHET; the other modules as build/modules/*.dock
```

The build fails on what would brick the FM-1. `./build.sh --board smk37` builds for the SMK-37 ([SMK37.md](SMK37.md)).

In the emulator, without an FM-1 (the same package, and with `--flash` the same flash, deployed modules included):

```sh
fm1-live --fwsc build/fm1-dock.fwsc --flash flash.bin
tools/dock.py emu --fwsc build/fm1-dock.fwsc --deploy fm1sid.dock --ms 6000
```

The catalog's Try it runs fm1-emu's browser emulator with the module installed and picked: `tools/tryit.py` makes, from
each `.dock` the site serves, the flash a deploy leaves (so a 266 KiB module is there at boot, not after 100 s of SysEx
through the DIN jack) and the SELECT that picks it, for fm1-emu's page on the same origin (`?flash=`, `?script=`);
`tests/tryit_test.py` checks them against `dock.c` and in fm1-live, `--deploy` against a real deploy, sector for sector.

The platform underneath is Dinghy's: [docs/API.md](docs/API.md) (everything `platform.c` gives), [docs/RULES.md](docs/RULES.md)
(the chip's rules and what the build checks), [docs/MAKE-IT-YOURS.md](docs/MAKE-IT-YOURS.md).

## Credits

- **fm1-dock** (the host, the module interface, the tools, the page), **FM-1 SID** and **Scintilla**: Joakim Eriksson.
- **The modules**: CS-1, twochannels. OberVave, zvenson. FM-106, PatttF (its DSP after
  [ultramaster_kr106](https://github.com/kayrockscreenprinting/ultramaster_kr106)). AMB-1, FoMni and MONK-1, Charles
  Vestal (MONK-1's voice: Jonathan Taylor's MonkSynth). FiMba-1, Adam Sowers. GATOR, npi3pak (Plaits and stmlib:
  Emilie Gillet). DUB-1, sbegueria (after AMB-1). HYP-1, RustyPawz (RedtailWorks; after AMB-1). ARTIHIVE, KHAV. KEYS, Joakim Eriksson (its string's excitation, filter
  and generator after Plaits and stmlib: Emilie Gillet). reSID: Dag Lem.
- **The base**: [Dinghy](https://github.com/zvenson/dinghy) (zvenson), on the platform of
  [Felucca](https://github.com/hugelton/Felucca) (Leo Kuroshita, Hügelton Instruments) as
  [SLOOP](https://github.com/isod89/sloop-fm1) (isod89) carries it.
- **Bluetooth MIDI**: [Optimist](https://github.com/w0ts/optimist)'s BLE-MIDI stack (w0ts). The radio's calibration
  (`fm1_rf_cal.h`): JieLi's AC79 SDK calibration, in C by Charles Vestal for [fm1-base](https://github.com/charlesvestal/fm1-base)
  and [Melodee](https://github.com/keremimo/melodee), Apache-2.0; its hooks after Melodee's.
- **The second core and the power-up**: Charles Vestal's [X0X](https://github.com/charlesvestal/fm1-x0x), after Kerem
  Kilic's Melodee, by way of SLOOP's dual-core branch (Andre Rezemini). From Melodee (Kerem Kilic): the supplies'
  start-up, in the form of Optimist's `fm1_supply.h`, and the second core's hold.
- **USB HOST** (this fork): [Melodee](https://github.com/keremimo/melodee)'s USB MIDI host (Kerem Kilic, Ellic
  Studio, with recursivefieldinstruments' enumeration and descriptor parsing), by way of
  [ChoralRoot](https://github.com/Quixotic7/ChoralRootFM1) 0.31 (Quixotic7); the port to fm1-dock, the kept option
  and the power-on check: this fork.
- **USB MAC** (this fork): the interface order of felucca-bsp's `FELUCCA_UAC_MIDI_LAST`, bisected on macOS 15.8.1 by
  darosh ([fm1-loom #7](https://github.com/charlesvestal/fm1-loom/issues/7)).
- **The SMK-37**: genkigenki's [fm1-to-smk37](https://github.com/genkigenki/fm1-to-smk37) kit and its reference port,
  SLOOP's `smk37` branch.
- The keys' force sensing comes from Velo, by way of CS-1. The font is Terminus (SIL OFL 1.1).

GPL-3.0-only: you may change and share it, and whoever gets your firmware gets its source. Who made what, file by
file, and the third-party parts: [LICENSING.md](LICENSING.md). Not affiliated with M-VAVE.
