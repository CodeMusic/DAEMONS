#!/usr/bin/env python3
"""A blog post read aloud by the daemon who wrote it, as an MP3 (THE EDITORIAL BAND, docs/superpowers/specs).

    python3 tools/readpost.py post.md OUT.mp3 --title "Correct, and Open"     # LANGMUSAI reads a file
    python3 tools/readpost.py post.md --title "..." --words                   # only what would be said, to look over
    python3 tools/blog.py reading 12 --record                                 # an entry of the blog, recorded and brought to it

Each daemon has one fixed voice (bookaudio.DAEMON_VOICE), so it is the same in every paragraph and every post; a daemon with
none is refused, for the user picks it by ear from three samples first. Links say their words, a picture its description, a
block of code is left to the page, and every daemon is said DAY-mon. Each paragraph is kept under BOOKAUDIO_CACHE by its words
and its voice, so a changed word reads that paragraph again and no other. Needs what tools/bookaudio.py needs.
"""
import argparse
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

PACE = (0.2, 0.8)          # seconds a word: outside this, something was dropped or stuck
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]")
ABBREVIATED = re.compile(r"\b(Mr|Mrs|Ms|Dr|St|vs|etc|e\.g|i\.e)\.$")


FENCE = re.compile(r"\s*(?:(?:[-*+]|\d{1,3}[.)])\s+)?(?:(`{3,})[^`]*|(~{3,}).*)$")
RULE = re.compile(r"\s*(?:([-*_])(?:\s*\1){2,}|=+)\s*$")
TABLE = re.compile(r"\s*\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)+\|?\s*$|\s*\|\s*:?-+:?\s*\|\s*$")
WHERE = re.compile(r"\s{0,3}\[(?!\^)[^\]]+\]:\s*(?:<[^>]*>|\S+)(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*$")      # where a link points


def inline(t):
    """A line of Markdown as it is said: its words and none of its marks."""
    kept = []

    def keep(m):
        kept.append(m[2].strip())
        return f"\x00{len(kept) - 1}\x00"
    t = re.sub(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)", keep, t)                  # code first: its marks are its words
    t = re.sub(r"\\([\\`*_{}\[\]()#+.!~>|<-])", lambda m: keep((None, None, m[1])), t)
    t = re.sub(r"!\[([^\]]*)\]\([^)]*\)", lambda m: f"A picture: {m[1].rstrip('.')}." if m[1].strip() else "", t)
    t = re.sub(r"\[([^\]]+)\](?:\((?:[^()]|\([^()]*\))*\)|\[[^\]]*\])", r"\1", t)
    t = re.sub(r"^\s*\[\^[^\]]+\]:\s*|\[\^[^\]]+\]", "", t)
    t = re.sub(r"<(?:https?://|mailto:)[^>]+>|\bhttps?://[^\s<>]*[^\s<>.,;:!?)\]\"'*_]", "", t)
    t = re.sub(r"</?[a-zA-Z][^>]*>", "", t)
    was = None
    while was != t:                                                           # marks inside marks
        was = t
        t = re.sub(r"(\*{1,3}|~~)(?=[^\s*])((?:(?!\1).)+?)(?<=\S)\1", r"\2", t)
        t = re.sub(r"(?<!\w)(_{1,3})(?=[^\s_])((?:(?!\1).)+?)(?<=\S)\1(?!\w)", r"\2", t)
    t = html.unescape(EMOJI.sub("", t))
    t = re.sub(r"\(\s*\)", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r" ([.,;:!?])(?=\s|$)", r"\1", t)
    return re.sub(r"\x00(\d+)\x00", lambda m: kept[int(m[1])], t)


def ended(t):
    """A line said on its own ends as a sentence does."""
    return t if re.search(r"[.!?:;,…][\"'”’)]*$", t) else t + "."


def said(markdown):
    """The paragraphs of a post, in the order they are said."""
    t = re.sub(r"<!--.*?-->", "", markdown.replace("\r\n", "\n"), flags=re.S)
    rows = [re.sub(r"^\s*(?:>\s?)+", "", r).rstrip() for r in t.split("\n")]
    out, cur, fence, listed, table = [], [], "", False, False

    def close():
        nonlocal listed
        line = inline(" ".join(cur))
        cur.clear()
        listed = False
        if re.search(r"\w", line):
            out.append(ended(line))

    for n, line in enumerate(rows):
        if fence:                                                             # code is for the eye
            if re.fullmatch(re.escape(fence[0]) + "{%d,}" % len(fence), line.strip()):
                fence = ""
            continue
        opened = FENCE.match(line)
        if opened:
            close()
            fence = opened[1] or opened[2]
            continue
        if not line.strip() or RULE.match(line) or TABLE.match(line) or (not cur and WHERE.match(line)):
            table = bool(TABLE.match(line))
            close()
            continue
        head = re.match(r"\s{0,3}#{1,6}\s+(.*?)(?:\s+#+)?$", line)
        item = re.match(r"\s*(?:[-*+]|(\d{1,3})[.)])\s+(?:\[[ xX]\]\s+)?(.*)$", line)
        if item and cur and not listed and item[1] not in (None, "1"):
            item = None                                                       # "in / 42. Then": a line that wrapped
        row = "|" in line and (table or (n + 1 < len(rows) and TABLE.match(rows[n + 1])))
        if head or item or row:
            close()
        listed = listed or bool(item)
        cur.append(head[1] if head else item[2] if item else ", ".join(c.strip() for c in line.strip().strip("|").split("|")) if row else line.strip().rstrip("\\"))
        if head or row:
            close()
    close()
    return out


