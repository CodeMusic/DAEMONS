#!/usr/bin/env python3
"""T-649: a cycle's DEMO, spoken -- one audio file per feature, led by its lane's daemon, with cues for the pictures.

    python3 tools/demoaudio.py R1C1F                    # the features, who leads each and who else speaks (asks nothing)
    python3 tools/demoaudio.py R1C1F --words [T-613...]    # 1. the model's words, into FRM/R1C1F Forward/<ticket>.json
                                                           #    (a feature that has its words keeps them, but for --again)
    #                                                        2. read each against its ticket and commits; correct it there
    python3 tools/demoaudio.py R1C1F --checked T-613...    # 3. say which were read (each by name)
    python3 tools/demoaudio.py R1C1F --write [T-613...]    # 4. record them: one nobody has checked is refused

The session checks the words before each demo is recorded (the user, 2026-12-06, by multiple choice: "Yes, check them").
The model cannot be trusted unread: in the first demo it told a fix backwards and made things up.

FRM/README.md, "A demo page". A feature is a ticket closed in the cycle. Its lane's daemon (Redmine's Daemon field, as
EUDAIMONIA reads it) leads: "Hi, I'm <daemon>, I handled the <lane> lane and will be presenting <feature>." -- that line is
fixed here. The rest is written by a local model (the user, 2026-12-06, by multiple choice: "Local model") from the
daemon's persona and the ticket; another lane that left a note on the ticket says a line in its own daemon's voice. The
persona and the voice are the companion's own functions (personaof.ts), so a daemon sounds here as it does anywhere.

For each feature: <ticket>.mp3, and <ticket>.json -- its lines with when each starts and ends and who says it, and its
pictures (the ticket's, from qa/screenshots as git tracks them, never the private ones) and slides with the second each
appears. T-648's page reads the JSON. The words are kept in the JSON: run again, they are spoken as they stand there, so
a line may be edited by hand and re-recorded. Every line is respelled (daymon) for the voice only. Every word DRAFT.
"""
import hashlib, json, os, re, subprocess, sys, urllib.request, wave

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import showcase
import singsong
import tickets
sys.path.insert(0, os.path.join(singsong.COMPANION, "seer", "singing"))
import singing                                              # read_wav, trim, sayable (the companion's)

ROOT = singsong.ROOT
CACHE = os.path.expanduser("~/.cache/daemons/demoaudio")
LITELLM = os.environ.get("LITELLM_URL", "http://127.0.0.1:4000")
THINKER = os.environ.get("DEMO_MODEL", "tiiny-35b")
VOICE = "tiiny-voice"
SR = 24000
GAP, TURN = 0.45, 0.8                                       # between one voice's lines, and between two voices
SAID = {"ops": "operations", "pi-zero": "pie zero", "esp32": "E S P thirty-two", "docs": "documents", "app": "app"}

HOUSEKEEPING = re.compile(r"\s*(Into R\d|Claimed by|Refined|Moved|Assigned)", re.I)   # filing a ticket is not working on it

TS = r"""
import { personaOf, personaVoice, speciesFacts } from "%(server)s/src/psyche/personaof.ts";
const out: Record<string, unknown> = {};
for (const n of process.argv.slice(2)) {
  const f = speciesFacts(Number(n), "");
  out[n] = { persona: personaOf(f), recipe: personaVoice(f).recipe };
}
console.log(JSON.stringify(out));
"""

HOW = """You are presenting finished work at your team's demo, out loud, to people who have not seen it. You have
already said hello and named the feature, so do not greet them again. Speak as yourself, with your own warmth and turn of
phrase, but do NOT recite what you say of yourself above. In this order: what it is, in everyday words; what someone
using it will see or hear, with one real example from the notes; why that is good to have; and one closing sentence.
Reply with 5 to 7 lines and nothing else. EVERY line begins with who is speaking, like this:
%(name)s: one or two short, complete spoken sentences.
%(others)sThen 2 or 3 lines for slides, each like this:
SLIDE: a title of at most five words | a point of at most ten words | another point
And last, the feature's name as you would say it to someone, what it gives them and never the fault it mends:
FEATURE: at most eight words
Rules: what was asked for may describe a FAULT; the commits say what was done about it, and the commits are the truth. say only what the notes say; invent nothing, and no numbers they do not give. Talk about the thing itself, never
about how it was decided, drafted, approved, tested or released, and never say "the user". No ticket numbers, version
numbers, file names, code names of functions, commit codes or dates. No stage directions, no markdown. 80 to 130 spoken
words in all."""


