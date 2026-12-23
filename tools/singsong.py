#!/usr/bin/env python3
"""T-614: a daemon's WHOLE SONG sung in its own voice over its own music -- for the book's recording, and for the ear.

    python3 tools/singsong.py OUT.mp3 NAME|NUMBER [--shiny]   # one daemon's song: every verse, the chorus between
    python3 tools/singsong.py --ids NUMBER [--shiny]          # what its song is sung from, sung or not (nothing asked)
    python3 tools/singsong.py OUT.mp3 NAME|NUMBER --own       # its own verse alone, as SUNG INTO BEING plays it

The user (2026-11-23): the full book's recording "is not just the reading, but also the songs are played", the quotes
"sung in a way that it flows with the music as real lyrics". The voice is the one the user kept on 2026-12-05 (T-614:
"Good, carry on"): each daemon's own, its companion recipe made to sing at roverbyteseer's singing door (C-710,
companion seer/singing, :4003). The parts, their words and the recipe are the companion's own (server/src/machine/
sungverses.ts sungParts and sungId, psyche/voices.ts voiceRecipe), read by running that code, so the book sings exactly
what the app does. Each part is asked of the door once and kept under ~/.cache/daemons/singsong/shelf by everything it
is sung from; a take the door no longer gives is kept in audio/sung-kept and put on the shelf first. The music is
gensongs.render, as tools/gensung.py lays it. tools/bookaudio.py calls whole() for a line of kind "song". The door's
key is LiteLLM's: LITELLM_KEY, else the companion's seer/.seer. Never printed. DRAFT.
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gensongs as g

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMPANION = os.path.realpath(os.environ.get("COMPANION", os.path.join(ROOT, "..", "daemons-companion")
                                            if os.path.isdir(os.path.join(ROOT, "..", "daemons-companion"))
                                            else os.path.expanduser("~/Projects/daemons-companion")))
SERVER = os.path.join(COMPANION, "server")
CACHE = os.environ.get("SINGSONG_CACHE", os.path.expanduser("~/.cache/daemons/singsong"))
DOOR = os.environ.get("SING_URL", "http://127.0.0.1:4003")
MUSIC_LEVEL, VOICE_LEVEL = 0.55, 1.0      # mix.py's, which made roverbyte_hub.mp3; the voice comes normalised to 0.85
KEPT = os.path.join(ROOT, "audio", "sung-kept")   # takes the door no longer gives: kept.json, and <id>.m4a for each

#  The companion's own code, run: a species' sung parts in its own voice, each asked of the door when not kept.
TS = r"""
import { readFileSync } from "node:fs";
import { SungVerses, sungParts, sungId } from "%(server)s/src/machine/sungverses.ts";
import { songOf, withChorus } from "%(server)s/src/damagotchi/ownsong.ts";
import { voiceRecipe } from "%(server)s/src/psyche/voices.ts";
const [species, shiny, ask, shelf, base, own] = process.argv.slice(2);
const row = JSON.parse(readFileSync("%(server)s/data/species.json", "utf8"))[species];
if (!row) { console.error(`no species ${species}`); process.exit(2); }
const recipe = voiceRecipe({ types: row.types, category: row.category, species: Number(species) }, null, "");
//  own: the form's own verse alone (its part is named f<species>), in its own voice
const mine = (p: { name: string }) => own !== "1" || p.name === `f${Number(species)}`;
const parts = sungParts(Number(species), shiny === "1").filter(mine);
const verses = songOf(Number(species), shiny === "1");
//  the music: every part as the app plays the whole song, its sung part beside it (sungParts leaves out a wordless one)
const music = withChorus(verses, verses.map(() => 1)).parts.filter((m) => own !== "1" || m.name === row.name);   // a part of the music is named for its daemon
const out = { species: Number(species), name: row.name, recipe, parts: [] as unknown[],
              music: music.map((m) => ({ name: m.name, bpm: m.bpm, notes: m.notes, bass: m.bass, sung: m.sung?.length ? 1 : 0 })) };
