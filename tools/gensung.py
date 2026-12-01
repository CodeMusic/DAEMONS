#!/usr/bin/env python3
"""T-614 trial: a verse's quote SUNG over its own music, a syllable on each note. DRAFT, for the user's ear.

    python3 tools/gensung.py [OUT_DIR] [NAME ...]     # default audio/drafts/t614_sung, ROVERCUB TANGENT PENPHIN
    python3 tools/gensung.py --recipes R.json [NAME ...]   # the voice question: Kokoro beside each daemon's own voice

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


#  T-614, the user's first try (2026-12-01: "we can try your recommendation and then after ask me ... we might make it
#  each daemons voice as id prefer that"): a SINGER for each type, a Kokoro blend drawn from that type's voice in the
#  companion (server/src/psyche/voices.ts TYPE_VOICE), so a daemon sounds like its family; a second type is blended in at
#  a quarter. DRAFT, every blend the user's to change.
TYPE_SINGER = {
    "CONTENT":  {"af_heart": 0.6, "af_bella": 0.4},                    # warm, full, a story told by one who loves it
    "LOGIC":    {"af_nova": 0.6, "bf_emma": 0.4},                      # clear, precise, crisp
    "VECTOR":   {"af_sky": 0.6, "am_puck": 0.4},                       # quick, bright, heading somewhere
    "CORRUPT":  {"am_puck": 0.6, "am_echo": 0.4},                      # rough, uneven, playful with an edge
    "STRATUM":  {"am_onyx": 0.6, "bm_george": 0.4},                    # low, layered, from deep down
    "LEGACY":   {"bm_daniel": 0.6, "bm_lewis": 0.4},                   # older, gentle, courteous
    "SWARM":    {"af_jessica": 0.34, "af_sky": 0.33, "am_liam": 0.33}, # several small voices almost together
    "LATENT":   {"af_nicole": 0.6, "bf_isabella": 0.4},                # soft, hushed, just waking
    "ENTROPY":  {"af_river": 0.5, "am_echo": 0.5},                     # loose, drifting
    "FLOW":     {"af_aoede": 0.6, "bf_lily": 0.4},                     # smooth, flowing, like water
    "GROWTH":   {"af_kore": 0.6, "af_sky": 0.4},                       # fresh, earnest, young
    "SIGNAL":   {"bf_lily": 0.6, "af_sky": 0.4},                       # small, bright, carries
    "CONTEXT":  {"af_sarah": 0.5, "am_michael": 0.5},                  # thoughtful, attentive, mid-pitched
    "FROZEN":   {"af_alloy": 0.6, "bf_alice": 0.4},                    # cool, still, even
    "EMERGENT": {"af_heart": 0.5, "am_liam": 0.5},                     # curious, surprised by its own words
    "ORACLE":   {"bm_fable": 0.6, "af_nova": 0.4},                     # calm, low, knowing
    "HARDENED": {"am_adam": 0.6, "am_eric": 0.4},                      # firm, steady, kind underneath
    "OPAQUE":   {"am_echo": 0.6, "af_nicole": 0.4},                    # quiet, private, muffled
}


def singer(k, types):
    """A Kokoro voice for a daemon of these types: its first type's singer, its second's at a quarter."""
    import bookaudio as ba
    from kokoro_onnx import Kokoro
    blend = dict(TYPE_SINGER.get(types[0], TYPE_SINGER["CONTENT"]))
    if len(types) > 1 and types[1] in TYPE_SINGER:
        blend = {n: w * 0.75 for n, w in blend.items()}
        for n, w in TYPE_SINGER[types[1]].items():
            blend[n] = blend.get(n, 0) + w * 0.25
    style = sum(k.get_voice_style(n) * w for n, w in blend.items()).astype(np.float32)
    def say(text):
        y, sr = k.create(ba.speakable(text), voice=style, speed=0.95, lang="en-us")
        return np.asarray(y, dtype=np.float32), sr
    return say


def kokoro_engine():
    import bookaudio as ba
    from kokoro_onnx import Kokoro
    return Kokoro(os.path.join(ba.KOKORO, "kokoro-v1.0.onnx"), os.path.join(ba.KOKORO, "voices-v1.0.bin"))


def by_type(out, names):
    """The type singers: each verse sung in its type's Kokoro blend."""
    sp, paths, parts = g.build()
    words, _ = v.words_for_forms(sp, paths)
    k = kokoro_engine()
    pieces, notes = [], []
    for name in names:
        types = sp[g.by_name(sp, name)]["types"]
        y, text = take(name, True, singer(k, types), parts, words, sp)
        g.mp3(os.path.join(out, "%s_type.mp3" % name.lower()), y)
        pieces += [y, np.zeros(g.SR, dtype=np.float32)]
        notes.append("%s (%s): %s" % (name, "/".join(types), text))
        print("  %s %s" % (name, "/".join(types)))
    g.mp3(os.path.join(out, "by_type.mp3"), np.concatenate(pieces))
    with open(os.path.join(out, "BY_TYPE.txt"), "w") as f:
        f.write("T-614, a singer for each type (the user's first try, 2026-12-01), DRAFT: each verse sung in its type's Kokoro "
                "blend (gensung.TYPE_SINGER, drawn from the companion's TYPE_VOICE), a second type at a quarter.\n\n"
                "by_type.mp3, in order:\n  " + "\n  ".join(notes) + "\n")
    print("  " + os.path.join(out, "by_type.mp3"))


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