CHECK = """You check a script against the facts before it is read aloud. Go through it a line at a time. Keep a line the facts
support. Rewrite one that says more than they do, says the opposite, or is empty praise ("seamless", "everyone can now").
A fault that was mended must be told as mended. Where the facts say a thing was not done or not tried, do not claim it.
Keep each line's speaker and form, the FEATURE line and the SLIDE lines; about the same length; plain, warm, spoken words that
someone outside the project understands. Reply with the corrected script alone."""


def facts(f):
    """What is known of a feature: what was asked, each lane's notes, and what its commits say -- every repo's whose
    subject opens with the ticket."""
    base, said = os.path.expanduser("~/Projects"), []
    for repo in ("pokefirered-daemons", "daemons-companion", "daemons-eudaimonia", "DAEMONS"):
        r = subprocess.run(["git", "-C", os.path.join(base, repo), "log", "--format=%s", "-E", "--grep=^" + f["ticket"] + "[^0-9]", "-12"],
                           capture_output=True, text=True)
        said += [l[:900] for l in r.stdout.splitlines() if l.startswith(f["ticket"])]
    for c in f["commits"]:                                   # and the ones it was closed with
        repo, _, sha = c.partition("@")
        path = os.path.join(base, {"engineGba": "pokefirered-daemons", "DAEMONS": "DAEMONS"}.get(repo, "daemons-" + repo))
        r = subprocess.run(["git", "-C", path, "log", "-1", "--format=%s", sha], capture_output=True, text=True)
        l = r.stdout.strip()[:900]
        if l and l not in said:
            said.append(l)
    notes = "\n".join("[%s] %s" % (l or "note", t[:700]) for l, t in f["notes"] if not t.startswith("Closed by"))
    return "The ticket: %s\n\nWhat was asked for:\n%s\n\nWhat was done (its commits):\n%s\n\nNotes as it was made:\n%s" % (
        f["title"], f["about"][:2500], "\n".join("- " + c for c in said[:12])[:7000], notes[-4000:])


def think(system, user):
    d = json.loads(post("/v1/chat/completions", {"model": THINKER, "temperature": 0.4, "max_tokens": 1500,
        "chat_template_kwargs": {"enable_thinking": False}, "messages": [
        {"role": "system", "content": system}, {"role": "user", "content": user}]}, 900))
    text = re.sub(r"(?s)^.*</think>", "", d["choices"][0]["message"].get("content") or "").strip()
    if not text:
        raise RuntimeError("the model said nothing (%s)" % d["choices"][0].get("finish_reason"))
    return text


def post(path, body, timeout):
    req = urllib.request.Request(LITELLM + path, json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "Authorization": "Bearer " + singsong.key()})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def lane_of(user):
    m = re.match(r"Lane (\S+)$", (user or {}).get("name", ""))
    return m.group(1) if m else None


def daemon_of(lane, _kept={}):
    """(name, species number) of a lane's daemon, from its Redmine user; None where it has none."""
    if lane not in _kept:
        user = tickets.Redmine(lane).call("GET", "/users/current.json")["user"]
        name = next((f.get("value") for f in user.get("custom_fields", []) if f["name"] == "Daemon"), None)
        _kept[lane] = (name.strip().upper(), singsong.number(name.strip())) if name and name.strip() else None
    return _kept[lane]


