#!/usr/bin/env python3
"""T-621: THE WIRE's bridge (a spike; docs/wire-spike.md) -- a local model writes what a person in the town says.

    python3 tools/wire_bridge.py [--elf engineGba/daemonsContent_debug.elf] [--model daemons-npc-spike]
                                 [--ollama http://127.0.0.1:11434] [--openai URL --key-env NAME] [--log FILE]
    python3 tools/wire_bridge.py --dry "BLANCHE TOWN" 6       # one line, printed and encoded, no emulator
    python3 tools/wire_bridge.py --measure 30 --openai http://127.0.0.1:4000/v1 --key-env LITELLM_MASTER_KEY \
        --model tiiny-35b                                     # T-632: N asks; times, first-try rate, the lines

It connects to tools/wire_host.lua in mGBA (127.0.0.1:8891), tells it where gDaemonsWire and gStringVar4 are in this
build, and waits. When the game asks (a wired person was talked to), it reads the player's name out of RAM, asks the
model for one short line in that person's voice, wraps it to the message box (208px a line, two lines a box, at most
two boxes -- the engine's own glyph widths, tools/fontwidth.py), encodes it through charmap.txt and sends it back.
A line the model gets wrong (a word the game never says, a character the font has not got, too long) is asked for
once more, then given up: the game says its written line instead. Every ask is logged with its time.

A LOCAL MODEL ONLY: Ollama on this machine by default, or any OpenAI-compatible /v1 (the Tiiny, roverbyteseer's
LiteLLM) with --openai and a key read from an environment variable. Never the paid one (CLAUDE.md).
"""
import argparse, json, os, re, socket, subprocess, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from fontwidth import font  # noqa: E402

GBA = os.path.join(ROOT, "engineGba")
BOX_PX, LINES, BOXES = 208, 2, 2
NEWLINE, PROMPT_CLEAR, EOS = 0xFE, 0xFB, 0xFF

#  Who is wired, and in what voice. (map, local id) -> a sketch of the person; DRAFT, like every word the game says.
PERSONAS = {
    ("PalletTown", 2): "a heavy, kindly man who stands by the town's road. He keeps his things in the PORT, the "
                       "machine that holds daemons without running them, and wonders what that is like from the "
                       "inside. He is curious and slow-spoken.",
}
DEFAULT_PERSONA = "a person who lives here and is glad of a passer-by."

SYSTEM = ("You are {persona} You live in {town}. It is {when}. Someone called {name} has stopped to talk to you. "
          "Say ONE thing to them, at most {chars} characters, in plain spoken words, as yourself. "
          "No emoji, no quotation marks, no stage directions. The creatures here are called daemons; never call them "
          "anything else. Do not mention computers, AI, games or players.")

#  words the game never says, in any line (CLAUDE.md: the creatures are DAY-mons, never the word they are taken for)
BANNED = re.compile(r"pok[eé]mon|\bdemons?\b|\bAI\b|\bgames?\b|\bplayers?\b|\bNintendo\b|\bmodel\b", re.I)


WIRE_FOOTER = 3968   # offsetof(struct SaveSector, unused): SECTOR_DATA_SIZE (include/save.h)


def symbols(elf):
    out = subprocess.run(["arm-none-eabi-nm", elf], capture_output=True, text=True, check=True).stdout
    sym = {}
    for line in out.splitlines():
        p = line.split()
        if len(p) == 3:
            sym[p[2]] = int(p[0], 16)
    #  T-631: gDaemonsWire is the unused footer of gSaveDataBuffer in every build (daemons_wire.h); an older DEBUG .elf
    #  still names its own
    if "gDaemonsWire" not in sym:
        if "gSaveDataBuffer" not in sym:
            sys.exit("wire_bridge: %s has neither gDaemonsWire nor gSaveDataBuffer" % elf)
        sym["gDaemonsWire"] = sym["gSaveDataBuffer"] + WIRE_FOOTER
    return sym


def map_names():
    """{(group, num): (folder, the town's name as the game prints it)}"""
    groups = json.load(open(os.path.join(GBA, "data/maps/map_groups.json")))
    secs = {s["id"]: s.get("name", s["id"]) for s in
            json.load(open(os.path.join(GBA, "src/data/region_map/region_map_sections.json")))["map_sections"]}
    names = {}
    for g, group in enumerate(groups["group_order"]):
        for n, folder in enumerate(groups[group]):
            try:
                m = json.load(open(os.path.join(GBA, "data/maps", folder, "map.json")))
                names[(g, n)] = (folder, secs.get(m.get("region_map_section"), folder))
            except OSError:
                names[(g, n)] = (folder, folder)
    return names


