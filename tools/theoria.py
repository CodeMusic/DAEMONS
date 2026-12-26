#!/usr/bin/env python3
"""E-171: THEORIA's sound -- an episode's lines in its cast's own voices, and the show's own tune, bells and hens.

    python3 tools/theoria.py EPISODE-FOLDER             # what is recorded and what isn't (writes nothing)
    python3 tools/theoria.py EPISODE-FOLDER --record    # record what isn't: voice/<name>.mp3, one a line
    python3 tools/theoria.py EPISODE-FOLDER --check     # what each clip is heard to say, beside its words
    python3 tools/theoria.py THEORIA-FOLDER --sounds    # sound/<name>.mp3, made here from nothing but numbers

EPISODE-FOLDER is in the daemons-eudaimonia repository: theoria/<id>. A clip is named by who says it and what is said
(src/theoria.ts names it the same way), so a line whose words change has no clip until it is recorded again, and the page
shows its words alone meanwhile. The narrator (the episode's `narrator`) says each move's prompt too.

Only words the user has settled are recorded. Each speaker has one sample, voices/<speaker>.mp3 beside the episodes, designed
once from the companion's recipe for that daemon; every line is spoken from it (tools/theoria_voice.py says how), so a voice
is the same in every line and every episode. Each take is heard back by the house's transcriber, measured for length and pitch,
and taken again when it says something else or sounds like someone else. A clip that is there is kept: delete it to take it again.
"""
import difflib, hashlib, io, json, os, re, subprocess, sys, urllib.request, uuid, wave
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import demoaudio as da
from demoaudio import singing, singsong

TAKES = Path(os.path.expanduser("~/.cache/daemons/theoria"))
STAGE = (" Now it is acting in a lively television comedy for all ages: natural conversational speed, bright and expressive, "
         "with good comic timing, never drawn out.")
EAR = "tiiny-hear"
MOST = 4                                                    # takes of one line before the best of them is kept
VENV = os.environ.get("THEORIA_PYTHON", os.path.expanduser("~/voice-clone-trial/venv/bin/python"))   # has chatterbox-tts
SAMPLE = ("Good morning, everybody! It's a lovely day on the farm, and there's plenty to do. Shall we get started? I think we should.")
NUMBERS = {"3": "three", "7": "seven", "9": "nine", "12": "twelve", "15": "fifteen"}


def named(speaker, text):
    return hashlib.sha256(("%s|%s" % (speaker, text)).encode()).hexdigest()[:16]


def spoken(ep):
    """Every line there is to say, once each: [(speaker, words)], the moves' prompts in the narrator's voice."""
    out = []

    def go(beats):
        for b in beats or []:
            out.extend((l["speaker"], l["text"]) for l in b.get("say") or [])
            if b.get("prompt") and ep.get("narrator"):
                out.append((ep["narrator"], b["prompt"]))
            for s in (b.get("spots") or {}).values():
                go(s.get("then"))
            go(b.get("else"))
    for s in ep["scenes"]:
        go(s["beats"])
    return list(dict.fromkeys(out))


def aloud(text):
    """The words as a voice should be handed them: a ticket's number said as one."""
    return singing.sayable(re.sub(r"\bHA-(\d+)\b", lambda m: "H A " + NUMBERS.get(m.group(1), m.group(1)), text))


def write_wav(y, sr, to):
    with wave.open(to, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())


def hear(y):
    buf, b = io.BytesIO(), uuid.uuid4().hex
    write_wav(y, da.SR, buf)
    body = b"".join([("--%s\r\nContent-Disposition: form-data; name=\"model\"\r\n\r\n%s\r\n" % (b, EAR)).encode(),
                     ("--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"a.wav\"\r\nContent-Type: audio/wav\r\n\r\n" % b).encode(),
                     buf.getvalue(), ("\r\n--%s--\r\n" % b).encode()])
    req = urllib.request.Request(da.LITELLM + "/v1/audio/transcriptions", body,
                                 {"Content-Type": "multipart/form-data; boundary=" + b, "Authorization": "Bearer " + singsong.key()})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read()).get("text", "")


def plain(s):
    s = re.sub(r"[^a-z0-9' ]+", " ", s.lower().replace("’", "'"))
    return [NUMBERS.get(w, w) for w in s.split()]


