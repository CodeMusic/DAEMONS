#!/usr/bin/env python3
"""T-614 trial: a verse's quote SUNG over its own music, a syllable on each note. DRAFT, for the user's ear.

    python3 tools/gensung.py [OUT_DIR] [NAME ...]     # default audio/drafts/t614_sung, ROVERCUB TANGENT PENPHIN

The user (2026-11-23): "if you click to play the full song, the quote is read like lyrics of the music while the music
plays ... sung in a way that it flows with the music as real lyrics". Each verse is already set to its quote a note a
syllable (tools/genverses.py), so this sings it with nothing but what the machine has -- no singing model, no service:
  1. each word is spoken alone in a Kokoro voice (tools/bookaudio.py's), respelled first (daymon, bookaudio.speakable)
  2. cut into as many syllables as notes it is set to, at its quietest frames near an even split
  3. each syllable's own pitch found (librosa's pyin), then moved onto its note and stretched to the note's sounding
     length (rubberband, formants kept: --pitch, --time, -F)
  4. laid on the note's onset over the verse's own harp and bass (gensongs.render), the voice above it
Two takes a line: A SUNG (as above) and B SPOKEN IN RHYTHM (the same words on the same onsets, stretched to fit but
at their own pitch -- the ticket's fallback). Writes NAME_sung.mp3, NAME_spoken.mp3, sampler.mp3 and SAMPLER.txt.
"""
import os, subprocess, sys, tempfile
import numpy as np, soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gensongs as g
import genverses as v

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "audio", "drafts", "t614_sung")
VOICE = "friend"          # bookaudio's: warm, encouraging (THE COMPANION's); a trial voice, not a pick
HARP_LEVEL, VOICE_LEVEL = 0.55, 0.85


def kokoro():
    import bookaudio as ba
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(ba.KOKORO, "kokoro-v1.0.onnx"), os.path.join(ba.KOKORO, "voices-v1.0.bin"))
    vo = ba.VOICES[VOICE]
    tot = sum(vo["blend"].values())
    style = sum(k.get_voice_style(n) * (w / tot) for n, w in vo["blend"].items()).astype(np.float32)
    def say(text):
        y, sr = k.create(ba.speakable(text), voice=style, speed=vo.get("speed", 1.0), lang="en-us")
        return np.asarray(y, dtype=np.float32), sr
    return say


def trim(y, sr):
    import librosa
    t, _ = librosa.effects.trim(y, top_db=35)
    return t if len(t) > sr // 50 else y


def cut(y, sr, n):
    """n syllables: an even split, each cut moved to the quietest 10 ms frame within 60 ms of it."""
    if n <= 1:
        return [y]
    hop = sr // 100
    env = np.array([np.sqrt(np.mean(y[i:i + hop] ** 2)) for i in range(0, max(1, len(y) - hop), hop)])
    cuts = []
    for k in range(1, n):
        c = int(len(env) * k / n)
        lo, hi = max(1, c - 6), min(len(env) - 1, c + 6)
        cuts.append((lo + int(np.argmin(env[lo:hi]))) * hop if hi > lo else c * hop)
    edges = [0] + sorted(cuts) + [len(y)]
    return [y[a:b] for a, b in zip(edges, edges[1:]) if b > a] or [y]


def own_midi(seg, sr):
    import librosa
    try:
        f0, voiced, _ = librosa.pyin(seg, fmin=70, fmax=500, sr=sr, frame_length=1024)
        f = f0[voiced & ~np.isnan(f0)]
        return float(librosa.hz_to_midi(np.median(f))) if len(f) else None
    except Exception:
        return None


def rubberband(seg, sr, ratio, semis):
    with tempfile.TemporaryDirectory() as d:
        a, b = os.path.join(d, "a.wav"), os.path.join(d, "b.wav")
        sf.write(a, seg, sr)
        cmd = ["rubberband", "-q", "-F", "-t", "%.4f" % ratio]
        if semis:
            cmd += ["-p", "%.3f" % semis]
        subprocess.run(cmd + [a, b], check=True, capture_output=True)
        y, _ = sf.read(b, dtype="float32")
    return y if y.ndim == 1 else y.mean(axis=1)