class Encoder:
    def __init__(self, tables=None):
        self.widths, self.cm = tables or font()     # tables: wire_retroarch.py's pack, where there is no engineGba
        self.back = {v: k for k, v in self.cm.items() if len(k) == 1}

    def width(self, word):
        return sum(self.widths[self.cm[c]] for c in word)

    def clean(self, text):
        text = text.strip().strip('"').replace("’", "'").replace("‘", "'").replace("—", "-")
        text = text.replace("“", "").replace("”", "").replace("…", "...")
        text = re.sub(r"\s+", " ", text)
        return text

    def wrap(self, text):
        """[[line, line], [line, line]] or None if it does not fit, or a character has no glyph"""
        if any(c not in self.cm for c in text if c != " "):
            return None
        space = self.widths[self.cm[" "]]
        lines, cur, w = [], [], 0
        for word in text.split(" "):
            ww = self.width(word)
            if ww > BOX_PX:
                return None
            if cur and w + space + ww > BOX_PX:
                lines.append(" ".join(cur)); cur, w = [], 0
            w = ww if not cur else w + space + ww
            cur.append(word)
        if cur:
            lines.append(" ".join(cur))
        if len(lines) > LINES * BOXES:
            return None
        return [lines[i:i + LINES] for i in range(0, len(lines), LINES)]

    def encode(self, boxes):
        out = []
        for b, box in enumerate(boxes):
            if b:
                out.append(PROMPT_CLEAR)
            for l, line in enumerate(box):
                if l:
                    out.append(NEWLINE)
                out += [self.cm[c] for c in line]
        return bytes(out)

    def decode(self, raw):
        return "".join(self.back.get(b, "?") for b in raw if b != EOS).strip()


class Mind:
    def __init__(self, a):
        self.a = a

    def ask(self, system, prompt):
        if self.a.openai:
            #  disable_fallbacks: LiteLLM's tiiny-9b and tiiny-35b fall back, at the end of the chain, to OpenRouter -- a
            #  paid mind. The bridge asks one local mind and takes no other (CLAUDE.md); other servers ignore the field.
            body = {"model": self.a.model, "max_tokens": 60, "temperature": 0.8, "disable_fallbacks": True,
                    "chat_template_kwargs": {"enable_thinking": False},   # T-632: the Tiiny's Qwen thinks away its tokens otherwise
                    "messages": [{"role": "system", "content": system}, {"role": "user", "content": prompt}]}
            req = urllib.request.Request(self.a.openai.rstrip("/") + "/chat/completions", json.dumps(body).encode(),
                                         {"Content-Type": "application/json",
                                          "Authorization": "Bearer " + os.environ.get(self.a.key_env, "")})
            r = json.load(urllib.request.urlopen(req, timeout=60))
            if "openrouter" in str(r.get("model", "")).lower():
                raise RuntimeError("answered by a paid mind (%s): refused" % r.get("model"))
            self.by = r.get("model")
            return r["choices"][0]["message"]["content"]
        body = {"model": self.a.model, "system": system, "prompt": prompt, "stream": False, "keep_alive": "10m",
                "options": {"num_predict": 60, "temperature": 0.8}}
        req = urllib.request.Request(self.a.ollama.rstrip("/") + "/api/generate", json.dumps(body).encode(),
                                     {"Content-Type": "application/json"})
        return json.load(urllib.request.urlopen(req, timeout=60))["response"]


def when():
    h = time.localtime().tm_hour
    return ("night" if h < 5 or h >= 21 else "early morning" if h < 9 else "the middle of the day" if h < 17
            else "evening")


def line_for(mind, enc, town, folder, speaker, name):
    persona = PERSONAS.get((folder, speaker), DEFAULT_PERSONA)
    system = SYSTEM.format(persona=persona, town=town.title(), when=when(), name=name or "a traveller", chars=90)
    tries = []
    for attempt in range(2):
        t = time.time()
        try:
            raw = mind.ask(system, "They say hello. What do you say?")
        except Exception as e:      # a busy or absent mind: give up, and the game says its written line
            tries.append({"error": str(e)[:120], "ok": False, "s": round(time.time() - t, 2)})
            break
        text = enc.clean(raw.split("\n")[0])
        boxes = None if BANNED.search(text) else enc.wrap(text)
        tries.append({"raw": raw.strip(), "text": text, "ok": bool(boxes), "s": round(time.time() - t, 2)})
        if boxes:
            return enc.encode(boxes), text, tries
    return None, None, tries