def sentences(t):
    """A paragraph a sentence at a time, never parted after Mr. or e.g."""
    out = []
    for s in re.split(r"(?<=[.?!:])[\"”’]? +(?=\S)", t):
        if out and ABBREVIATED.search(out[-1]):
            out[-1] += " " + s
        elif s.strip():
            out.append(s)
    return out


def lines(title, markdown):
    import bookaudio as ba
    return [ba.speakable(p) for p in [ended(title.strip())] + said(markdown)]


def record(title, markdown, number, out, name="LANGMUSAI", say=print):
    """Read it to OUT. Answers its length in seconds."""
    import bookaudio as ba
    if number not in ba.DAEMON_VOICE:
        raise SystemExit(f"readpost: daemon {number} has no voice yet. The user picks one by ear from three samples, then it goes in bookaudio.DAEMON_VOICE.")
    if not hasattr(ba, "np"):
        raise SystemExit("readpost: recording needs numpy, soundfile, kokoro-onnx and ffmpeg (tools/bookaudio.py says where from).")
    v, np, sf, text = ba.DAEMON_VOICE[number], ba.np, ba.sf, lines(title, markdown)
    clips = Path(ba.CACHE) / f"post-{number}"
    clips.mkdir(parents=True, exist_ok=True)
    k = style = None
    parts = []
    for i, p in enumerate(text):
        wav = clips / (hashlib.sha1(json.dumps([p, v["blend"], v["speed"], v["sentence"]], sort_keys=True).encode()).hexdigest()[:20] + ".wav")
        if not wav.exists():
            if k is None:
                from kokoro_onnx import Kokoro
                k = Kokoro(f"{ba.KOKORO}/kokoro-v1.0.onnx", f"{ba.KOKORO}/voices-v1.0.bin")
                style = sum(k.get_voice_style(n) * w for n, w in v["blend"].items()).astype(np.float32)
            got = []
            for s in sentences(p):
                got += [k.create(s, voice=style, speed=v["speed"], lang="en-us")[0], ba.silence(v["sentence"])]
            part = wav.with_suffix(".part")
            sf.write(part, np.concatenate(got), ba.SR, subtype="FLOAT", format="WAV")
            os.replace(part, wav)                                    # whole or not at all
        parts += [sf.read(wav, dtype="float32")[0], ba.silence(v["title"] if i == 0 else v["para"])]
        say(f"  {i + 1}/{len(text)}")
    sound = np.concatenate(parts)
    seconds, count = len(sound) / ba.SR, sum(len(p.split()) for p in text)
    if count > 20 and not PACE[0] <= seconds / count <= PACE[1]:
        raise SystemExit(f"readpost: {seconds:.0f} seconds for {count} words cannot be right; nothing is written.")
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="daemons-post-") as work:
        whole, mp3 = f"{work}/post.wav", f"{work}/post.mp3"
        sf.write(whole, sound, ba.SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", whole, "-af",
                        f"rubberband=pitch={2 ** (v['pitch'] / 12):.5f},alimiter=limit=0.89:level=disabled",
                        "-metadata", f"title={title} (DRAFT)", "-metadata", f"artist={name}", "-metadata", "album=THE BLOG",
                        "-ac", "1", "-c:a", "libmp3lame", "-b:a", "96k", mp3], check=True)
        out.write_bytes(Path(mp3).read_bytes())
    return seconds


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    a.add_argument("file"); a.add_argument("out", nargs="?"); a.add_argument("--title", required=True)
    a.add_argument("--daemon", type=int, default=399); a.add_argument("--words", action="store_true")
    a = a.parse_args(argv)
    text = Path(a.file).read_text(encoding="utf-8")
    if a.words or not a.out:
        print("\n\n".join(lines(a.title, text)))
        return
    print(f"{record(a.title, text, a.daemon, a.out):.0f} seconds -> {a.out}")


if __name__ == "__main__":
    main()