if (ask === "1") {
  const key = process.env.LITELLM_KEY ?? "";
  const kept = new SungVerses(shelf, () => ({ base, key }));
  for (const p of parts) kept.ask(p, recipe, Number(species));
  await kept.idle();
  for (const p of parts) {
    const s = kept.have(p, recipe)!;
    out.parts.push({ ...p, id: s.id, state: s.state, error: s.error ?? null, file: s.state === "ready" ? `${shelf}/${s.id}.m4a` : null });
  }
} else for (const p of parts) out.parts.push({ ...p, id: sungId(p, recipe) });
console.log(JSON.stringify(out));
"""


def key():
    k = os.environ.get("LITELLM_KEY", "")
    if not k:
        try:
            for line in open(os.path.join(COMPANION, "seer", ".seer"), encoding="utf-8"):
                if line.startswith("LITELLM_MASTER_KEY="):
                    k = line.split("=", 1)[1].strip().strip("\"'")
        except OSError:
            pass
    return k


def keep(shelf):
    """Each take in audio/sung-kept is put on the shelf as sung, so the door is never asked for it again."""
    try:
        rows = json.load(open(os.path.join(KEPT, "kept.json"), encoding="utf-8"))
    except OSError:
        return
    path = os.path.join(shelf, "sung.json")
    try:
        sung = json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        sung = []
    moved = False
    for row in rows:
        src, dst = os.path.join(KEPT, row["id"] + ".m4a"), os.path.join(shelf, row["id"] + ".m4a")
        have = next((x for x in sung if x["id"] == row["id"]), None)
        if have and have["state"] == "ready" and os.path.exists(dst) and open(dst, "rb").read() == open(src, "rb").read():
            continue
        shutil.copyfile(src, dst)
        sung = [x for x in sung if x["id"] != row["id"]] + [{
            "id": row["id"], "part": row["part"], "species": row["species"], "state": "ready", "asked": row["asked"],
            "made": row["made"], "seconds": row["seconds"], "bytes": os.path.getsize(dst), "played": None}]
        moved = True
    if moved:
        json.dump(sung, open(path + ".tmp", "w", encoding="utf-8"), indent=1)
        os.replace(path + ".tmp", path)


def song(species, shiny=False, ask=True, own=False):
    """The companion's word on a species' song: {species, name, recipe, parts: [{name, bpm, ring, notes, sung, id, ...}]}.
    With ask, every part is sung (or found kept) first, and each carries its file. With own, its own verse alone."""
    shelf = os.path.join(CACHE, "shelf")
    os.makedirs(shelf, exist_ok=True)
    if ask:
        keep(shelf)
    with tempfile.NamedTemporaryFile("w", suffix=".mts", dir=SERVER, prefix=".singsong-", delete=False) as f:
        f.write(TS % {"server": SERVER})
    try:
        env = dict(os.environ, LITELLM_KEY=key()) if ask else dict(os.environ)
        r = subprocess.run(["npx", "--no-install", "tsx", f.name, str(int(species)), "1" if shiny else "0",
                            "1" if ask else "0", shelf, DOOR, "1" if own else "0"], cwd=SERVER, capture_output=True, text=True, env=env)
    finally:
        os.unlink(f.name)
    if r.returncode:
        raise SystemExit("singsong: the companion's code said\n" + r.stderr[-1500:])
    return json.loads(r.stdout.strip().splitlines()[-1])


#  The same ids for many songs at once: a book of four hundred asks in one run, not four hundred.
TS_IDS = r"""
import { readFileSync } from "node:fs";
import { sungParts, sungId } from "%(server)s/src/machine/sungverses.ts";
import { voiceRecipe } from "%(server)s/src/psyche/voices.ts";
const rows = JSON.parse(readFileSync("%(server)s/data/species.json", "utf8"));
const out = (JSON.parse(process.argv[2]) as [number, boolean, boolean][]).map(([species, shiny, own]) => {
  const row = rows[species];
  if (!row) { console.error(`no species ${species}`); process.exit(2); }
  const recipe = voiceRecipe({ types: row.types, category: row.category, species: Number(species) }, null, "");
  return sungParts(Number(species), shiny).filter((p) => !own || p.name === `f${Number(species)}`).map((p) => sungId(p, recipe));
});
console.log(JSON.stringify(out));
"""


def ids_many(items):
    """ids() for each (species, shiny, own), in one run of the companion's code."""
    if not items:
        return []
    with tempfile.NamedTemporaryFile("w", suffix=".mts", dir=SERVER, prefix=".singsong-", delete=False) as f:
        f.write(TS_IDS % {"server": SERVER})
    try:
        r = subprocess.run(["npx", "--no-install", "tsx", f.name, json.dumps([[int(n), bool(sh), bool(o)] for n, sh, o in items])],
                           cwd=SERVER, capture_output=True, text=True)
    finally:
        os.unlink(f.name)
    if r.returncode:
        raise SystemExit("singsong: the companion's code said\n" + r.stderr[-1500:])
    return [hashlib.sha256(json.dumps(x).encode()).hexdigest()[:16] for x in json.loads(r.stdout.strip().splitlines()[-1])]