def alike(said, heard):
    return difflib.SequenceMatcher(None, "".join(plain(aloud(said))), "".join(plain(heard))).ratio()


def pitch(y, sr=da.SR):
    """The middle of a voice's pitch in Hz, by autocorrelation over its louder moments."""
    n, got = int(0.04 * sr), []
    loud = np.abs(y).max() * 0.2
    for k in range(0, len(y) - n, n // 2):
        f = y[k:k + n]
        if np.abs(f).max() < loud:
            continue
        f = f - f.mean()
        ac = np.correlate(f, f, "full")[n - 1:]
        lo, hi = int(sr / 700), int(sr / 70)
        at = lo + int(np.argmax(ac[lo:hi]))
        if ac[at] > 0.45 * ac[0]:
            got.append(sr / at)
    return float(np.median(got)) if got else 0.0


def even(y):
    """As loud as the others, whoever speaks."""
    voiced = y[np.abs(y) > 0.02 * np.abs(y).max()]
    y = y * (0.11 / (np.sqrt(np.mean(voiced ** 2)) or 1))
    peak = np.abs(y).max()
    return y * (0.92 / peak) if peak > 0.92 else y


def mp3(wav, to, rate="64k"):
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-map_metadata", "-1", "-c:a", "libmp3lame", "-b:a", rate, str(to)], check=True)


def samples(voices, ep, who):
    """Each speaker's sample, designed from the companion's recipe where voices/ has none yet: {speaker: wav}."""
    voices.mkdir(exist_ok=True)
    new = [k for k in who if not (voices / (k + ".mp3")).exists()]
    people = da.personas(sorted({ep["cast"][k]["sprite"] for k in new})) if new else {}
    for k in new:
        data = da.post("/v1/audio/speech", {"model": da.VOICE, "input": SAMPLE, "voice": "default", "response_format": "wav",
                                            "instructions": singing.sayable(people[str(ep["cast"][k]["sprite"])]["recipe"] + STAGE)}, 180)
        y, sr = singing.read_wav(data)
        write_wav(even(singsong.resample(singing.trim(y, sr), sr, da.SR)), da.SR, str(TAKES / (k + ".wav")))
        mp3(TAKES / (k + ".wav"), voices / (k + ".mp3"), "96k")
    out = {}
    for k in who:
        out[k] = str(TAKES / (k + ".wav"))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(voices / (k + ".mp3")), "-ar", str(da.SR), out[k]], check=True)
    return out


def measure(wav, text):
    y, sr = singing.read_wav(Path(wav).read_bytes())
    y = even(singsong.resample(singing.trim(y, sr), sr, da.SR))
    write_wav(y, da.SR, wav)
    heard = hear(y)
    return {"file": wav, "seconds": round(len(y) / da.SR, 2), "pitch": round(pitch(y)), "heard": heard, "right": round(alike(text, heard), 2)}


def faults(t, text, usual):
    n, out = len(aloud(text).split()), []
    if t["right"] < 0.86:
        out.append("heard as %r" % t["heard"])
    if t["seconds"] > 1.6 + 0.52 * n or t["seconds"] < 0.12 * n:
        out.append("%.1f s for %d words" % (t["seconds"], n))
    if usual and t["pitch"] and abs(12 * np.log2(t["pitch"] / usual)) > 5:
        out.append("%d Hz, where this voice is about %d" % (t["pitch"], usual))
    return out