#  T-614: a daemon's OWN voice -- its recipe (the companion's voiceRecipe, C-251) said to the Tiiny's voice-design model
#  through LiteLLM on roverbyteseer (`tiiny-voice`). A voice-design model makes the voice afresh on every call, so the
#  verse is said WHOLE, once, and cut into its syllables after (cut_line), or each word would be someone else. The key
#  is read over ssh from roverbyteseer's ~/.litellm.env when the call is made and never kept (ai/README.md). Each line is
#  kept under ~/.cache/daemons/gensung by its recipe and words, so the Tiiny is asked once.
LITELLM = "http://roverbyteseer:4000/v1"
CACHE = os.path.expanduser("~/.cache/daemons/gensung")
#  (a firmer "sings in tune, never breathy" instruction made the Tiiny answer 500 on a whole verse twice, 2026-12-01)
SING_LIKE = " It says these words slowly and evenly, each syllable clear, as if singing them softly."


#  T-614 (the user, 2026-12-01: "each daemons voice"): its recipe made to SING -- what makes a voice unpitched (breathy,
#  breathless, a hidden laugh, a rasp) turned clear, the closing "It is a ... creature" sentences left out for room (a
#  long instruction made the Tiiny answer 500), and how it sings said last. Its pitch, pace and character stay its own.
SINGING_SWAPS = [("a breathy voice", "a clear voice"), ("breathy", "clear"), ("a little breathless with eagerness", "bright with eagerness"),
                 ("has a little laugh hidden in its voice", "smiles as it sings"), ("rasps softly at the end of phrases",
                 "softens at the end of phrases"), ("slightly husky", "warm"), ("hushed", "soft"), ("muffled", "soft")]
SINGS = " It sings these words softly and in tune, a clear voiced tone, each vowel held."


def singing_recipe(recipe):
    import re
    r = re.sub(r"\s*It is an? [^.]*creature\.", "", recipe)
    r = r.replace(" Not a human adult: a small living creature.", "")
    for a, b in SINGING_SWAPS:
        r = r.replace(a, b)
    return r.strip() + SINGS


def tiiny(recipe, sing=False):
    import hashlib, io, json, urllib.request, bookaudio as ba
    key = {"k": None}
    def say(text):
        text = ba.speakable(text)
        said = singing_recipe(recipe) if sing else recipe + SING_LIKE
        path = os.path.join(CACHE, hashlib.sha1((said + "|" + text).encode()).hexdigest() + ".wav")
        if not os.path.exists(path):
            if key["k"] is None:
                key["k"] = subprocess.run(["ssh", "-o", "ConnectTimeout=10", "roverbyte@roverbyteseer",
                                           "grep -h LITELLM_MASTER_KEY ~/.litellm.env | head -1 | cut -d= -f2-"],
                                          capture_output=True, text=True).stdout.strip().strip("\"'")
            body = json.dumps({"model": "tiiny-voice", "input": text, "voice": "default", "response_format": "wav",
                               "instructions": singing_recipe(recipe) if sing else recipe + SING_LIKE}).encode()
            req = urllib.request.Request(LITELLM + "/audio/speech", data=body, headers={
                "Authorization": "Bearer " + key["k"], "Content-Type": "application/json"})
            for tries in (1, 2):                                   # the Tiiny may be busy with another's line: once more
                try:
                    data = urllib.request.urlopen(req, timeout=420).read()
                    break
                except (TimeoutError, OSError):
                    if tries == 2:
                        raise
            os.makedirs(CACHE, exist_ok=True)
            open(path + ".tmp", "wb").write(data)
            os.replace(path + ".tmp", path)
        y, sr = sf.read(path, dtype="float32")
        return (y if y.ndim == 1 else y.mean(axis=1)), sr
    return say