def ids(species, shiny=False, own=False):
    """What the song is sung from, as one short hash (for bookaudio's sources): nothing is asked of the door."""
    s = song(species, shiny, ask=False, own=own)
    return hashlib.sha256(json.dumps([p["id"] for p in s["parts"]]).encode()).hexdigest()[:16]


def decode(path, sr):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def resample(y, a, b):
    if a == b or not len(y):
        return y.astype(np.float32)
    n = int(round(len(y) * b / a))
    return np.interp(np.linspace(0, len(y) - 1, n), np.arange(len(y)), y).astype(np.float32)


def whole(species, shiny=False, sr=g.SR, own=False):
    """The whole song, every part's music with its voice laid on from its first note, at sr. Kept by what it is sung
    from, so a book recorded again asks nothing. With own, the form's own verse alone."""
    s = song(species, shiny, ask=True, own=own)
    if not s["parts"]:
        raise SystemExit("singsong: %s has no verse of its own to sing" % s["name"])
    bad = [p for p in s["parts"] if not p.get("file")]
    if bad:
        raise SystemExit("singsong: %s's %s not sung (%s)" % (s["name"], bad[0]["name"], bad[0].get("error") or bad[0]["state"]))
    made = os.path.join(CACHE, "whole", "%s.f32" % hashlib.sha256(json.dumps(
        [[p["id"] for p in s["parts"]], MUSIC_LEVEL, VOICE_LEVEL, g.SR]).encode()).hexdigest()[:20])
    if not os.path.exists(made):
        out, sung = [], iter(s["parts"])
        for m in s["music"]:
            music = g.render([{**m, "notes": [[n[0], n[1], 0] for n in m["notes"]]}], [1.0]) * MUSIC_LEVEL
            voice = decode(next(sung)["file"], g.SR) * VOICE_LEVEL if m["sung"] else np.zeros(0, np.float32)
            mix = np.zeros(max(len(music), len(voice)), np.float32)
            mix[:len(music)] += music
            mix[:len(voice)] += voice
            out.append(mix / (np.abs(mix).max() or 1) * 0.9)
        os.makedirs(os.path.dirname(made), exist_ok=True)
        np.concatenate(out).astype(np.float32).tofile(made + ".part")
        os.replace(made + ".part", made)
    return resample(np.fromfile(made, dtype=np.float32), g.SR, sr)


def number(name):
    if str(name).isdigit():
        return int(name)
    rows = json.load(open(os.path.join(SERVER, "data", "species.json"), encoding="utf-8"))
    for k, row in rows.items():
        if str(row.get("name", "")).upper() == str(name).upper():
            return int(k)
    raise SystemExit("singsong: no daemon named %s" % name)


def main():
    a = sys.argv[1:]
    shiny, own = "--shiny" in a, "--own" in a
    a = [x for x in a if x not in ("--shiny", "--own")]
    if a[:1] == ["--ids"] and len(a) == 2:
        s = song(number(a[1]), shiny, ask=False, own=own)
        print(s["name"], ids(number(a[1]), shiny, own), " ".join(p["name"] for p in s["parts"]))
        return
    if len(a) != 2:
        raise SystemExit(__doc__)
    y = whole(number(a[1]), shiny, own=own)
    g.mp3(a[0], y)
    print("%s: %.1f s" % (a[0], len(y) / g.SR))


if __name__ == "__main__":
    main()