def measure(mind, enc, n):
    """T-632: n asks as the game would make them, one after another; what a player waits, and how often it is usable."""
    rows = []
    for i in range(n):
        t = time.time()
        raw, text, tries = line_for(mind, enc, "BLANCHE TOWN", "PalletTown", 2, "RED")
        rows.append({"s": round(time.time() - t, 2), "first": tries[0], "tries": len(tries), "text": text})
        print("%2d  %5.2f s  %s  %s" % (i + 1, rows[-1]["s"], "first try" if tries[0].get("ok") else
              ("second try" if text else "WRITTEN LINE"), text or tries[-1].get("error") or tries[-1].get("raw")))
    one = sorted(r["first"]["s"] for r in rows if "error" not in r["first"])
    waits = sorted(r["s"] for r in rows)
    pct = lambda v, q: v[min(len(v) - 1, int(q * len(v)))] if v else None
    print(json.dumps({"by": getattr(mind, "by", None), "asks": n,
                      "first_try_usable": sum(1 for r in rows if r["first"].get("ok")),
                      "usable": sum(1 for r in rows if r["text"]),
                      "errors": sum(1 for r in rows if "error" in r["first"]),
                      "one_ask_s": {"min": one[0] if one else None, "median": pct(one, .5), "p90": pct(one, .9),
                                    "max": one[-1] if one else None},
                      "player_waits_s": {"median": pct(waits, .5), "p90": pct(waits, .9), "max": waits[-1]}}, indent=1))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--elf", default=os.path.join(GBA, "daemonsContent_debug.elf"))
    ap.add_argument("--model", default="daemons-npc-spike")
    ap.add_argument("--ollama", default="http://127.0.0.1:11434")
    ap.add_argument("--openai", help="an OpenAI-compatible /v1 instead of Ollama (local minds only)")
    ap.add_argument("--key-env", default="WIRE_MIND_KEY", help="the environment variable holding --openai's key")
    ap.add_argument("--port", type=int, default=8891)
    ap.add_argument("--log", default=os.path.join(ROOT, ".theatre", "wire.log.jsonl"))
    ap.add_argument("--dry", nargs=2, metavar=("TOWN", "SPEAKER"), help="one line, no emulator")
    ap.add_argument("--measure", type=int, metavar="N", help="T-632: N asks, no emulator; the times and the rates")
    a = ap.parse_args()
    if a.openai and "openrouter" in a.openai:
        sys.exit("wire_bridge: a local mind only -- never the paid one")
    enc, mind = Encoder(), Mind(a)

    if a.measure:
        return measure(mind, enc, a.measure)

    if a.dry:
        t = time.time()
        raw, text, tries = line_for(mind, enc, a.dry[0], "PalletTown", int(a.dry[1]), "RED")
        print(json.dumps({"text": text, "bytes": raw.hex() if raw else None, "by": getattr(mind, "by", None), "tries": tries,
                          "s": round(time.time() - t, 2)}, indent=1))
        return

    sym, maps = symbols(a.elf), map_names()
    os.makedirs(os.path.dirname(a.log), exist_ok=True)
    s = socket.create_connection(("127.0.0.1", a.port))
    f = s.makefile("rw", newline="\n")

    def send(line):
        f.write(line + "\n"); f.flush()

    def read_ram(addr, n):
        send("READ %d %d" % (addr, n))
        while True:
            line = f.readline().strip()
            if line.startswith("MEM "):
                return bytes.fromhex(line[4:])

    send("HELLO %d %d" % (sym["gDaemonsWire"], sym["gStringVar4"]))
    print("wire_bridge: connected; gDaemonsWire 0x%08X, model %s" % (sym["gDaemonsWire"], a.model), flush=True)
    for line in f:
        p = line.split()
        if not p or p[0] != "ASK":
            continue
        seq, speaker, group, num = map(int, p[1:5])
        t0 = time.time()
        folder, town = maps.get((group, num), ("?", "?"))
        sb2 = int.from_bytes(read_ram(sym["gSaveBlock2Ptr"], 4), "little")
        name = enc.decode(read_ram(sb2, 8).split(b"\xff")[0])
        try:
            raw, text, tries = line_for(mind, enc, town, folder, speaker, name)
        except Exception as e:  # a mind that is down is a written line, never a hang
            raw, text, tries = None, None, [{"error": str(e)}]
        send("SAY %d %s" % (seq, raw.hex()) if raw else "FAIL %d" % seq)
        rec = {"at": time.strftime("%Y-%m-%dT%H:%M:%S"), "seq": seq, "map": folder, "speaker": speaker,
               "name": name, "said": text, "tries": tries, "s": round(time.time() - t0, 2), "model": a.model}
        print(json.dumps(rec), flush=True)
        with open(a.log, "a") as lf:
            lf.write(json.dumps(rec) + "\n")


if __name__ == "__main__":
    main()
