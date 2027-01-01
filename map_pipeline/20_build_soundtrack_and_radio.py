#!/usr/bin/env python3
"""
Final Atmospheric Pack Part A:
Original 1990s Cinematic Synth-Orchestral Soundtrack & "Balkan Signal '91" Radio Station
for YGwar (fixes silence caused by replace_path="music" in descriptor.mod!).

Synthesizes 6 stereo 44.1 kHz Ogg Vorbis tracks via NumPy/SciPy DSP (detuned analog
string pads, filtered brass swells, resonant sub-bass, Balkan harmonic minor & Hijaz
melodies, cinematic war percussion, stereo algorithmic reverb) + encodes with oggenc:
  1. maintheme.ogg              — "Balkan Signal '91 (Main Theme)" (96s, Main Menu)
  2. ygwar_adriatic_fog.ogg     — "Adriatic Fog" (96s, Peace Ambient)
  3. ygwar_belgrade_twilight.ogg— "Belgrade Twilight 1990" (92s, Tension)
  4. ygwar_sarajevo_siege.ogg   — "Sarajevo Under Siege" (96s, Dramatic War)
  5. ygwar_operation_storm.ogg  — "Operation Storm" (92s, Tactical War Drive)
  6. ygwar_gulf_horizon.ogg     — "Persian Gulf 1991" (92s, MENA / Desert War)

Also creates music/YGwar_radio.txt, music/YGwar_songs.asset, custom radio album cover
DDS (gfx/interface/topbar/musicplayer/ygwar_radio_cover.dds), interface/YGwar_radio.gfx,
and EN/RU song/station localisation.
"""
import os
import struct
import subprocess
import tempfile
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
from PIL import Image, ImageDraw, ImageFont

MOD_DIR = "/home/antigravity/repos/YGwar"
MUSIC_DIR = os.path.join(MOD_DIR, "music")
GFX_RADIO_DIR = os.path.join(MOD_DIR, "gfx", "interface", "topbar", "musicplayer")
INTERFACE_DIR = os.path.join(MOD_DIR, "interface")
LOC_EN = os.path.join(MOD_DIR, "localisation", "english")
LOC_RU = os.path.join(MOD_DIR, "localisation", "russian")

SR = 44100

def midi_to_hz(m):
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))

def lowpass(sig, cutoff_hz, order=4):
    sos = butter(order, min(cutoff_hz, SR * 0.45) / (SR * 0.5), btype="low", output="sos")
    return sosfilt(sos, sig)

def highpass(sig, cutoff_hz, order=2):
    sos = butter(order, max(20.0, cutoff_hz) / (SR * 0.5), btype="high", output="sos")
    return sosfilt(sos, sig)

def make_reverb_ir(rt60=2.2, seed=42):
    """Lush dark hall stereo impulse response for cinematic 1990s synth-strings."""
    rng = np.random.default_rng(seed)
    n = int(SR * rt60)
    t = np.arange(n, dtype=np.float32) / SR
    env = np.exp(-6.9 * t / rt60)
    ir_l = rng.standard_normal(n).astype(np.float32) * env
    ir_r = rng.standard_normal(n).astype(np.float32) * env
    # Darken reverb tail so it stays warm & atmospheric
    ir_l = lowpass(ir_l, 3200.0, 2)
    ir_r = lowpass(ir_r, 3000.0, 2)
    # Normalize energy
    norm = np.sqrt(np.mean(ir_l ** 2) * n) + 1e-6
    return ir_l / (norm * 2.2), ir_r / (norm * 2.2)

def apply_stereo_reverb(L, R, wet=0.34, rt60=2.1, seed=42):
    ir_l, ir_r = make_reverb_ir(rt60, seed)
    wl = fftconvolve(L, ir_l, mode="full")[:len(L)]
    wr = fftconvolve(R, ir_r, mode="full")[:len(R)]
    return (1.0 - wet) * L + wet * wl, (1.0 - wet) * R + wet * wr