def take(name, sung, say, parts, words, sp):
    import librosa
    k = g.by_name(sp, name)
    p = parts[k]
    sec = 60 / p["bpm"]
    onsets, t = [], 0.0
    for m, b, _ in p["notes"]:
        onsets.append((t, min(b, g.NOTE_RING) * sec * 0.92, m))
        t += b * sec
    music = g.render([p], [1.0]) * HARP_LEVEL                       # 22050, the verse whole
    voice = np.zeros(len(music) + g.SR * 2, dtype=np.float32)
    ws = words.get(k) or words.get(int(k))
    for word, first in ws:
        n = len(v.split_syllables("".join(c for c in word if c.isalpha() or c == "'") or "a"))
        y, sr = say(word.strip(".,;:!?\"'“”-"))
        y = trim(y, sr)
        for j, seg in enumerate(cut(y, sr, n)):
            idx = first + j
            if idx >= len(onsets) or len(seg) < sr // 100:
                continue
            at, dur, midi = onsets[idx]
            ratio = max(0.25, min(6.0, dur * sr / len(seg)))
            semis = 0.0
            if sung:
                mine = own_midi(seg, sr)
                if mine is not None:
                    semis = midi - mine
                    while semis > 7:                                # the nearest octave of the note, not a squeak
                        semis -= 12
                    while semis < -7:
                        semis += 12
            z = rubberband(seg, sr, ratio, semis)
            z = librosa.resample(z, orig_sr=sr, target_sr=g.SR)
            fade = min(len(z) // 4, g.SR // 100)
            if fade:
                z[:fade] *= np.linspace(0, 1, fade)
                z[-fade:] *= np.linspace(1, 0, fade)
            a = int(at * g.SR)
            voice[a:a + len(z)] += z[:len(voice) - a]
    if np.abs(voice).max():
        voice = voice / np.abs(voice).max() * VOICE_LEVEL
    mix = np.zeros(max(len(music), len(voice)), dtype=np.float32)
    mix[:len(music)] += music
    mix[:len(voice)] += voice
    return mix / (np.abs(mix).max() or 1) * 0.9, " ".join(w for w, _ in ws)


def main():
    a = list(sys.argv[1:])
    out = a.pop(0) if a and not a[0].isupper() else OUT
    names = a or ["ROVERCUB", "TANGENT", "PENPHIN"]
    os.makedirs(out, exist_ok=True)
    sp, paths, parts = g.build()
    words, _ = v.words_for_forms(sp, paths)
    say = kokoro()
    pieces, notes = [], []
    for name in names:
        for sung, label in ((True, "sung"), (False, "spoken")):
            y, text = take(name, sung, say, parts, words, sp)
            g.mp3(os.path.join(out, "%s_%s.mp3" % (name.lower(), label)), y)
            pieces += [y, np.zeros(g.SR, dtype=np.float32)]
            notes.append("%s, %s: %s" % (name, "A sung" if sung else "B spoken in rhythm", text))
            print("  %s %s" % (name, label))
    g.mp3(os.path.join(out, "sampler.mp3"), np.concatenate(pieces))
    with open(os.path.join(out, "SAMPLER.txt"), "w") as f:
        f.write("T-614 trial, DRAFT: each verse's quote over its own music, a syllable on each note.\n"
                "Voice: Kokoro '%s' (bookaudio.py), respelled first. A: SUNG -- each syllable moved onto its note "
                "and stretched to it (rubberband, formants kept). B: SPOKEN IN RHYTHM -- the same, at the voice's own "
                "pitch. Nothing but this machine; no singing model.\n\nsampler.mp3, in order (a second between):\n  "
                % VOICE + "\n  ".join(notes) + "\n")
    print("  " + os.path.join(out, "sampler.mp3"))


if __name__ == "__main__":
    main()