def record(folder, ep):
    out = folder / "voice"
    out.mkdir(exist_ok=True)
    TAKES.mkdir(parents=True, exist_ok=True)
    todo = [(s, t) for s, t in spoken(ep) if not (out / (named(s, t) + ".mp3")).exists()]
    if not todo:
        return print("every line has its clip")
    voices = samples(folder.parent / "voices", ep, sorted({s for s, _ in todo}))
    usual = {k: pitch(singing.read_wav(Path(w).read_bytes())[0]) for k, w in voices.items()}
    best, left, total = {}, todo, 0.0
    for k in range(MOST):
        job = TAKES / "job.json"
        lines = [{"voice": s, "text": aloud(t), "seed": 171 + k, "out": str(TAKES / ("%s-%d.wav" % (named(s, t), k)))} for s, t in left]
        job.write_text(json.dumps({"work": str(TAKES), "voices": voices, "lines": lines}))
        for stage in (["conds"] if k == 0 else []) + ["tokens", "wavs"]:
            r = subprocess.run([VENV, str(Path(__file__).with_name("theoria_voice.py")), stage, str(job)], capture_output=True, text=True)
            if r.returncode:
                raise SystemExit(r.stderr[-1500:])
            print(r.stdout.strip().splitlines()[-1], flush=True)
        for (s, t), line in zip(left, lines):
            now = measure(line["out"], t)
            now["wrong"] = faults(now, t, usual[s])
            if (s, t) not in best or (len(now["wrong"]), -now["right"]) < (len(best[s, t]["wrong"]), -best[s, t]["right"]):
                best[s, t] = now
            print("%-10s %4.1f s %4d Hz %.2f  %s%s" % (s, now["seconds"], now["pitch"], now["right"], t[:60], "  <- " + "; ".join(now["wrong"]) if now["wrong"] else ""), flush=True)
        left = [x for x in left if best[x]["wrong"]]
        if not left:
            break
    for (s, t), b in best.items():
        mp3(b["file"], out / (named(s, t) + ".mp3"))
        total += b["seconds"]
    for x in left:
        print("STILL %s: %s | %s" % (x[0], x[1], "; ".join(best[x]["wrong"])))
    print("%d lines, %.0f s of speech, %d still to listen to by ear" % (len(best), total, len(left)))


def check(folder, ep):
    bad = 0
    for s, t in spoken(ep):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(folder / "voice" / (named(s, t) + ".mp3")), "-f", "f32le", "-ac", "1", "-ar", str(da.SR), "-"],
                             capture_output=True, check=True).stdout
        heard = hear(np.frombuffer(raw, "<f4"))
        r = alike(t, heard)
        bad += r < 0.86
        print("%s %.2f %-10s %s\n%22s%s" % ("  " if r >= 0.86 else "??", r, s, t, "", heard), flush=True)
    print("%d to listen to" % bad)


# ---- the show's own sounds ------------------------------------------------------------------------------------------

SR = 44100
rng = np.random.default_rng(171)


def note(n):
    """A note by its name, G4 or F#3, in Hz."""
    k = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[n[0]] + n.count("#")
    return 440 * 2 ** ((k - 9) / 12 + int(n[-1]) - 4)


def pluck(f, secs, bright=0.5, loud=0.5):
    """A plucked string (Karplus and Strong): a banjo when bright, a bass when not."""
    n, size = int(secs * SR), int(SR / f)
    buf = rng.uniform(-1, 1, size)
    for _ in range(int((1 - bright) * 8)):
        buf = (buf + np.roll(buf, 1)) / 2
    buf = buf / (np.abs(buf).max() or 1)
    out, damp = np.empty(n), 0.996 if bright < 0.5 else 0.992
    for at in range(0, n, size):
        part = buf[:min(size, n - at)]
        out[at:at + len(part)] = part
        buf = damp * (buf + np.roll(buf, 1)) / 2
    return out * loud * np.minimum(1, np.linspace(1, 0, n) * 8)


def bell(f, secs, loud=0.4):
    t = np.arange(int(secs * SR)) / SR
    return loud * sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * d) for m, a, d in [(1, 1, 5), (2.76, .5, 8), (5.4, .25, 14)]) / 1.6


def thump(f=110, secs=0.16, loud=0.8):
    t = np.arange(int(secs * SR)) / SR
    return loud * np.sin(2 * np.pi * (f * t + 0.6 * np.exp(-t * 40))) * np.exp(-t * 26)


def tap(secs=0.05, loud=0.35):
    t = np.arange(int(secs * SR)) / SR
    return loud * rng.uniform(-1, 1, len(t)) * np.exp(-t * 90)


def resonate(x, f, width):
    """One formant: what a throat does to a buzz."""
    r = np.exp(-np.pi * width / SR)
    a1, a2, y = 2 * r * np.cos(2 * np.pi * f / SR), -r * r, np.zeros(len(x))
    for i in range(len(x)):
        y[i] = x[i] + a1 * (y[i - 1] if i else 0) + a2 * (y[i - 2] if i > 1 else 0)
    return y / (np.abs(y).max() or 1)


