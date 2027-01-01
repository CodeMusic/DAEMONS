#!/usr/bin/env python3
"""demopage.py -- the FRM's pages (T-648; FRM/README.md, "A demo page"): a cycle's demo, and the index of every cycle.

    python3 tools/demopage.py                          # what it would write
    python3 tools/demopage.py --write                  # FRM/index.html, and demo.html for every cycle with presentations
    python3 tools/demopage.py --bundle R1C1F OUT       # that demo with its pictures, sprites and sound in one folder, to send

A demo is made from what demoaudio.py (T-649) left in the cycle's folder, a .json and an .mp3 a feature: the presentation
plays, the pictures and slides change by its timestamps, and the words are under it. Only words a session checked are
shown. The pages are public and read-only; feedback, Submit and "Ask about this feature" are EUDAIMONIA's (E-27, E-28).
"""
import datetime
import html
import json
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tickets as tk  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FRM = ROOT / "FRM"
SITE = "https://dashboard.daemons.codemusic.ca/#ticket="
EXPORT = ROOT / "docs/tickets/redmine-export.json"
x = html.escape

CSS = """
:root{--paper:#f6f3ea;--ink:#23262b;--dim:#6b6a63;--line:#d8d2c0;--card:#fffdf6;--mark:#2f6f62;--stage:#1d2126;--stage-ink:#f3efe2;color-scheme:light dark}
@media(prefers-color-scheme:dark){:root{--paper:#16191d;--ink:#e9e5d8;--dim:#9a988d;--line:#31363c;--card:#1e2227;--mark:#7fc4b2;--stage:#0d0f12}}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.55 Georgia,"Iowan Old Style",serif}
main{max-width:60rem;margin:0 auto;padding:2.5rem 1.1rem 5rem}
h1{font-size:2rem;line-height:1.15;margin:0}
h2{font-size:1.35rem;line-height:1.25;margin:0}
.dates,.dim,small{color:var(--dim)}
.dates{margin:.35rem 0 0}
a{color:var(--mark)}
nav{display:flex;flex-wrap:wrap;gap:.4rem 1rem;margin:1.6rem 0 0}
.feature{margin:2.6rem 0 0;padding:1.3rem;background:var(--card);border:1px solid var(--line);border-radius:10px;scroll-margin-top:1rem}
.head{display:flex;gap:1rem;align-items:center}
.who{display:flex;flex:none}
img.sprite{width:64px;height:64px;image-rendering:pixelated;object-fit:contain}
img.sprite.speaking{animation:nod .5s steps(2) infinite}
@keyframes nod{50%{transform:translateY(-3px)}}
@media(prefers-reduced-motion:reduce){img.sprite.speaking{animation:none;outline:2px solid var(--mark)}}
.meta{margin:.2rem 0 0;font-size:.9rem;color:var(--dim)}
.desc{margin:.9rem 0}
.stage{position:relative;background:var(--stage);color:var(--stage-ink);border-radius:8px;aspect-ratio:16/10;display:grid;place-items:center;overflow:hidden}
.stage>div{position:absolute;inset:0;display:none;place-items:center;padding:1.2rem;text-align:center}
.stage>div.on{display:grid}
.stage img{max-width:100%;max-height:100%;object-fit:contain;image-rendering:auto}
.stage .slide{align-content:center;gap:.5rem}
.stage strong{font-size:clamp(1.2rem,4vw,2rem);font-weight:normal}
.stage ul{margin:.6rem 0 0;padding:0;list-style:none;font-size:clamp(1rem,2.6vw,1.25rem);opacity:.85}
audio{width:100%;margin:.8rem 0 0;display:block}
.said{margin:.9rem 0 0;padding:0;list-style:none}
.said button{all:unset;display:block;width:100%;box-sizing:border-box;cursor:pointer;padding:.2rem .6rem;border-left:3px solid transparent}
.said button:focus-visible{outline:2px solid var(--mark)}
.said .on{border-color:var(--mark)}
.said b{font:600 .72rem/1 ui-monospace,Menlo,monospace;letter-spacing:.04em;color:var(--dim);margin-right:.5rem}
.cycle{display:block;margin:1rem 0 0;padding:1rem 1.2rem;background:var(--card);border:1px solid var(--line);border-radius:10px}
.cycle p{margin:.3rem 0 0}
section.rev{margin-top:2.4rem}
"""

JS = """
for (const f of document.querySelectorAll('.feature')) {
  const a = f.querySelector('audio'); if (!a) continue;
  const shows = [...f.querySelectorAll('[data-at]')], lines = [...f.querySelectorAll('.said button')];
  const pick = (els, t, key) => { let on = els[0]; for (const e of els) if (+e.dataset[key] <= t + .02) on = e; return on; };
  const at = () => {
    const t = a.currentTime, s = pick(shows, t, 'at'), l = pick(lines, t, 'start'), going = !a.paused && !a.ended;
    for (const e of shows) e.classList.toggle('on', e === s);
    for (const e of lines) e.classList.toggle('on', going && e === l);
    for (const i of f.querySelectorAll('.sprite')) i.classList.toggle('speaking', going && !!l && i.dataset.who === l.dataset.who);
  };
  for (const ev of ['timeupdate', 'seeked', 'pause', 'ended']) a.addEventListener(ev, at);
  a.addEventListener('play', () => { for (const o of document.querySelectorAll('audio')) if (o !== a) o.pause(); at(); });
  for (const l of lines) l.addEventListener('click', () => { a.currentTime = +l.dataset.start; a.play(); });
  at();
}
"""