def synth_pad_chord(notes, dur_s, cutoff=1150.0, detune_cents=9.0, attack=0.9, release=1.2, vol=0.22):
    """Warm detuned analog 1990s CS-80/Juno string pad chord (stereo)."""
    n = int(dur_s * SR)
    t = np.arange(n, dtype=np.float32) / SR
    L = np.zeros(n, dtype=np.float32)
    R = np.zeros(n, dtype=np.float32)
    det_ratios = [2 ** (-detune_cents / 1200.0), 1.0, 2 ** (detune_cents / 1200.0)]
    pans = [0.28, 0.50, 0.72]

    for midi in notes:
        f0 = midi_to_hz(midi)
        for dr, pan in zip(det_ratios, pans):
            f = f0 * dr
            # Band-limited rich saw-like harmonic sum (warm, zero aliasing)
            ph = 2.0 * np.pi * f * t
            w = (
                1.00 * np.sin(ph)
                + 0.52 * np.sin(2.0 * ph)
                + 0.30 * np.sin(3.0 * ph)
                + 0.18 * np.sin(4.0 * ph)
                + 0.10 * np.sin(5.0 * ph)
            )
            L += w * (1.0 - pan)
            R += w * pan

    # Slow chorus / filter sweep modulation
    lfo = 1.0 + 0.08 * np.sin(2.0 * np.pi * 0.22 * t)
    L = lowpass(L, cutoff, 3) * lfo
    R = lowpass(R, cutoff * 1.04, 3) * lfo

    # Smooth ADSR envelope
    env = np.ones(n, dtype=np.float32)
    na = min(int(attack * SR), n // 2)
    nr = min(int(release * SR), n // 2)
    if na > 0:
        env[:na] = np.sin(np.linspace(0, np.pi / 2, na)) ** 2
    if nr > 0:
        env[-nr:] *= np.cos(np.linspace(0, np.pi / 2, nr)) ** 2

    scale = vol / max(1.0, len(notes) * 1.7)
    return L * env * scale, R * env * scale

def synth_lead_note(midi, dur_s, timbre="strings", vol=0.22):
    """Expressive melodic lead (warm analog cello/strings, electric piano, or brass)."""
    n = int(dur_s * SR)
    t = np.arange(n, dtype=np.float32) / SR
    f0 = midi_to_hz(midi)
    # Gentle delayed vibrato
    vib_env = np.clip((t - 0.18) / 0.35, 0.0, 1.0)
    vib = 1.0 + 0.0042 * vib_env * np.sin(2.0 * np.pi * 5.2 * t)
    ph = 2.0 * np.pi * np.cumsum(f0 * vib) / SR

    if timbre == "bell":
        w = np.sin(ph) + 0.40 * np.sin(2.0 * ph) * np.exp(-3.5 * t) + 0.18 * np.sin(3.0 * ph) * np.exp(-6.0 * t)
        env = (1.0 - np.exp(-t / 0.012)) * np.exp(-t / max(0.35, dur_s * 0.65))
        w = lowpass(w, 3400.0, 2)
    elif timbre == "brass":
        w = (
            1.0 * np.sin(ph) + 0.72 * np.sin(2.0 * ph) + 0.50 * np.sin(3.0 * ph)
            + 0.32 * np.sin(4.0 * ph) + 0.18 * np.sin(5.0 * ph)
        )
        w = lowpass(w, 1650.0, 3)
        na = min(int(0.14 * SR), n // 2)
        nr = min(int(0.22 * SR), n // 2)
        env = np.ones(n, dtype=np.float32)
        if na > 0: env[:na] = np.linspace(0, 1, na)
        if nr > 0: env[-nr:] *= np.linspace(1, 0, nr)
    else:  # warm expressive cello / synth-lead
        w = (
            1.0 * np.sin(ph) + 0.55 * np.sin(2.0 * ph) + 0.32 * np.sin(3.0 * ph)
            + 0.16 * np.sin(4.0 * ph) + 0.08 * np.sin(5.0 * ph)
        )
        w = lowpass(w, 2100.0, 3)
        na = min(int(0.09 * SR), n // 2)
        nr = min(int(0.25 * SR), n // 2)
        env = np.ones(n, dtype=np.float32)
        if na > 0: env[:na] = np.sin(np.linspace(0, np.pi / 2, na))
        if nr > 0: env[-nr:] *= np.cos(np.linspace(0, np.pi / 2, nr)) ** 2

    return w * env * vol

def synth_sub_bass(midi, dur_s, pulse_hz=0.0, vol=0.28):
    n = int(dur_s * SR)
    t = np.arange(n, dtype=np.float32) / SR
    f = midi_to_hz(midi)
    ph = 2.0 * np.pi * f * t
    w = 0.85 * np.sin(ph) + 0.35 * np.sin(2.0 * ph) + 0.12 * np.sin(3.0 * ph)
    w = lowpass(w, 340.0, 3)
    if pulse_hz > 0:
        # 1990s tactical synth bass pulse
        beat_ph = (t * pulse_hz) % 1.0
        pulse = 0.38 + 0.62 * np.exp(-beat_ph * 4.5)
        w *= pulse
    na = min(int(0.06 * SR), n // 2)
    nr = min(int(0.15 * SR), n // 2)
    env = np.ones(n, dtype=np.float32)
    if na > 0: env[:na] = np.linspace(0, 1, na)
    if nr > 0: env[-nr:] *= np.linspace(1, 0, nr)
    return w * env * vol

def synth_kick(vol=0.38):
    n = int(0.32 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    freq = 44.0 + 95.0 * np.exp(-t / 0.032)
    ph = 2.0 * np.pi * np.cumsum(freq) / SR
    return np.sin(ph) * np.exp(-t / 0.095) * vol

def synth_tom(pitch_hz=110.0, vol=0.24):
    n = int(0.38 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    freq = pitch_hz + 38.0 * np.exp(-t / 0.04)
    ph = 2.0 * np.pi * np.cumsum(freq) / SR
    return np.sin(ph) * np.exp(-t / 0.14) * vol

def synth_snare_brush(rng, vol=0.14):
    n = int(0.22 * SR)
    t = np.arange(n, dtype=np.float32) / SR
    noise = rng.standard_normal(n).astype(np.float32)
    noise = highpass(lowpass(noise, 4800.0, 2), 900.0, 2)
    body = np.sin(2.0 * np.pi * 185.0 * t) * np.exp(-t / 0.04)
    return (noise * np.exp(-t / 0.065) * 0.7 + body * 0.3) * vol

def mix_into(buf, chunk, start_sample):
    if start_sample >= len(buf):
        return
    end = min(len(buf), start_sample + len(chunk))
    buf[start_sample:end] += chunk[:end - start_sample]

def compose_track(spec):
    """Compose a full multi-section stereo track (~90s) from a structured musical specification."""
    bpm = spec["bpm"]
    beat_s = 60.0 / bpm
    bar_s = beat_s * 4.0
    chords = spec["chords"]       # list of (bass_midi, [chord_midis])
    melody = spec["melody"]       # list of (bar_offset_beats, dur_beats, midi, timbre)
    repeats = spec["repeats"]     # number of chord cycles
    cycle_bars = len(chords)
    total_bars = cycle_bars * repeats + 1
    total_s = total_bars * bar_s
    N = int(total_s * SR)

    L = np.zeros(N, dtype=np.float32)
    R = np.zeros(N, dtype=np.float32)
    rng = np.random.default_rng(spec["seed"])

    kick = synth_kick(spec.get("kick_vol", 0.36))
    tom_lo = synth_tom(92.0, 0.22)
    tom_hi = synth_tom(138.0, 0.18)

    for cyc in range(repeats):
        # Dynamic arc: Intro (soft) -> Build -> Climax -> Outro
        intensity = [0.55, 0.82, 1.0, 0.72][min(cyc, 3)]
        for bi, (bass_m, c_notes) in enumerate(chords):
            bar_idx = cyc * cycle_bars + bi
            t0 = int(bar_idx * bar_s * SR)

            # Warm analog pad chord
            cutoff = spec["pad_cutoff"] * (0.75 + 0.35 * intensity)
            pL, pR = synth_pad_chord(
                c_notes, bar_s * 1.15, cutoff=cutoff,
                detune_cents=spec.get("detune", 9.0),
                vol=0.22 * (0.85 + 0.20 * intensity),
            )
            mix_into(L, pL, t0)
            mix_into(R, pR, t0)

            # Deep sub-bass (with optional 1990s tactical 8th-note pulse on middle cycles)
            pulse = (2.0 / beat_s) if (spec.get("bass_pulse") and cyc >= 1) else 0.0
            b_wave = synth_sub_bass(bass_m, bar_s * 1.03, pulse_hz=pulse, vol=0.26 * intensity)
            mix_into(L, b_wave, t0)
            mix_into(R, b_wave, t0)

            # Gentle arpeggiated texture on cycles 1+
            if spec.get("arp") and cyc >= 1:
                arp_notes = c_notes + [c_notes[1] + 12]
                for step in range(8):
                    st = t0 + int(step * (beat_s * 0.5) * SR)
                    an = arp_notes[step % len(arp_notes)]
                    aw = synth_lead_note(an, beat_s * 0.65, timbre="bell", vol=0.075 * intensity)
                    pan = 0.32 if (step % 2 == 0) else 0.68
                    mix_into(L, aw * (1.0 - pan), st)
                    mix_into(R, aw * pan, st)

            # Cinematic percussion (active from cycle 1 in war/tension tracks)
            perc = spec.get("perc", "none")
            if perc == "war" and cyc >= 1:
                for b_step in (0.0, 1.5, 2.0, 3.0):
                    st = t0 + int(b_step * beat_s * SR)
                    mix_into(L, kick * intensity, st)
                    mix_into(R, kick * intensity, st)
                for b_step in (1.0, 3.0):
                    st = t0 + int(b_step * beat_s * SR)
                    sn = synth_snare_brush(rng, 0.14 * intensity)
                    mix_into(L, sn * 0.9, st)
                    mix_into(R, sn * 1.1, st)
                if bi % 2 == 1:
                    mix_into(L, tom_lo * intensity, t0 + int(3.5 * beat_s * SR))
                    mix_into(R, tom_hi * intensity, t0 + int(3.75 * beat_s * SR))
            elif perc == "march" and cyc >= 1:
                for b_step in (0.0, 2.0):
                    st = t0 + int(b_step * beat_s * SR)
                    mix_into(L, kick * 0.85 * intensity, st)
                    mix_into(R, kick * 0.85 * intensity, st)
                for b_step in (1.0, 2.5, 3.5):
                    st = t0 + int(b_step * beat_s * SR)
                    mix_into(L, tom_lo * 0.7 * intensity, st)
                    mix_into(R, tom_lo * 0.7 * intensity, st)
            elif perc == "desert" and cyc >= 1:
                for b_step in (0.0, 1.5, 2.5):
                    st = t0 + int(b_step * beat_s * SR)
                    mix_into(L, kick * 0.9 * intensity, st)
                    mix_into(R, kick * 0.9 * intensity, st)
                for b_step in (0.75, 2.0, 3.25):
                    st = t0 + int(b_step * beat_s * SR)
                    mix_into(L, tom_hi * 0.85 * intensity, st)
                    mix_into(R, tom_lo * 0.85 * intensity, st)

        # Melody phrase on cycles 1..repeats-1 (and gentle motif on cycle 0 for main theme)
        if cyc >= 1 or spec.get("melody_from_start"):
            cyc_t0 = int(cyc * cycle_bars * bar_s * SR)
            m_scale = 0.70 if cyc == 0 else (1.0 if cyc in (1, 2) else 0.80)
            for off_b, dur_b, m_note, timbre in melody:
                st = cyc_t0 + int(off_b * beat_s * SR)
                mw = synth_lead_note(m_note, dur_b * beat_s * 1.08, timbre=timbre, vol=0.22 * m_scale)
                pan = 0.44 if timbre == "strings" else 0.56
                mix_into(L, mw * (1.0 - pan) * 1.35, st)
                mix_into(R, mw * pan * 1.35, st)

    # Final resolving tail chord
    tail_t0 = int(repeats * cycle_bars * bar_s * SR)
    b0, c0 = chords[0]
    pL, pR = synth_pad_chord(c0, bar_s * 0.95, cutoff=850.0, attack=0.4, release=bar_s * 0.7, vol=0.20)
    mix_into(L, pL, tail_t0)
    mix_into(R, pR, tail_t0)

    # Lush stereo concert-hall reverb + gentle mastering limiter & fade-in/out
    L, R = apply_stereo_reverb(L, R, wet=spec.get("wet", 0.34), rt60=spec.get("rt60", 2.2), seed=spec["seed"] + 7)
    L = highpass(L, 28.0, 2)
    R = highpass(R, 28.0, 2)

    # Smooth 1.2s fade in, 2.5s fade out
    fi = int(1.2 * SR)
    fo = int(2.5 * SR)
    L[:fi] *= np.linspace(0, 1, fi)
    R[:fi] *= np.linspace(0, 1, fi)
    L[-fo:] *= np.linspace(1, 0, fo)
    R[-fo:] *= np.linspace(1, 0, fo)

    # Soft-clip + normalize to -1.5 dBFS (clean, warm, zero distortion)
    peak = max(float(np.max(np.abs(L))), float(np.max(np.abs(R))), 1e-6)
    target = 0.84
    L = np.tanh((L / peak) * 1.15) / np.tanh(1.15) * target
    R = np.tanh((R / peak) * 1.15) / np.tanh(1.15) * target
    stereo = np.stack([L, R], axis=-1)
    return (np.clip(stereo, -1.0, 1.0) * 32767.0).astype(np.int16)

def encode_ogg(stereo_i16, out_ogg, title):
    os.makedirs(os.path.dirname(out_ogg), exist_ok=True)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        wav_path = tf.name
    try:
        wavfile.write(wav_path, SR, stereo_i16)
        subprocess.run(
            ["oggenc", "-Q", "-q", "4", "-t", title, "-a", "YGwar OST", "-o", out_ogg, wav_path],
            check=True,
        )
    finally:
        if os.path.exists(wav_path):
            os.remove(wav_path)

TRACKS = [
    # 1. Main Theme: Balkan Signal '91 (D harmonic minor, majestic & haunting 90s broadcast synth-strings)
    dict(
        filename="maintheme.ogg",
        song_id="maintheme",
        en="Balkan Signal '91 (Main Theme)",
        ru="Балканский сигнал ’91 (Главная тема)",
        bpm=84, repeats=4, seed=1991, pad_cutoff=1250.0, bass_pulse=True, arp=True,
        perc="march", melody_from_start=True, wet=0.38, rt60=2.4,
        # Dm -> Bb -> Gm -> A7 (Balkan/Slavic iconic tragic progression)
        chords=[
            (38, [50, 57, 62, 65]),
            (34, [46, 53, 58, 62]),
            (43, [55, 58, 62, 67]),
            (45, [57, 61, 64, 69]),
            (38, [50, 57, 62, 65]),
            (41, [53, 57, 60, 65]),
            (43, [55, 58, 62, 67]),
            (45, [57, 61, 64, 67]),
        ],
        melody=[
            (0.0, 2.5, 62, "strings"), (2.5, 1.5, 65, "strings"),
            (4.0, 2.0, 69, "strings"), (6.0, 2.0, 70, "strings"),
            (8.0, 2.5, 67, "strings"), (10.5, 1.5, 65, "strings"),
            (12.0, 3.5, 64, "brass"),
            (16.0, 2.0, 62, "strings"), (18.0, 2.0, 69, "strings"),
            (20.0, 2.5, 72, "strings"), (22.5, 1.5, 70, "strings"),
            (24.0, 2.0, 67, "strings"), (26.0, 2.0, 65, "strings"),
            (28.0, 2.0, 61, "brass"), (30.0, 2.0, 62, "strings"),
        ],
        chance_block="factor = 1",
    ),
    # 2. Peace Ambient: Adriatic Fog (E natural minor, meditative warm pads & bells)
    dict(
        filename="ygwar_adriatic_fog.ogg",
        song_id="ygwar_adriatic_fog",
        en="Adriatic Fog",
        ru="Туман над Адриатикой",
        bpm=72, repeats=4, seed=1990, pad_cutoff=980.0, bass_pulse=False, arp=True,
        perc="none", melody_from_start=False, wet=0.45, rt60=2.8,
        chords=[
            (40, [52, 59, 64, 67]),
            (36, [48, 55, 60, 64]),
            (43, [55, 59, 62, 67]),
            (38, [50, 57, 62, 66]),
            (40, [52, 59, 64, 67]),
            (45, [57, 60, 64, 69]),
            (36, [48, 55, 60, 64]),
            (47, [54, 59, 63, 66]),
        ],
        melody=[
            (0.0, 3.0, 71, "bell"), (3.0, 1.0, 67, "bell"),
            (4.0, 3.5, 64, "strings"),
            (8.0, 2.0, 67, "bell"), (10.0, 2.0, 69, "bell"),
            (12.0, 3.5, 66, "strings"),
            (16.0, 2.5, 71, "strings"), (18.5, 1.5, 74, "strings"),
            (20.0, 3.5, 72, "strings"),
            (24.0, 2.0, 67, "bell"), (26.0, 2.0, 64, "bell"),
            (28.0, 3.5, 66, "strings"),
        ],
        chance_block="factor = 2\n\t\tmodifier = { factor = 0.25 has_war = yes }",
    ),
    # 3. High Tension: Belgrade Twilight 1990 (C minor pulsing 90s cold-war synth thriller)
    dict(
        filename="ygwar_belgrade_twilight.ogg",
        song_id="ygwar_belgrade_twilight",
        en="Belgrade Twilight 1990",
        ru="Белградские сумерки 1990",
        bpm=94, repeats=4, seed=1992, pad_cutoff=1150.0, bass_pulse=True, arp=True,
        perc="march", melody_from_start=False, wet=0.35, rt60=2.1,
        chords=[
            (36, [48, 55, 60, 63]),
            (44, [56, 60, 63, 68]),
            (41, [53, 56, 60, 65]),
            (43, [55, 59, 62, 67]),
            (36, [48, 55, 60, 63]),
            (39, [51, 55, 58, 63]),
            (41, [53, 56, 60, 65]),
            (43, [55, 59, 62, 65]),
        ],
        melody=[
            (0.0, 2.0, 67, "strings"), (2.0, 2.0, 63, "strings"),
            (4.0, 3.0, 68, "strings"), (7.0, 1.0, 67, "strings"),
            (8.0, 2.5, 65, "strings"), (10.5, 1.5, 63, "strings"),
            (12.0, 3.5, 62, "brass"),
            (16.0, 2.0, 72, "strings"), (18.0, 2.0, 70, "strings"),
            (20.0, 3.0, 67, "strings"), (23.0, 1.0, 63, "strings"),
            (24.0, 2.5, 65, "brass"), (26.5, 1.5, 63, "brass"),
            (28.0, 3.5, 62, "brass"),
        ],
        chance_block="factor = 2",
    ),
    # 4. Dramatic War: Sarajevo Under Siege (A harmonic minor tragic strings + heavy war pulse)
    dict(
        filename="ygwar_sarajevo_siege.ogg",
        song_id="ygwar_sarajevo_siege",
        en="Sarajevo Under Siege",
        ru="Осаждённое Сараево",
        bpm=88, repeats=4, seed=1993, pad_cutoff=1300.0, bass_pulse=True, arp=False,
        perc="war", melody_from_start=True, wet=0.40, rt60=2.4,
        chords=[
            (45, [57, 60, 64, 69]),
            (41, [53, 57, 60, 65]),
            (38, [50, 53, 57, 62]),
            (40, [52, 56, 59, 64]),
            (45, [57, 60, 64, 69]),
            (43, [55, 59, 62, 67]),
            (41, [53, 57, 60, 65]),
            (40, [52, 56, 59, 62]),
        ],
        melody=[
            (0.0, 3.0, 69, "strings"), (3.0, 1.0, 72, "strings"),
            (4.0, 2.5, 71, "strings"), (6.5, 1.5, 69, "strings"),
            (8.0, 3.0, 65, "strings"), (11.0, 1.0, 64, "strings"),
            (12.0, 3.5, 68, "brass"),
            (16.0, 2.0, 69, "brass"), (18.0, 2.0, 72, "brass"),
            (20.0, 2.5, 74, "strings"), (22.5, 1.5, 72, "strings"),
            (24.0, 2.5, 69, "strings"), (26.5, 1.5, 65, "strings"),
            (28.0, 3.5, 64, "brass"),
        ],
        chance_block="factor = 1\n\t\tmodifier = { factor = 3 has_war = yes }",
    ),
    # 5. Intense War Drive: Operation Storm (E minor fast tactical percussion & brass)
    dict(
        filename="ygwar_operation_storm.ogg",
        song_id="ygwar_operation_storm",
        en="Operation Storm",
        ru="Операция «Буря»",
        bpm=108, repeats=4, seed=1995, pad_cutoff=1450.0, bass_pulse=True, arp=True,
        perc="war", melody_from_start=False, wet=0.30, rt60=1.8,
        chords=[
            (40, [52, 55, 59, 64]),
            (40, [52, 55, 59, 64]),
            (36, [48, 52, 55, 60]),
            (38, [50, 54, 57, 62]),
            (40, [52, 55, 59, 64]),
            (43, [55, 59, 62, 67]),
            (36, [48, 52, 55, 60]),
            (47, [54, 59, 63, 66]),
        ],
        melody=[
            (0.0, 1.5, 64, "brass"), (1.5, 1.5, 67, "brass"), (3.0, 1.0, 71, "brass"),
            (4.0, 3.5, 71, "brass"),
            (8.0, 2.0, 72, "strings"), (10.0, 2.0, 71, "strings"),
            (12.0, 3.5, 69, "brass"),
            (16.0, 1.5, 64, "brass"), (17.5, 1.5, 67, "brass"), (19.0, 1.0, 71, "brass"),
            (20.0, 2.5, 74, "brass"), (22.5, 1.5, 71, "brass"),
            (24.0, 2.0, 72, "strings"), (26.0, 2.0, 67, "strings"),
            (28.0, 3.5, 66, "brass"),
        ],
        chance_block="factor = 0.5\n\t\tmodifier = { factor = 4 has_war = yes }",
    ),
    # 6. Middle East / Desert War: Persian Gulf 1991 (D Hijaz Phrygian dominant mode + desert drums)
    dict(
        filename="ygwar_gulf_horizon.ogg",
        song_id="ygwar_gulf_horizon",
        en="Persian Gulf 1991",
        ru="Персидский залив 1991",
        bpm=96, repeats=4, seed=1994, pad_cutoff=1350.0, bass_pulse=True, arp=True,
        perc="desert", melody_from_start=True, wet=0.36, rt60=2.2,
        # D Hijaz (D, Eb, F#, G, A, Bb, C): D -> Eb -> Cm -> D
        chords=[
            (38, [50, 54, 57, 62]),
            (39, [51, 55, 58, 63]),
            (38, [50, 54, 57, 62]),
            (43, [55, 58, 62, 67]),
            (38, [50, 54, 57, 62]),
            (39, [51, 55, 58, 63]),
            (36, [48, 51, 55, 60]),
            (38, [50, 54, 57, 62]),
        ],
        melody=[
            (0.0, 2.0, 62, "strings"), (2.0, 1.0, 63, "strings"), (3.0, 1.0, 66, "strings"),
            (4.0, 2.5, 67, "strings"), (6.5, 1.5, 66, "strings"),
            (8.0, 2.0, 63, "strings"), (10.0, 2.0, 62, "strings"),
            (12.0, 3.5, 67, "brass"),
            (16.0, 2.0, 69, "strings"), (18.0, 1.0, 70, "strings"), (19.0, 1.0, 69, "strings"),
            (20.0, 2.5, 67, "strings"), (22.5, 1.5, 66, "strings"),
            (24.0, 2.0, 63, "brass"), (26.0, 2.0, 66, "brass"),
            (28.0, 3.5, 62, "strings"),
        ],
        chance_block="factor = 1\n\t\tmodifier = { factor = 3 has_war = yes }",
    ),
]

def save_dds_argb32(img_rgba: Image.Image, out_path: str):
    img = img_rgba.convert("RGBA")
    w, h = img.size
    arr = np.array(img, dtype=np.uint8)
    bgra = arr[:, :, [2, 1, 0, 3]].tobytes()
    header = struct.pack(
        "<7I11I8I5I",
        124, 0x1 | 0x2 | 0x4 | 0x8 | 0x1000, h, w, w * 4, 0, 0,
        *([0] * 11),
        32, 0x1 | 0x40, 0, 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000,
        0x1000, 0, 0, 0, 0
    )
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(b"DDS " + header + bgra)

def build_radio_cover_dds():
    """Create a sleek 152x152 Cold-Steel & Warm Amber 'Balkan Signal 91' album art DDS."""
    W, H = 152, 152
    img = Image.new("RGBA", (W, H), (14, 34, 44, 255))
    draw = ImageDraw.Draw(img)
    # Radial teal-to-amber glow background
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt((xx - 76) ** 2 + (yy - 68) ** 2) / 90.0
    bg = np.zeros((H, W, 4), dtype=np.uint8)
    bg[:, :, 0] = np.clip(18 + 90 * np.exp(-d * 2.1), 0, 255)
    bg[:, :, 1] = np.clip(40 + 62 * np.exp(-d * 1.9), 0, 255)
    bg[:, :, 2] = np.clip(54 + 34 * np.exp(-d * 2.2), 0, 255)
    bg[:, :, 3] = 255
    bg[1::3, :, :3] = (bg[1::3, :, :3] * 0.91).astype(np.uint8)
    img = Image.fromarray(bg, mode="RGBA")
    draw = ImageDraw.Draw(img)

    # Radio signal arcs + broadcast tower
    amber = (242, 174, 68, 255)
    steel = (96, 168, 188, 220)
    for r in (22, 36, 50):
        draw.arc([76 - r, 58 - r, 76 + r, 58 + r], start=210, end=330, fill=amber, width=2)
    draw.polygon([(76, 58), (64, 108), (88, 108)], outline=steel)
    draw.line([(68, 90), (84, 90)], fill=steel, width=2)
    draw.line([(71, 76), (81, 76)], fill=steel, width=2)
    draw.ellipse([72, 54, 80, 62], fill=amber)

    # Crisp dossier border & title
    draw.rectangle([2, 2, W - 3, H - 3], outline=(52, 98, 114, 255), width=2)
    try:
        f1 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
        f2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 10)
    except Exception:
        f1 = f2 = ImageFont.load_default()
    draw.text((17, 114), "YGWAR FM '91", fill=amber, font=f1)
    draw.text((22, 132), "BALKAN SIGNAL OST", fill=(185, 214, 224, 255), font=f2)

    # HOI4 music station buttons expect 2 horizontal frames (off / on)
    dim = Image.fromarray(np.clip(np.array(img, dtype=np.float32) * np.array([0.62, 0.65, 0.72, 1.0]), 0, 255).astype(np.uint8), mode="RGBA")
    sheet = Image.new("RGBA", (W * 2, H), (0, 0, 0, 0))
    sheet.paste(dim, (0, 0))
    sheet.paste(img, (W, 0))

    out_path = os.path.join(GFX_RADIO_DIR, "ygwar_radio_cover.dds")
    save_dds_argb32(sheet, out_path)

def main():
    os.makedirs(MUSIC_DIR, exist_ok=True)
    os.makedirs(INTERFACE_DIR, exist_ok=True)

    asset_lines = []
    radio_lines = ['music_station = "YGwar_radio"', ""]
    en_lines = ['l_english:', ' YGwar_radio_TITLE:0 "YGwar: Balkan Signal \'91 OST"']
    ru_lines = ['l_russian:', ' YGwar_radio_TITLE:0 "YGwar: Балканский сигнал ’91 (OST)"']

    total_kb = 0
    for tr in TRACKS:
        wav = compose_track(tr)
        ogg_path = os.path.join(MUSIC_DIR, tr["filename"])
        encode_ogg(wav, ogg_path, tr["en"])
        kb = os.path.getsize(ogg_path) / 1024.0
        total_kb += kb
        dur = len(wav) / SR
        print(f"  Composed {tr['filename']}: {dur:.1f}s, {kb:.0f} KB")

        asset_lines.append("music = {")
        asset_lines.append(f'\tname = "{tr["song_id"]}"')
        asset_lines.append(f'\tfile = "{tr["filename"]}"')
        asset_lines.append("\tvolume = 0.72")
        asset_lines.append("}")
        asset_lines.append("")

        radio_lines.append("music = {")
        radio_lines.append(f'\tsong = "{tr["song_id"]}"')
        radio_lines.append("\tchance = {")
        radio_lines.append(f"\t\t{tr['chance_block']}")
        radio_lines.append("\t}")
        radio_lines.append("}")
        radio_lines.append("")

        en_lines.append(f' {tr["song_id"]}:0 "{tr["en"]}"')
        ru_lines.append(f' {tr["song_id"]}:0 "{tr["ru"]}"')

    with open(os.path.join(MUSIC_DIR, "YGwar_songs.asset"), "w", encoding="utf-8") as f:
        f.write("\n".join(asset_lines))
    with open(os.path.join(MUSIC_DIR, "YGwar_radio.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(radio_lines))

    build_radio_cover_dds()
    with open(os.path.join(INTERFACE_DIR, "YGwar_radio.gfx"), "w", encoding="utf-8") as f:
        f.write("""spriteTypes = {
\tspriteType = {
\t\tname = "GFX_YGwar_radio_album_art"
\t\ttexturefile = "gfx/interface/topbar/musicplayer/ygwar_radio_cover.dds"
\t\tnoOfFrames = 2
\t}
}
""")

    with open(os.path.join(LOC_EN, "YGwar_music_l_english.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(en_lines) + "\n")
    with open(os.path.join(LOC_RU, "YGwar_music_l_russian.yml"), "w", encoding="utf-8-sig") as f:
        f.write("\n".join(ru_lines) + "\n")

    print(f"Built YGwar 1990s OST ({len(TRACKS)} stereo Ogg Vorbis tracks, {total_kb/1024:.1f} MB total) + Radio Station & cover art.")

if __name__ == "__main__":
    main()