def hen(shape, size=1.0, loud=0.5):
    """A hen: 'buk' is short and low, 'bwak' leaps up and breaks. size makes one bird smaller or larger than another."""
    secs = {"buk": 0.085, "bwak": 0.34}[shape]
    t = np.linspace(0, 1, int(secs * SR))
    f = (330 + 120 * np.sin(np.pi * t)) if shape == "buk" else np.interp(t, [0, .18, .3, .7, 1], [330, 420, 820, 760, 480])
    phase = np.cumsum(f / size) / SR
    buzz = 2 * (phase % 1) - 1 + rng.uniform(-1, 1, len(t)) * (0.12 if shape == "buk" else 0.3)
    voice = 0.7 * resonate(buzz, 950 / size, 160) + 0.5 * resonate(buzz, 1900 / size, 260)
    env = np.minimum(1, t * 14) * (1 - t) ** (0.8 if shape == "buk" else 0.5)
    return loud * voice * env


def sing(f, secs, size=1.0, loud=0.5):
    """A hen holding a note: it scoops up to it, wavers a little, and lets go."""
    t = np.linspace(0, 1, int(secs * SR))
    at = f * np.interp(t, [0, .09, 1], [.86, 1, 1]) * (1 + 0.012 * np.sin(2 * np.pi * 7 * secs * t) * t)
    buzz = 2 * ((np.cumsum(at) / SR) % 1) - 1 + rng.uniform(-1, 1, len(t)) * 0.12
    voice = 0.7 * resonate(buzz, 1000 / size, 200) + 0.4 * resonate(buzz, 2100 / size, 300)
    return loud * voice * np.minimum(1, t * 16) * np.minimum(1, (1 - t) * 6)


def squeak(f, secs, loud=0.5):
    """A dry hinge: thin, and catching as it turns."""
    t = np.linspace(0, 1, int(secs * SR))
    at = f * np.interp(t, [0, .15, .8, 1], [.95, 1, 1, 1.05])
    phase = 2 * np.pi * np.cumsum(at) / SR
    catch = 0.72 + 0.28 * np.sin(2 * np.pi * 31 * secs * t)
    return loud * (np.sin(phase) + .6 * np.sin(2 * phase) + .45 * np.sin(3 * phase)) / 2 * catch * np.minimum(1, t * 12) * np.minimum(1, (1 - t) * 8)


def choir():
    """SONGMUSAI's tune: the gate gives the note, the hens take it up, and one comes in at the end."""
    b, out = 60 / 150, [(0, squeak(note("D5"), 0.62, 0.6))]
    line = [(2, 1, "D5"), (3, 1, "F#5"), (4, 1, "A5"), (5, 1, "F#5"), (6, 1, "G5"), (7, 1, "E5"), (8, 2, "D5"), (10, 1, "E5"), (11, 1, "F#5"), (12, 2, "D5")]
    for at, beats, n in line:
        for size, off, down in [(1, 0, 1), (.88, .02, 1), (1.2, .035, 2)]:
            out.append((at * b + off, sing(note(n) / down, beats * b * 0.92, size, 0.3)))
    for at, low in [(2, "D3"), (4, "A2"), (6, "G2"), (8, "D3"), (10, "A2"), (12, "D3")]:
        out += [(at * b, pluck(note(low), 0.7, 0.2, 0.6)), ((at + 1) * b, tap())]
    return mix(6.4, out + [(14.6 * b, hen("bwak", 1, 0.7))])


def rain(secs):
    """Rain on canvas: a steady hiss, and drops near enough to hear one by one."""
    n = int(secs * SR)
    hiss = np.convolve(rng.uniform(-1, 1, n), np.ones(5) / 5, "same") * 0.22
    drops = [(rng.uniform(0, secs - 0.1), thump(rng.uniform(420, 900), 0.05, rng.uniform(0.1, 0.35))) for _ in range(int(secs * 34))]
    t = np.linspace(0, 1, n)
    return (hiss + mix(secs, drops)) * np.minimum(1, t * 8) * np.minimum(1, (1 - t) * 4)


