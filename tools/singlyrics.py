#!/usr/bin/env python3
"""T-715: a lyric sheet in docs/lyrics/ SUNG -- each line set to notes in its song's key, each voice its daemon's own.

    python3 tools/singlyrics.py docs/lyrics/awakening-starr.md OUT.mp3     # the whole song, a demo, DRAFT

The user (2026-12-06, on Awakening S.T.A.R.R.'s lyrics): "Keep them, sing a demo". The song is bible 4.13's: F#
minor, 128 BPM, its hook C#5 B4 A4 G#4 A4 B4 C#5 B4 -- the eight-syllable chorus lines are sung on it a syllable a
note, and every other line is given a tune of its own in the key by tools/genverses.py's compose (as a verse is). The
singers are daemons, each in its own voice (T-614's choice): S.T.A.R.R. is STARR (No. 150), CodeMusai CODEMUSAI (No.
136), their recipes the companion's (tools/singsong.py reads them); "Both" is the two together. Each line is sung at
roverbyteseer's singing door (C-710) and kept under ~/.cache/daemons/singlyrics by everything it is sung from. The
harp plays the tune under the voice and the bass a chord a bar, as genverses lays a verse; the hook alone opens it.
The spoken intro (the binary of its name) is the hook played twice. Every word DRAFT; every sung word goes through
the door's own respelling (daymon) first. Not for the ROM.
"""
import hashlib, json, os, re, sys, time, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import gensongs as g
import genverses as v
import singsong

CACHE = os.path.expanduser("~/.cache/daemons/singlyrics")
SONG = {"bpm": 128, "tonic": 6, "minor": True,              # bible 4.13: F# minor, 128 BPM (EMERGENT's key)
        "hook": [4, 3, 2, 1, 2, 3, 4, 3]}                   # C#5 B4 A4 G#4 A4 B4 C#5 B4, as scale steps from F#4
SINGERS = {"S.T.A.R.R.": 150, "CodeMusai": 136}
TYPES = {"S.T.A.R.R.": ("EMERGENT", "CONTEXT"), "CodeMusai": ("LOGIC", None)}   # species.json's, STARR's EMERGENT first
STAGE = 2                                                    # genverses' middle range: around the tonic, F#4 to D5
BAR = 4.0
MUSIC_LEVEL, VOICE_LEVEL = 0.5, 1.0


def sections(path):
    """[(section title, [(singers, text)])] from the sheet's THE SONG: each **[Section -- who]** heading, its lines;
    a line may name its own singer (*CodeMusai:* ...); "Both" is every singer."""
    text = open(path, encoding="utf-8").read().split("## THE SONG", 1)[1].split("\n---", 1)[0]
    out, who = [], []
    for raw in text.splitlines():
        line = raw.strip()
        m = re.match(r"\*\*\[(.+?)\]\*\*", line)
        if m:
            head = m.group(1)
            who = [s for s in SINGERS if s in head] or list(SINGERS)
            if "both" in head.lower():
                who = list(SINGERS)
            out.append((head, []))
            continue
        if not line or line.startswith("*(") or not out:
            continue
        m = re.match(r"\*(S\.T\.A\.R\.R\.|CodeMusai|Both):\*\s*(.*)", line)
        if m:                                              # a named line names the voice the lines after it keep
            who = list(SINGERS) if m.group(1) == "Both" else [m.group(1)]
        singers = who
        words = (m.group(2) if m else line).replace("*", "")
        out[-1][1].append((singers, words))
    return out


def counts(words, want):
    """Each word's syllables, a long word given one more until the line has `want` (the hook's eight: play-ing, stat-ic)."""
    n = [v.count_syllables(w) for w in words]
    while sum(n) < want:
        i = max(range(len(words)), key=lambda k: len(words[k]) / n[k])
        n[i] += 1
    return n


def setting(text, n_line):
    """A line's notes: (scale steps, beats with each rest held into the note, [(word, first note)]). In a chorus the
    first three passes of the hook are sung on it a syllable a note, a line or two lines to a pass (the last chorus
    hands the hook from one voice to the other)."""
    syls = v.syllabify(text)
    beats, rests = v.rhythm(syls, hook_end=False)
    words = [w for w in (re.sub(r"[^A-Za-z']", "", w) for w in text.split()) if w]
    if n_line == 0:
        setting.at = 0
    left = 8 - setting.at % 8
    n = len(syls) if len(syls) <= left else 0
    chorus = re.match(r"(last )?chorus\b", setting.section.lower())
    if chorus and setting.at < 24 and n:
        per = counts(words, left) if setting.at % 8 == 0 and n >= 6 else [v.count_syllables(w) for w in words]
        k = setting.at % 8
        tune = list(SONG["hook"][k:k + sum(per)])             # the hook, a syllable a note (T-613's rule)
        beats = [1.0] * len(tune)
        rests = [0.0] * len(tune)
        setting.at += sum(per)
        if setting.at % 8 == 0:
            beats[-1] = 2.0
        sung, j = [], 0
        for w, c in zip(words, per):
            sung.append([w, j]); j += c
        rests[-1] += (-sum(beats)) % BAR
        return tune, [b + r for b, r in zip(beats, rests)], sung
    else:
        ty, ty2 = setting.types                               # the singer's own motif opens its lines
        verse = v.compose("AWAKENING.%s.%d" % (setting.section, n_line), ty, ty2, text, STAGE,
                          SONG["tonic"], SONG["minor"], {}, seed=text)
        tune = verse["tune"][:len(syls)]
    total = sum(beats) + sum(rests)
    rests[-1] += (-total) % BAR                               # each line ends on its bar line
    sung = []
    for j, (s, _, start, _) in enumerate(syls):
        if start:
            sung.append([words[len(sung)], j])
    return tune, [b + r for b, r in zip(beats, rests)], sung