def page(title, body, js=""):
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f"<title>{x(title)}</title>\n<style>{CSS}</style>\n</head>\n<body>\n<main>\n{body}\n</main>\n"
            + (f"<script>{JS}</script>\n" if js else "") + "</body>\n</html>\n")


def folder(cy):
    return tk.frm_folder(cy, ROOT)


def features(cy):
    """Each checked presentation in the cycle's folder: the game's first, then by ticket."""
    out = []
    for f in sorted(folder(cy).glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        if isinstance(d, dict) and d.get("checked") and (f.parent / d.get("audio", "")).is_file():
            out.append(d)
    return sorted(out, key=lambda d: ("TCEB".index(d["tickets"][0][0]), int(re.sub(r"\D", "", d["tickets"][0]))))


def descriptions():
    """{ticket: its own words for itself}, from the public export: the bold title and no more."""
    out = {}
    if EXPORT.exists():
        for p in json.loads(EXPORT.read_text(encoding="utf-8"))["projects"].values():
            for i in p["issues"]:
                key = tk.cf(i).get("Ticket")
                m = re.match(r"\s*(?:~~)?\*\*(.+?)\*\*", i.get("description") or "", re.S)
                if key and m:
                    out[key] = re.sub(r"[`*_]", "", m.group(1)).strip()
    return out


def sprite(name):
    f = ROOT / "gfx/daemons" / f"{re.sub(r'[^a-z0-9]+', '_', name.lower()).strip('_')}_front.png"
    return f.relative_to(ROOT).as_posix() if f.is_file() else None


def section(d, words, link):
    key = d["tickets"][0]
    who = [(d["lead"], d["lane"])] + [(w["daemon"], w["lane"]) for w in d["with"]]
    pics = "".join(f'<img class="sprite" data-who="{x(n)}" src="{x(link(sprite(n)))}" alt="{x(n)}" title="{x(n)}, lane {x(l)}">'
                   for n, l in who if sprite(n))
    shows = []
    for s in d["shows"]:
        if "image" in s:
            # a filed picture's own name says what it shows: "22Nov2026 - T604 - stage 1, nine later forms - 30.png"
            alt = re.sub(r" - \d+$", "", Path(s["image"]).stem).split(" - ", 2)[-1]
            inner, cls = f'<img src="{x(link(s["image"]))}" alt="{x(alt)}" loading="lazy">', ""
        else:
            pts = "".join(f"<li>{x(p)}</li>" for p in s.get("points", []))
            inner, cls = f"<strong>{x(s['title'])}</strong>" + (f"<ul>{pts}</ul>" if pts else ""), ' class="slide"'
        shows.append(f'<div{cls} data-at="{s["at"]}">{inner}</div>')
    said = "".join(f'<li><button type="button" data-start="{l["start"]}" data-who="{x(l["speaker"])}"><b>{x(l["speaker"])}</b>{x(l["text"])}</button></li>'
                   for l in d["lines"])
    tickets = ", ".join(f'<a href="{SITE}{t}">{t}</a>' for t in d["tickets"])
    desc = " ".join(dict.fromkeys(words.get(t, "") for t in d["tickets"])).strip() or d["feature"]
    qa = f'<p class="desc"><b>QA:</b> {x(d["qa"])}</p>' if d.get("qa") else ""
    names = ", ".join(f"{n} (lane {l})" for n, l in who)
    return (f'<section class="feature" id="{key}">\n<div class="head"><div class="who">{pics}</div><div><h2>{x(d["name"][0].upper() + d["name"][1:])}</h2>'
            f'<p class="meta">{tickets} &middot; {x(names)}</p></div></div>\n<p class="desc">{x(desc)}</p>{qa}\n'
            f'<div class="stage">{"".join(shows)}</div>\n<audio controls preload="metadata" src="{x(link(d["audio"], here=True))}"></audio>\n'
            f'<ul class="said">{said}</ul>\n</section>')


def also(cy):
    """What showcase.json lists as also finished (T-930), or [] where there is no such list; a broken one is said."""
    f = folder(cy) / "showcase.json"
    try:
        got = json.loads(f.read_text(encoding="utf-8"))["also"]
    except FileNotFoundError:
        return []
    except (OSError, ValueError, KeyError, TypeError):
        got = None
    if not isinstance(got, list):
        print(f"{f}: not a list of what was also finished; the page is made without it", file=sys.stderr)
        return []
    return got


def finished(cy, shown=()):
    """The list at the foot of a demo, by channel in the list's order, those with none last; "" where there is nothing to
    list. A ticket in `shown` is a feature above and is not listed; an entry without its ticket and title is skipped."""
    channels = {}
    for t in also(cy):
        if isinstance(t, dict) and isinstance(t.get("ticket"), str) and isinstance(t.get("title"), str) and t["ticket"] not in shown:
            lane = t.get("lane")
            channels.setdefault(lane if isinstance(lane, str) else None, []).append(t)
    if not channels:
        return ""
    out = ""
    for lane in sorted(channels, key=lambda lane: not lane):
        items = "".join(f'<li><a href="{SITE}{x(t["ticket"])}">{x(t["ticket"])}</a> {x(t["title"])}</li>' for t in channels[lane])
        out += f'<h3>{x(lane or "No channel")}</h3><ul>{items}</ul>'   # "No channel" is DRAFT
    # "Also finished" is DRAFT; styled here, so a page with no list is byte for byte as it was
    return f'\n<section class="also" style="margin-top:2.6rem"><h2>Also finished</h2>{out}</section>'


def demo(cy, fs, link, home=True):
    words = descriptions()
    nav = "".join(f'<a href="#{d["tickets"][0]}">{x(d["name"])}</a>' for d in fs)
    back = '<p><a href="../index.html">Every cycle</a></p>' if home else ""
    retro = ' &middot; <a href="retro.html">The retro</a>' if home and (folder(cy) / "retro.html").exists() else ""
    return page(f"{cy['long']}: the demo",
                f'{back}<h1>{x(cy["long"])}</h1>\n<p class="dates">{x(tk.frm_dates(cy))}{retro}</p>\n<nav>{nav}</nav>\n'
                + "\n".join(section(d, words, link) for d in fs)
                + finished(cy, {t for d in fs for t in d["tickets"]}), js=True)


def from_folder(path, here=False):
    return quote(path) if here else "../../" + quote(path)


def cycles(today=None):
    """Every cycle up to the one running on today whose folder is there, oldest first."""
    now = tk.frm_cycle_on(today or datetime.date.today())
    every = (tk.frm_cycle(n) for n in range(now["n"] + 1)) if now else ()
    return [cy for cy in every if folder(cy).exists()]


def index(made):
    """`made`: the cycles whose demo.html is, or is about to be, there."""
    body = ["<h1>The FRM</h1>", '<p class="dates">Every Revolution and its cycles: what each did, shown by the daemons who did it.</p>']
    shown = [c for c in cycles() if c["name"] in made or (folder(c) / "retro.html").exists()]
    for rev in sorted({c["revolution"] for c in shown}, key=str):
        body.append(f'<section class="rev"><h2>Revolution {x(str(rev).lstrip("R"))}</h2>')
        for c in (c for c in shown if c["revolution"] == rev):
            at, fs = quote(folder(c).name), features(c)
            names = [d["name"] for d in fs]
            line = (f"{len(names)} features: " + ", ".join(names) + ".") if names else ""
            links = ([f'<a href="{at}/demo.html">The demo</a>'] if c["name"] in made else []) + \
                    ([f'<a href="{at}/retro.html">The retro</a>'] if (folder(c) / "retro.html").exists() else [])
            body.append(f'<div class="cycle"><b>{x(c["long"])}</b> <small>{x(tk.frm_dates(c))}</small><p>{x(line)}</p><p>{" &middot; ".join(links)}</p></div>')
        body.append("</section>")
    return page("The FRM", "\n".join(body))


def bundle(name, out):
    cy = next((c for c in cycles() if c["name"] == name), None)
    fs = features(cy) if cy else []
    if not fs:
        raise SystemExit(f"no checked presentations for {name}")
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    names = {}

    def link(path, here=False):
        src = folder(cy) / path if here else ROOT / path
        if src not in names:
            names[src] = f"{len(names) + 1:02d}{src.suffix}"
            shutil.copyfile(src, out / names[src])
        return names[src]
    (out / "index.html").write_text(demo(cy, fs, link, home=False), encoding="utf-8")
    print(f"{out}: {len(names) + 1} files")


def main():
    args = sys.argv[1:]
    if args[:1] == ["--bundle"] and len(args) == 3:
        return bundle(args[1], args[2])
    if args not in ([], ["--write"]):
        raise SystemExit(__doc__)
    want = {}
    for cy in cycles():
        fs = features(cy)
        if fs:
            want[folder(cy) / "demo.html"] = demo(cy, fs, from_folder)
    made = {p.parent.name.split()[0] for p in want}
    want[FRM / "index.html"] = index(made)
    for f, text in want.items():
        if f.exists() and f.read_text(encoding="utf-8") == text:
            print(f"{f.relative_to(ROOT)}: current")
        elif args:
            f.write_text(text, encoding="utf-8")
            print(f"{f.relative_to(ROOT)}: written")
        else:
            print(f"{f.relative_to(ROOT)}: would change (--write)")


if __name__ == "__main__":
    main()