def flop():
    """A tent coming down: a pole gives, the canvas sighs, and it lands."""
    n = int(0.55 * SR)
    t = np.linspace(0, 1, n)
    sigh = np.convolve(rng.uniform(-1, 1, n), np.ones(24) / 24, "same") * np.sin(np.pi * t) * 1.6
    return mix(1.5, [(0, squeak(note("A4"), 0.3, 0.35)), (0.28, tap(0.05, 0.6)), (0.32, sigh), (0.82, thump(70, 0.35, 1.0)), (0.84, tap(0.12, 0.5)), (1.1, hen("bwak", 1.1, 0.4))])


def caw(size=1.0, loud=0.5):
    """A crow: low, rough, and falling away at the end."""
    t = np.linspace(0, 1, int(0.36 * SR))
    buzz = 2 * ((np.cumsum(np.interp(t, [0, .15, .6, 1], [420, 520, 480, 330]) / size) / SR) % 1) - 1
    rough = (buzz + rng.uniform(-1, 1, len(t)) * 0.6) * (0.65 + 0.35 * np.sign(np.sin(2 * np.pi * 26 * t)))
    return loud * (0.7 * resonate(rough, 1250 / size, 240) + 0.4 * resonate(rough, 2300 / size, 400)) * np.minimum(1, t * 12) * (1 - t) ** 0.6


def hum(secs):
    """A scarecrow's one low note, near enough to a tractor's."""
    t = np.arange(int(secs * SR)) / SR
    f, chug = note("D2"), 0.8 + 0.2 * np.sin(2 * np.pi * 11 * t)
    return sum(a * np.sin(2 * np.pi * f * m * t) for m, a in [(1, .6), (2, .8), (3, .5), (4, .3), (6, .15)]) * chug * np.minimum(1, t * 5) * np.minimum(1, (secs - t) * 3)


def mix(secs, parts):
    out = np.zeros(int(secs * SR))
    for at, y in parts:
        i = int(at * SR)
        y = y[:max(0, len(out) - i)]
        out[i:i + len(y)] += y
    return out


def coop(secs, birds, cry):
    """A coop's worth of hens at once, swelling and dying away."""
    parts = []
    for b in range(birds):
        size, t = rng.uniform(0.8, 1.3), rng.uniform(0, 0.25)
        while t < secs - 0.35:
            swell = np.sin(np.pi * min(1, (t + 0.25) / secs)) ** 0.7
            shape = "bwak" if rng.random() < cry else "buk"
            parts.append((t, hen(shape, size, 0.34 * swell)))
            t += rng.uniform(0.09, 0.17) if shape == "buk" else rng.uniform(0.38, 0.55)
    return mix(secs, parts)


def wings(secs, birds):
    parts = []
    for b in range(birds):
        t = rng.uniform(0, 0.15)
        while t < secs - 0.1:
            parts.append((t, tap(0.06, 0.3 * (1 - t / secs) ** 0.5))); t += rng.uniform(0.1, 0.16)
    return mix(secs, parts)


def tune(line, beat, bright=0.8, loud=0.42):
    return [(at * beat, pluck(note(n), 0.9, bright, loud)) for at, n in line]