def cut_words(y, sr, n):
    """A line said with a pause between its words, into n words: cut at the middle of its n-1 longest quiet runs (frames
    under a tenth of its loudest); None when it has fewer quiet runs than that (it ran its words together)."""
    hop = sr // 100
    env = np.array([np.sqrt(np.mean(y[i:i + hop] ** 2)) for i in range(0, max(1, len(y) - hop), hop)])
    quiet = env < env.max() * 0.1
    runs, i = [], 0
    while i < len(quiet):
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]:
                j += 1
            if i > 0 and j < len(quiet):                            # inside the line, not its ends
                runs.append((j - i, (i + j) // 2))
            i = j
        else:
            i += 1
    if len(runs) < n - 1:
        return None
    mids = sorted(m for _, m in sorted(runs, reverse=True)[:n - 1])
    edges = [0] + [m * hop for m in mids] + [len(y)]
    return [y[a:b] for a, b in zip(edges, edges[1:])]


def cut_line(y, sr, n):
    """A line said whole, into n syllables: the n-1 quietest valleys of its loudness (10 ms frames, smoothed), each at
    least 70 ms from the next, chosen lowest first; where it has too few, the longest pieces are halved."""
    hop = sr // 100
    env = np.array([np.sqrt(np.mean(y[i:i + hop] ** 2)) for i in range(0, max(1, len(y) - hop), hop)])
    sm = np.convolve(env, np.ones(5) / 5, mode="same")
    valleys = [i for i in range(2, len(sm) - 2) if sm[i] <= sm[i - 1] and sm[i] <= sm[i + 1]]
    chosen = []
    for i in sorted(valleys, key=lambda i: sm[i]):
        if len(chosen) == n - 1:
            break
        if all(abs(i - c) >= 7 for c in chosen) and 7 <= i <= len(sm) - 7:
            chosen.append(i)
    edges = [0] + sorted(c * hop for c in chosen) + [len(y)]
    while len(edges) - 1 < n:                                   # too few valleys: halve the longest piece
        j = max(range(len(edges) - 1), key=lambda j: edges[j + 1] - edges[j])
        edges.insert(j + 1, (edges[j] + edges[j + 1]) // 2)
    return [y[a:b] for a, b in zip(edges, edges[1:])]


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


def tune(z, sr, midi, slice_s=0.08):
    """A syllable held on its note: cut into slices (80 ms, half overlapping), each slice's own pitch moved to the note's
    nearest octave and the slices laid back under a Hann window -- so a voice that sings its own little melody inside a
    syllable is held flat on the note. A slice with no pitch to find is left as it is."""
    n = int(slice_s * sr)
    if len(z) < n * 2:
        return z
    hop, win = n // 2, np.hanning(n).astype(np.float32)
    out, norm = np.zeros(len(z) + n, dtype=np.float32), np.zeros(len(z) + n, dtype=np.float32)
    for a in range(0, len(z) - n + 1, hop):
        piece = z[a:a + n]
        mine = own_midi(piece, sr)
        if mine is not None:
            semis = midi - mine
            while semis > 7:
                semis -= 12
            while semis < -7:
                semis += 12
            if abs(semis) > 0.15:
                piece = rubberband(piece, sr, 1.0, semis)[:n]
                if len(piece) < n:
                    piece = np.pad(piece, (0, n - len(piece)))
        out[a:a + n] += piece * win
        norm[a:a + n] += win
    return (out / np.maximum(norm, 1e-3))[:len(z)]


def take(name, sung, say, parts, words, sp, whole=False, apart=False, tuned=False):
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
    counts = [len(v.split_syllables("".join(c for c in w if c.isalpha() or c == "'") or "a")) for w, _ in ws]
    pieces = []                                                    # (note index, the syllable's sound, sr)
    if whole and apart:                                            # said once, a pause between words: words, then syllables
        y, sr = say(", ".join(w.strip(".,;:!?\"'\u201c\u201d-") for w, _ in ws) + ".")
        y = trim(y, sr)
        wsegs = cut_words(y, sr, len(ws))
        segs = []
        if wsegs is None:
            segs = cut_line(y, sr, sum(counts))
        else:
            for wseg, n in zip(wsegs, counts):
                segs += cut(trim(wseg, sr), sr, n)
        i = 0
        for (word, first), n in zip(ws, counts):
            for j in range(n):
                pieces.append((first + j, segs[i], sr))
                i += 1
    elif whole:                                                    # the line said once, cut into its syllables
        y, sr = say(" ".join(w for w, _ in ws))
        segs = cut_line(trim(y, sr), sr, sum(counts))
        i = 0
        for (word, first), n in zip(ws, counts):
            for j in range(n):
                pieces.append((first + j, segs[i], sr))
                i += 1
    else:                                                          # each word said alone
        for (word, first), n in zip(ws, counts):
            y, sr = say(word.strip(".,;:!?\"'“”-"))
            for j, seg in enumerate(cut(trim(y, sr), sr, n)):
                pieces.append((first + j, seg, sr))
    #  a syllable whose own pitch cannot be found (a breathy or laughing voice) is moved by its line's: the median of
    #  every syllable that could be measured, so none is left at its spoken pitch
    found = [m for m in (own_midi(seg, sr) for _, seg, sr in pieces) if m is not None] if sung else []
    line_midi = float(np.median(found)) if found else None
    for idx, seg, sr in pieces:
        if idx >= len(onsets) or len(seg) < sr // 100:
            continue
        at, dur, midi = onsets[idx]
        ratio = max(0.25, min(6.0, dur * sr / len(seg)))
        semis = 0.0
        if sung:
            mine = own_midi(seg, sr)
            if mine is None:
                mine = line_midi
            if mine is not None:
                semis = midi - mine
                while semis > 7:                                # the nearest octave of the note, not a squeak
                    semis -= 12
                while semis < -7:
                    semis += 12
        z = rubberband(seg, sr, ratio, semis)
        if tuned and sung:                                         # held flat on its note, slice by slice
            z = tune(z, sr, midi)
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


def voices(out, names, recipes):
    """T-614's voice question: each verse sung in Kokoro's voice (A), then in the daemon's OWN (its recipe on the Tiiny)."""
    import json
    rec = json.load(open(recipes))
    sp, paths, parts = g.build()
    words, _ = v.words_for_forms(sp, paths)
    kok = kokoro()
    pieces, notes = [], []
    for name in names:
        for label, say, whole in (("kokoro", kok, False), ("own", tiiny(rec[name]), True)):
            y, text = take(name, True, say, parts, words, sp, whole=whole)
            g.mp3(os.path.join(out, "%s_%s.mp3" % (name.lower(), label)), y)
            pieces += [y, np.zeros(g.SR, dtype=np.float32)]
            notes.append("%s, %s: %s" % (name, "A Kokoro 'friend'" if label == "kokoro" else "B its own voice: " + rec[name], text))
            print("  %s %s" % (name, label))
    g.mp3(os.path.join(out, "voices.mp3"), np.concatenate(pieces))
    with open(os.path.join(out, "VOICES.txt"), "w") as f:
        f.write("T-614, the voice that sings, DRAFT. Each verse sung twice: A in Kokoro's 'friend' (each word said alone), B in "
                "the daemon's own voice -- its recipe (the companion's voiceRecipe, C-251) said to the Tiiny's voice-design "
                "model, the verse said whole and cut into its syllables. Both moved onto the notes the same way.\n\n"
                "voices.mp3, in order:\n  " + "\n  ".join(notes) + "\n")
    print("  " + os.path.join(out, "voices.mp3"))


def main():
    a = list(sys.argv[1:])
    if "--by-type" in a:                                           # T-614: python3 tools/gensung.py --by-type NAME...
        a.remove("--by-type")
        return by_type(OUT, a)
    if "--recipes" in a:                                           # T-614: python3 tools/gensung.py --recipes R.json NAME...
        i = a.index("--recipes")
        recipes = a[i + 1]
        del a[i:i + 2]
        return voices(OUT, a or ["ROVERCUB", "TANGENT", "PENPHIN"], recipes)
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