def features(cy):
    rm, out = tickets.Redmine("audio"), []
    for proj in tickets.PROJECT_OF.values():
        vid = rm.versions(proj).get(cy["name"])
        if not vid:
            continue
        for i in rm.in_version(vid):
            if i["status"]["name"] not in tickets.DONE:
                continue
            i = rm.call("GET", "/issues/%d.json?include=journals" % i["id"])["issue"]
            lead = lane_of(i.get("assigned_to"))
            noted = [(lane_of(j["user"]), j["notes"]) for j in i.get("journals", [])
                     if (j.get("notes") or "").strip() and not HOUSEKEEPING.match(j["notes"])]
            others = []
            for lane, _ in noted:
                if lane and lane != lead and lane not in others and daemon_of(lane):
                    others.append(lane)
            key = tickets.cf(i).get("Ticket") or str(i["id"])
            title = re.sub(r"^%s\s+" % re.escape(key), "", i["subject"])
            if showcase.SUBJECT.match(title):                # a ShowCase's own ticket is not one of its features
                continue
            out.append({"ticket": key, "title": title, "lead": lead, "others": others[:2],
                        "about": i.get("description") or "", "notes": noted,
                        "estimate": tickets.cf(i).get("Estimate") or "",
                        "commits": (tickets.cf(i).get("Commits") or "").split()})
    return out


def personas(species):
    path = os.path.join(singsong.SERVER, ".demoaudio-%d.mts" % os.getpid())
    open(path, "w").write(TS % {"server": singsong.SERVER})
    try:
        r = subprocess.run(["npx", "--no-install", "tsx", path, *map(str, species)], cwd=singsong.SERVER,
                           capture_output=True, text=True)
    finally:
        os.unlink(path)
    if r.returncode:
        raise SystemExit("demoaudio: the companion's code said\n" + r.stderr[-1500:])
    return json.loads(r.stdout.strip().splitlines()[-1])


def short(title):
    """A ticket's title as a feature is named out loud: up to its first colon, dash or comma."""
    return re.split(r":| -- |, | \(", title)[0].strip()


def write_words(f, who, people):
    """The lines [(daemon, words)], slides [[title, point...]] and spoken name the local model gives, checked by it for a feature."""
    lead = who[f["lead"]][0]
    others = [who[l][0] for l in f["others"]]
    how = HOW % {"name": lead, "others": "".join(
        "Include one line by %s, who worked on it in the %s lane, in the same form.\n" % (who[l][0], l) for l in f["others"])}
    known = facts(f)
    person = people[str(who[f["lead"]][1])]["persona"]
    text = think(person + "\n\n" + how, known)
    text = think(CHECK, "THE FACTS\n%s\n\nTHE SCRIPT\n%s" % (known, text))
    own = [x.strip() for x in re.split(r"(?<=[.!?])\s+", (re.findall(r'in your own words: "(.*?)"', person) or [""])[0]) if x.strip()]
    name_of = short(f["title"])
    lines, slides = [], []
    for raw in text.splitlines():
        m = re.match(r"\W*([A-Za-z.' -]{2,20}?)\W*:\W*(.+)", raw)
        if not m or m.group(1).strip().upper() not in [lead, "SLIDE", "FEATURE"] + others:
            if raw.strip() and lines and not slides and len(raw.split()) > 3:        # a line with no name is still the last speaker's
                lines.append([lines[-1][0], raw.strip().strip('"*')])
            continue
        name, said = m.group(1).strip().upper(), m.group(2).strip().strip('"*')
        if name == "SLIDE":
            slides.append([p.strip() for p in said.split("|") if p.strip()])
        elif name == "FEATURE":
            name_of = said.rstrip(".")
        elif name in [lead] + others:
            lines.append([name, said])
    if sum(len(w.split()) for _, w in lines) < 45 or not any(n == lead for n, _ in lines):
        raise RuntimeError("the model gave too little for %s" % f["ticket"])
    for l in lines:                                          # what it says of itself is who it is, not its talk
        for x in own:
            l[1] = l[1].replace(x, "").strip()
    lines = [l for l in lines if l[1]]
    hello = "Hi, I'm %s, I handled the %s lane and will be presenting %s." % (lead.title(), f["lead"], name_of)
    return [[lead, hello]] + lines[:8], slides[:3], name_of