def sounds():
    b = 60 / 138                                            # a beat of the theme
    roll = lambda at, names: [(at + k * 0.5, n) for k, n in enumerate(names.split())]
    band = lambda at, low, high: [(at * b, pluck(note(low), 0.7, 0.2, 0.7)), ((at + 1) * b, tap()), ((at + 1) * b, pluck(note(high), 0.3, 0.7, 0.2))]
    haircut = [(0, "G5"), (1, "D5"), (1.5, "D5"), (2, "E5"), (3, "D5"), (5, "F#5"), (6, "G5")]
    theme = tune(roll(0, "G4 B4 D5 G5 D5 B4 D5 G5") + roll(4, "C5 E5 G5 E5 D5 F#5 A5 F#5") + [(8 + a, n) for a, n in haircut], b)
    for at, low, high in [(0, "G2", "B4"), (2, "D2", "B4"), (4, "C2", "E4"), (6, "D2", "F#4"), (8, "G2", "B4"), (10, "D2", "F#4")]:
        theme += band(at, low, high)
    theme += [(13 * b, pluck(note("D2"), 0.6, 0.2, 0.7)), (14 * b, pluck(note("G2"), 1.2, 0.2, 0.8)), (14.6 * b, hen("buk", 1, 0.5)), (14.9 * b, hen("bwak", 1, 0.6))]
    s = 60 / 160
    end = tune(roll(0, "G5 E5 D5 B4 A4 B4 D5 E5") + [(4, "G5"), (4, "B4"), (4, "D5")], s) + [(0, pluck(note("C2"), .8, .2, .7)), (2 * s, pluck(note("D2"), .8, .2, .7)), (4 * s, pluck(note("G2"), 1.6, .2, .8))]
    return {
        "theme": mix(17.2 * b, theme),
        "scene": mix(1.3, tune(roll(0, "D5 G5 B5") + [(1.5, "D5"), (2, "G5")], 0.24)),
        "end": mix(3.4, end),
        "ding": mix(0.9, [(0, tap(0.04, 0.3)), (0.05, bell(note("E6"), 0.8)), (0.14, bell(note("B6"), 0.7, 0.3))]),
        "stamp": mix(0.3, [(0, thump(95)), (0, tap(0.04, 0.4))]),
        "pop": mix(0.2, [(0, thump(320, 0.09, 0.5)), (0, tap(0.02, 0.2))]),
        "tock": mix(0.25, [(0, thump(620, 0.06, 0.5)), (0, tap(0.015, 0.3))]),
        "gate": mix(1.1, [(0, tap(0.05, 0.5)), (0.05, thump(140, 0.2, 0.7)), (0.22, bell(note("G5"), 0.8)), (0.34, bell(note("D6"), 0.7))]),
        "right": mix(0.8, tune([(0, "D5"), (1, "G5"), (1, "B5")], 0.13)),
        "wrong": mix(1.1, tune([(0, "D#5"), (1, "D5"), (2, "C#5")], 0.17, 0.5) + [(0.62, hen("bwak", 1.15, 0.5))]),
        "laugh": coop(1.7, 7, 0.16),
        "cheer": coop(2.2, 8, 0.4) * 0.8 + wings(2.2, 6),
        "hush": np.zeros(int(0.25 * SR)),
        "squeak": mix(1.2, [(0, squeak(note("D5"), 0.62)), (0.72, squeak(note("D5"), 0.4, 0.4))]),
        "choir": choir(),
        "rain": rain(2.2),
        "flop": flop(),
        "caw": mix(1.8, [(0, caw(1, .6)), (.42, caw(1, .5)), (.75, caw(1.2, .35)), (1.12, caw(.86, .45)), (1.4, caw(1.1, .25))]),
        "hum": hum(2.4),
    }


def make_sounds(root):
    out = root / "sound"
    out.mkdir(exist_ok=True)
    for name, y in sounds().items():
        peak = np.abs(y).max()
        y = y * (0.8 / peak) if peak else y
        y[-400:] *= np.linspace(1, 0, 400)
        wav = str(out / ("." + name + ".wav"))
        write_wav(y, SR, wav)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-map_metadata", "-1", "-c:a", "libmp3lame", "-b:a", "96k", str(out / (name + ".mp3"))], check=True)
        os.unlink(wav)
        print("%-6s %.1f s" % (name, len(y) / SR))


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) != 1 or not Path(a[0]).is_dir():
        raise SystemExit(__doc__)
    folder = Path(a[0])
    if "--sounds" in sys.argv:
        return make_sounds(folder)
    ep = json.loads((folder / "episode.json").read_text())
    if "--record" in sys.argv:
        return record(folder, ep)
    if "--check" in sys.argv:
        return check(folder, ep)
    want = {named(s, t) for s, t in spoken(ep)}
    have = {p.stem for p in (folder / "voice").glob("*.mp3")}
    for s, t in spoken(ep):
        if named(s, t) not in have:
            print("no clip: %s: %s" % (s, t))
    for x in sorted(have - want):
        print("nobody says voice/%s.mp3 any more" % x)
    print("%d lines, %d recorded" % (len(want), len(want & have)))


if __name__ == "__main__":
    main()