def door_sing(recipe, notes, sung):
    """One line sung at the door, as float32 at gensongs' rate; kept by all it is sung from."""
    body = {"recipe": recipe, "bpm": SONG["bpm"], "ring": 2.5, "notes": notes, "sung": sung}
    os.makedirs(CACHE, exist_ok=True)
    kept = os.path.join(CACHE, hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()[:24] + ".m4a")
    if not os.path.exists(kept):
        h = {"Authorization": "Bearer " + singsong.key(), "Content-Type": "application/json"}
        base = singsong.DOOR
        req = urllib.request.Request(base + "/v1/sing/make", json.dumps(body).encode(), h, method="POST")
        job = json.load(urllib.request.urlopen(req, timeout=30))["job"]
        for _ in range(400):
            time.sleep(3)
            st = json.load(urllib.request.urlopen(urllib.request.Request(base + "/v1/sing/job/" + job, headers=h), timeout=30))
            if st["state"] in ("done", "failed"):
                break
        if st["state"] != "done":
            raise SystemExit("singlyrics: the door could not sing %r (%s)" % (sung, st.get("error")))
        data = urllib.request.urlopen(urllib.request.Request(base + "/v1/sing/file/%s.m4a" % job, headers=h), timeout=60).read()
        open(kept + ".part", "wb").write(data)
        os.replace(kept + ".part", kept)
        urllib.request.urlopen(urllib.request.Request(base + "/v1/sing/file/" + job, headers=h, method="DELETE"), timeout=30)
    return singsong.decode(kept, g.SR)


def music(tune, beats, sec, hook_alone=False):
    """The harp on the tune (the hook alone a little brighter) and the bass a chord a bar, as genverses lays a verse."""
    seg = {"tune": tune, "beats": beats, "rests": [0.0] * len(beats), "tonic": SONG["tonic"], "minor": SONG["minor"],
           "stage": STAGE, "chorus": False}
    mids = v.midi_of(seg)
    chords, total = v.harmony(seg)
    y = np.zeros(int((total * sec + 1.5) * g.SR))
    t = 0.0
    for m, b in zip(mids, beats):
        z = g._harp(m, min(b, 2.5) * sec * 0.95, 0.8)
        if hook_alone:
            z = z + 0.35 * g._harp(m + 12, min(b, 2.5) * sec * 0.95, 1.0)[:len(z)]
        a = int(t * g.SR)
        y[a:a + len(z)] += z[:len(y) - a]
        t += b * sec
    t = 0.0
    for m, b in v.bass_notes(seg, chords):
        z = g._harp(m, b * sec * 0.9, 0.3)
        a = int(t * g.SR)
        y[a:a + len(z)] += z[:len(y) - a]
        t += b * sec
    return y.astype(np.float32), total


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    sheet, out = sys.argv[1:]
    sec = 60.0 / SONG["bpm"]
    recipes = {s: singsong.song(n, ask=False)["recipe"] for s, n in SINGERS.items()}
    blocks = []                                                # (music, voices) a line, laid end to end
    hook = list(SONG["hook"]), [1.0] * 7 + [5.0]
    for _ in range(2):                                         # the intro: the hook alone, twice
        blocks.append((music(*hook, sec, hook_alone=True)[0], [], sum(hook[1])))
    for title, lines in sections(sheet):
        if title.lower().startswith("intro"):                 # the binary of its name: the hook says it
            continue
        setting.section = title
        for i, (singers, text) in enumerate(lines):
            setting.types = TYPES[singers[0]] if len(singers) == 1 else ("CONTEXT", "EMERGENT")
            tune, beats, sung = setting(text, i)
            notes = [[int(m), float(b)] for m, b in zip(v.midi_of({"tune": tune, "tonic": SONG["tonic"],
                                                                   "minor": SONG["minor"], "stage": STAGE}), beats)]
            voices = []
            for s in singers:
                print("%-34s %-11s %s" % (title[:34], s, text), flush=True)
                voices.append(door_sing(recipes[s], notes, sung) * (VOICE_LEVEL if len(singers) == 1 else 0.7))
            blocks.append((music(tune, beats, sec)[0], voices, sum(beats)))
    length = int((sum(b for _, _, b in blocks) * sec + 4) * g.SR)
    y = np.zeros(length, np.float32)
    t = 0.0
    for m, voices, b in blocks:
        a = int(t * g.SR)
        seg = m * MUSIC_LEVEL
        for vo in voices:
            if len(vo) > len(seg):
                seg = np.concatenate([seg, np.zeros(len(vo) - len(seg), np.float32)])
            seg[:len(vo)] += vo
        y[a:a + len(seg)] += seg[:len(y) - a]
        t += b * sec
    y = y / (np.abs(y).max() or 1) * 0.9
    g.mp3(out, y)
    print("%s: %.1f s" % (out, len(y) / g.SR))


if __name__ == "__main__":
    main()