def speak(text, recipe):
    """A line in a voice, a sentence or two at a time: the voice model runs on when it is given more."""
    pieces, out = [], []
    for x in re.split(r"(?<=[.!?])\s+", text):
        if pieces and len(pieces[-1].split()) + len(x.split()) <= 22:
            pieces[-1] += " " + x
        else:
            pieces.append(x)
    for k, x in enumerate(pieces):
        out += ([np.zeros(int(0.3 * SR), np.float32)] if k else []) + [speak_piece(x, recipe)]
    return np.concatenate(out)


def speak_piece(text, recipe):
    os.makedirs(CACHE, exist_ok=True)
    said = singing.sayable(text)
    for a, b in SAID.items():
        said = re.sub(r"\bthe %s lane\b" % a, "the %s lane" % b, said)
    kept = os.path.join(CACHE, hashlib.sha256(json.dumps([said, recipe]).encode()).hexdigest()[:24] + ".wav")
    most = 3.0 + 0.75 * len(said.split())                    # longer than this and it has run on, or mumbled
    for tries in range(4):
        if not os.path.exists(kept):
            try:
                data = post("/v1/audio/speech", {"model": VOICE, "input": said, "voice": "default", "response_format": "wav",
                                                  "instructions": singing.sayable(recipe)}, 420)
            except OSError:                                  # the Tiiny may be busy with another's line
                if tries == 3:
                    raise
                continue
            open(kept + ".part", "wb").write(data)
            os.replace(kept + ".part", kept)
        y, sr = singing.read_wav(open(kept, "rb").read())
        y = singing.trim(y, sr)
        if 0.12 * len(said.split()) < len(y) / sr < most:
            y = singsong.resample(y, sr, SR)
            return y / (np.abs(y).max() or 1) * 0.85
        os.unlink(kept)
    raise RuntimeError("the voice would not say %r in under %.0f s" % (said[:60], most))


def pictures(ticket):
    """The ticket's pictures that git tracks: never one kept private."""
    names = subprocess.run(["git", "-c", "core.quotepath=off", "ls-files", "qa/screenshots"], cwd=ROOT,
                           capture_output=True, text=True, check=True).stdout.splitlines()
    tag = " - %s - " % ticket.replace("-", "")
    mine = sorted((n for n in names if tag in n), key=lambda n: (os.path.dirname(n), int((re.findall(r"(\d+)\.\w+$", n) or [0])[0])))
    if len(mine) > 6:                                        # six, spread across all there are
        mine = [mine[round(k * (len(mine) - 1) / 5)] for k in range(6)]
    return mine


def digest(lines, slides, name_of):
    """The words that were checked, as a short hash: change one, and they are to be checked again."""
    return hashlib.sha256(json.dumps([[[c["speaker"], c["text"]] for c in lines], slides, name_of]).encode()).hexdigest()[:16]


def save(f, folder, who, cues, slides, name_of, duration, shown, checked):
    json.dump({"draft": True, "feature": f["title"], "name": name_of, "tickets": [f["ticket"]], "lane": f["lead"],
               "lead": who[f["lead"]][0], "with": [{"lane": l, "daemon": who[l][0]} for l in f["others"]],
               "audio": f["ticket"] + ".mp3", "duration": duration, "checked": checked, "lines": cues, "slides": slides, "shows": shown},
              open(os.path.join(folder, f["ticket"] + ".json"), "w"), indent=1, ensure_ascii=False)


def record(f, folder, people, who, lines, slides, name_of):
    recipe = {who[l][0]: people[str(who[l][1])]["recipe"] for l in [f["lead"]] + f["others"]}
    parts, cues, t, before = [], [], 0.0, None
    for name, said in lines:
        if before is not None:
            gap = GAP if name == before else TURN
            parts.append(np.zeros(int(gap * SR), np.float32)); t += gap
        y = speak(said, recipe[name])
        cues.append({"start": round(t, 2), "end": round(t + len(y) / SR, 2), "speaker": name, "text": said})
        parts.append(y); t += len(y) / SR
        before = name
    shows = [{"image": p} for p in pictures(f["ticket"])] + [{"title": s[0], "points": s[1:]} for s in slides]
    first = cues[0]["end"]                                   # the hello is over the feature's own title
    shown = [{"at": 0.0, "title": name_of, "points": []}]
    shown += [dict(at=round(first + k * (t - first) / len(shows), 2), **s) for k, s in enumerate(shows)]
    wav = os.path.join(folder, ".%s.wav" % f["ticket"])
    with wave.open(wav, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(np.concatenate(parts), -1, 1) * 32767).astype("<i2").tobytes())
    mp3 = os.path.join(folder, f["ticket"] + ".mp3")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-metadata", "title=%s (DRAFT)" % name_of,
                    "-c:a", "libmp3lame", "-b:a", "64k", mp3], check=True)
    os.unlink(wav)
    save(f, folder, who, cues, slides, name_of, round(t, 2), shown, digest(cues, slides, name_of))
    return t


def main():
    a = sys.argv[1:]
    words, again, checked = "--words" in a, "--again" in a, "--checked" in a
    write = words or "--write" in a
    a = [x for x in a if not x.startswith("--")]
    if not a:
        raise SystemExit(__doc__)
    cy, only = tickets.frm_named(a[0]), set(a[1:])
    folder = str(tickets.frm_folder(cy, ROOT))
    if again and not words:
        raise SystemExit("demoaudio: --again goes with --words: new words are read before they are recorded")
    if checked:
        if not only or write:
            raise SystemExit("demoaudio: --checked names the tickets whose words were read, and goes alone")
        for t in sorted(only):
            path = os.path.join(folder, t + ".json")
            d = json.load(open(path))
            d["checked"] = digest(d["lines"], d["slides"], d["name"])
            json.dump(d, open(path, "w"), indent=1, ensure_ascii=False)
            print("%s: checked" % t)
        return
    todo = []
    for f in features(cy):
        if only and f["ticket"] not in only:
            continue
        if not f["lead"] or not daemon_of(f["lead"]):
            print("%-6s left out: no channel, or its channel has no daemon" % f["ticket"])
            continue
        print("%-6s %-10s %-11s %s%s" % (f["ticket"], f["lead"], daemon_of(f["lead"])[0], short(f["title"]), "".join(
            "  + %s (%s)" % (daemon_of(l)[0], l) for l in f["others"])), flush=True)
        todo.append(f)
    if not write:
        return
    who = {l: daemon_of(l) for f in todo for l in [f["lead"]] + f["others"]}
    people = personas(sorted({n for _, n in who.values()}))
    os.makedirs(folder, exist_ok=True)
    failed = []
    for f in todo:
        kept = os.path.join(folder, f["ticket"] + ".json")
        try:
            if words:
                if os.path.exists(kept) and not again:
                    print("%s: has its words already (--again writes new ones)" % f["ticket"])
                    continue
                for tries in range(3):
                    try:
                        lines, slides, name_of = write_words(f, who, people)
                        break
                    except RuntimeError:
                        if tries == 2:
                            raise
                save(f, folder, who, [{"speaker": n, "text": t} for n, t in lines], slides, name_of, None, [], None)
                print("%s: written, %d words, to be checked" % (f["ticket"], sum(len(t.split()) for _, t in lines)), flush=True)
                continue
            if not os.path.exists(kept):
                raise RuntimeError("it has no words yet (--words)")
            d = json.load(open(kept))
            if d.get("checked") != digest(d["lines"], d["slides"], d["name"]):
                raise RuntimeError("its words have not been checked, or changed since (--checked)")
            lines, slides, name_of = [[c["speaker"], c["text"]] for c in d["lines"]], d["slides"], d["name"]
            f["lead"], f["others"] = d["lane"], [x["lane"] for x in d["with"]]
            print("%s: %.0f s" % (f["ticket"], record(f, folder, people, who, lines, slides, name_of)), flush=True)
        except (OSError, RuntimeError, KeyError, ValueError) as e:
            failed.append(f["ticket"])
            print("%s: FAILED, %s" % (f["ticket"], e), flush=True)
    if failed:
        raise SystemExit("demoaudio: not made: " + ", ".join(failed))


if __name__ == "__main__":
    main()
