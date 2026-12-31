"""Render a DAEMONS book (companion server/data/<book>.json) to an MP3 audiobook with chapter markers, in its own voice.

Usage: python3 tools/bookaudio.py <book> <out_dir> [--voice NAME]   # any book of BOOK_VOICE: guide, textbook, quick...
       python3 tools/bookaudio.py --check <out_dir>        # which recordings are current, and which books have no voice
Needs kokoro-onnx, soundfile and ffmpeg (with rubberband), plus kokoro-v1.0.onnx and voices-v1.0.bin in KOKORO_DIR
(default ~/.cache/daemons/kokoro, from github.com/thewh1teagle/kokoro-onnx's releases).
Writes <out_dir>/<file>.mp3 and <file>.chapters.json. A SEALED book goes into a zip the way tools/bookpdf.py seals the
vault, and nothing of it is left open. Each paragraph is cached under BOOKAUDIO_CACHE (default ~/.cache/daemons/bookaudio)
by its words and its voice, so a changed word or voice is rendered again and nothing else is. A line of kind "song"
(T-614: the full book's recording "is not just the reading, but also the songs are played") is a daemon's whole song in
its own voice over its music, made by tools/singsong.py at roverbyteseer's singing door and kept by what it is sung from.

Each book has its own voice (T-518, the user 2026-11-01: "each voice for eachbook should be different -- reflecting the
books essence"), picked by multiple choice from samples: a Kokoro voice or a blend of their style vectors, and a speed.
The third book is one voice in two halves, each leaned toward what it says by blend, pitch, tone and pause.
Every book tools/manual.py prints and every book file the companion holds is found by --check, which fails on one
with no voice (T-543, the user 2026-11-10: "if we have new books we should follow suit so they also have a voice").
"""
import ast, glob, hashlib, json, os, re, subprocess, sys, tempfile, zipfile
try:
    import numpy as np, soundfile as sf
except ModuleNotFoundError:          # a machine that does not record: --check needs neither, nor does reading its words
    if __name__ == "__main__" and sys.argv[1:2] != ["--check"]:
        raise

DATA = os.environ.get("BOOK_DATA", "../daemons-companion/server/data")
KOKORO = os.environ.get("KOKORO_DIR", os.path.expanduser("~/.cache/daemons/kokoro"))
CACHE = os.environ.get("BOOKAUDIO_CACHE", os.path.expanduser("~/.cache/daemons/bookaudio"))
SR = 24000
GAP = {"para": 0.45, "entry": 1.2, "section": 2.2}
VOICES = {  # picked with the user from samples, 2026-11-01
    "reason": {"blend": {"am_michael": 0.6, "bm_george": 0.4}, "speed": 0.97},   # the GUIDE: even, unhurried
    "instinct": {"blend": {"af_bella": 1.0}, "speed": 0.96},                      # THE SUBTLE LAYER: warm and full
    # the third book's two halves: one voice (bf_isabella), each half leaned toward what it says
    "night": {"blend": {"bf_isabella": 0.7, "af_nicole": 0.3}, "speed": 0.9, "pitch": -1.5,
              "tone": "bass=g=3:f=140,lowpass=f=6500"},                            # low, close, drawn down
    "dawn": {"blend": {"bf_isabella": 0.75, "bf_alice": 0.25}, "speed": 0.86, "pitch": 0.8, "sentence": 0.9,
             "clause": 0.3, "pause": 1.5, "tone": "highpass=f=110,treble=g=2:f=5000"},  # lighter, slower, leaves room
    #  THE UNITY BOOK (C-299): the same voice leaned neither way, no pitch and no tone -- picked by ear by the user,
    #  2026-11-05 21:20, from three samples ("A: one voice"), these values exactly
    "whole": {"blend": {"bf_isabella": 0.72, "af_nicole": 0.14, "bf_alice": 0.14}, "speed": 0.88, "sentence": 0.6,
              "clause": 0.2, "pause": 1.25},
    "professor": {"blend": {"bm_fable": 0.5, "bm_lewis": 0.5}, "speed": 0.94,     # the TEXTBOOK (2026-11-03): grave, warm
                  "tone": "alimiter=limit=0.89:level=disabled"},             # its loudest syllables touched 0 dB
    #  the shelf's other books (T-543), each picked by the user from three samples, 2026-11-10 ("A" every time)
    "patient": {"blend": {"af_heart": 0.7, "af_sarah": 0.3}, "speed": 0.88, "sentence": 0.4},   # QUICK START: unhurried
    "adventure": {"blend": {"am_fenrir": 0.6, "am_puck": 0.4}, "speed": 1.0,    # THE PLAYER'S MANUAL: the box's narrator
                  "tone": "alimiter=limit=0.89:level=disabled"},             # it too touched 0 dB
    "friend": {"blend": {"af_kore": 0.6, "af_aoede": 0.4}, "speed": 0.96},      # THE COMPANION: warm, encouraging
    "together": {"blend": {"af_jessica": 0.5, "am_liam": 0.5}, "speed": 1.0},   # PLAYING TOGETHER: two as one voice
    "mind": {"blend": {"af_nova": 0.6, "af_alloy": 0.4}, "speed": 0.95,         # A BIGGER MIND: calm, precise, a machine
             "tone": "highpass=f=120,treble=g=2:f=6000"},
    "elder": {"blend": {"bm_daniel": 0.6, "am_santa": 0.4}, "speed": 0.9, "sentence": 0.4},    # THE OLD WORD: a storyteller
    #  THE ORIGIN OF A DAEMON (T-533): MUSAI's own voice, the whole before it branched -- half a woman's voice and half a
    #  man's, even and unhurried; picked by the user from three samples, 2026-11-11 ("A: the whole")
    "musai": {"blend": {"af_river": 0.5, "am_echo": 0.5}, "speed": 0.92, "sentence": 0.4},
    #  THE WATCH (C-326): bright and close, a little brisk, like something you carry -- picked by the user from three
    #  samples, 2026-11-11 ("A: pocket")
    "pocket": {"blend": {"af_sky": 0.6, "bf_emma": 0.4}, "speed": 1.02, "sentence": 0.3},
    #  THE GLASSES (C-262): soft and close, a voice in your ear -- picked by the user from three samples, 2026-11-12
    #  ("A: near")
    "near": {"blend": {"af_nicole": 0.6, "bf_lily": 0.4}, "speed": 0.97},
    #  THE CARDPUTERS (C-393): bright and quick, curious, someone showing you a gadget they love -- picked by the user from
    #  three samples, 2026-11-16 ("A: tinkerer")
    "tinkerer": {"blend": {"am_eric": 0.6, "am_puck": 0.4}, "speed": 1.03, "sentence": 0.3},
    #  THE KODE DOT (C-442): low and steady, with a pull to it, like the magnet LODESTONE is named for -- picked by the
    #  user from three samples, 2026-11-21 ("A: lodestone")
    "lodestone": {"blend": {"am_onyx": 0.65, "af_nova": 0.35}, "speed": 0.97, "sentence": 0.35},
    #  THE SPELL LEFT RUNNING (T-606): the Sorcerer writing to his apprentice -- low and slow, an old tortoise in the habit
    #  of being right; picked by the user from three samples, 2026-11-22 ("A for the voice")
    "sorcerer": {"blend": {"bm_lewis": 0.6, "am_onyx": 0.4}, "speed": 0.88, "sentence": 0.45, "pitch": -1.0,
                 "tone": "bass=g=2:f=150"},
    #  EMBODIED, the design (T-617, T-634): a man at a bench, plain, warm and practical -- someone who builds the thing he
    #  is describing; picked by the user from three samples, 2026-11-24 ("A: workshop"); recorded on this Mac, the user's
    #  choice of 2026-11-30 (T-634)
    "workshop": {"blend": {"am_adam": 0.6, "am_michael": 0.4}, "speed": 0.97, "sentence": 0.35},
    #  THE SITE (EUDAIMONIA's manual): bright and brisk, a clerk who knows where every ticket is -- picked by the user
    #  from three samples, 2026-11-29 ("C: clerk"); none of the dawn half's voices in it
    "clerk": {"blend": {"af_alloy": 0.6, "af_kore": 0.4}, "speed": 1.02, "sentence": 0.3},
    #  the DAEMICOM's four (T-622 to T-625), each picked by the user from three samples, 2026-12-07 ("A" for the first two, then "C lamplight" and "B quill")
    "hearth": {"blend": {"bf_emma": 0.6, "bf_lily": 0.4}, "speed": 0.9, "sentence": 0.45,      # THE LORE: by the fire
               "tone": "alimiter=limit=0.89:level=disabled"},
    "badger": {"blend": {"bf_emma": 0.5, "af_sarah": 0.5}, "speed": 0.96, "sentence": 0.35,    # USER MANUAL: dry, sensible
               "tone": "alimiter=limit=0.89:level=disabled"},
    "lamplight": {"blend": {"af_bella": 0.6, "af_nicole": 0.4}, "speed": 0.92, "sentence": 0.4,   # FAMILIARS: close, low, slow
                  "tone": "alimiter=limit=0.89:level=disabled"},
    "quill": {"blend": {"bf_alice": 0.6, "af_kore": 0.4}, "speed": 0.93, "sentence": 0.4,       # TALISMANS: every word placed
              "tone": "alimiter=limit=0.89:level=disabled"},
    #  THE COLOURS WITHIN THE WORDS (T-614): the man who keeps the book, turning pages between the daemons' songs -- picked
    #  by the user from three samples, 2026-12-07 ("B, the book's keeper"); SUNG INTO BEING's voice since T-898
    "keeper": {"blend": {"bm_fable": 0.6, "am_michael": 0.4}, "speed": 0.92, "sentence": 0.4},
    # THE STREAM, the lectures of the MARKS and the ROOTS (the user's pick from three, 2026-12-20: "A: tutor"): a steady
    # teacher at the front of the room. SUNG INTO BEING is read by the keeper, picked again from three the same day
    "tutor": {"blend": {"bm_george": 0.55, "am_michael": 0.45}, "speed": 0.95, "sentence": 0.35},
    # DAEMONS FOR RETROID POCKET 5+ (C-834): Father Christmas, deep and warm (the user's pick from three, 2026-12-24:
    # "Sleigh Santa")
    "sleigh": {"blend": {"am_santa": 0.8, "bm_george": 0.2}, "speed": 0.9, "sentence": 0.45, "pitch": -1.5,
               "tone": "bass=g=4:f=140,alimiter=limit=0.89:level=disabled"},
}
#  a daemon's own voice for the posts it writes (THE EDITORIAL BAND; tools/readpost.py), by its INDEX number. LANGMUSAI's is
#  the user's pick from three, 2026-12-31 ("the sibling voice"): MUSAI's own two halves, younger. It says a sentence at a time
DAEMON_VOICE = {399: {"blend": {"af_river": 0.40, "am_echo": 0.35, "am_puck": 0.25}, "speed": 0.95, "pitch": 0.6,
                      "sentence": 0.22, "para": 0.5, "title": 0.9}}
BOOK_VOICE = {"guide": "reason", "subtle": "instinct", "hermetic": "night", "eudaimon": "dawn", "unity": "whole",
              "textbook": "professor", "quick": "patient", "manual": "adventure", "companion": "friend",
              "social": "together", "tiiny": "mind", "etymology": "elder", "origin": "musai", "watch": "pocket",
              "glass": "near", "cardputer": "tinkerer", "kodedot": "lodestone", "retroid": "sleigh",
              "shadow": "sorcerer", "site": "clerk", "embodied": "workshop",
              "stream": "tutor", "sung": "keeper",
              "lore": "hearth", "daemicom": "badger", "familiars": "lamplight", "talismans": "quill"}
FILE = {"guide": "guide", "subtle": "the-subtle-layer", "hermetic": "the-vault-audio", "eudaimon": "the-vault-audio-2",
        "unity": "the-vault-audio-3", "textbook": "principles-of-mind",   # -2, -3: the names the companion fetches (C-299)
        "quick": "quick-start", "manual": "the-players-manual", "companion": "the-companion",
        "social": "playing-together", "tiiny": "a-bigger-mind", "etymology": "the-old-word",
        "origin": "the-origin-audio", "watch": "the-watch",
        "glass": "the-glasses", "cardputer": "the-cardputers", "kodedot": "the-kode-dot", "retroid": "the-retroid",
        "shadow": "the-spell-left-running", "site": "the-site", "embodied": "embodied",
        "stream": "the-stream", "sung": "sung-into-being",
        "lore": "the-lore-of-the-daemicom", "daemicom": "the-daemicom-user-manual",
        "familiars": "the-book-of-familiars", "talismans": "the-book-of-talismans"}
KIT = ("lore", "daemicom", "familiars", "talismans")   # T-622: the DAEMICOM's four, all in the companion's daemicom.json
#  a book with no voice on purpose; --check names any other book that has none (T-543: a new book is never left silent)
UNVOICED = {"micro": "MICRO-START, the quick start in five pages, is not on the LIBRARY's shelf"}
RATE = {"textbook": "48k", "companion": "48k",   # long books a little lighter, under GitHub's 50 MB; the rest 64k
        "sung": "32k"}                            # four hundred songs, hours long: under GitHub's 100 MB
#  the same words recorded again (a verse sung again keeps its id): a new take, so a phone that kept the old one fetches it
TAKE = {"sung": 4}
SEALED = {"hermetic", "eudaimon", "unity",   # the torn book's three readings (the user, 2026-11-05: "Sealed, like the night")
          "origin"}                          # T-533 (the user, 2026-11-11): played whole only once every chapter is back
SEAL_INSIDE = "sealed"            # the names a closed zip shows (sealed.mp3, sealed.chapters.json): they say nothing
DRAFT = "DRAFT · every word, until it is approved"                              # as the PDFs' covers say it
ROMAN = {"I": "one", "II": "two", "III": "three", "IV": "four", "V": "five", "VI": "six", "VII": "seven",
         "VIII": "eight", "IX": "nine", "X": "ten", "XI": "eleven", "XII": "twelve", "XIII": "thirteen"}
KEEP_CAPS = {"AI", "OK", "TV", "DNA", "NPC", "HP"}


def speakable(t: str) -> str:
    def fix(m):
        w = m.group(0)
        if w in ROMAN: return ROMAN[w]
        if w in KEEP_CAPS: return w
        return w.capitalize() if w.isupper() and len(w) > 1 else w
    t = re.sub(r"\b[A-Z][A-Z']+\b", fix, t)
    t = re.sub(r"([Dd])aemon", r"\1aymon", t)  # said DAY-mons, as the hub's voices say it (companion C-270); eudaemon too
    t = re.sub(r"([Dd])aemicom", r"\1aymicom", t)  # said DAY-mi-com (T-622; the user, 2026-12-07)
    t = re.sub(r"([Ss])hew-?stone", r"\1howstone", t)  # an old spelling of show, and said so; a voice says shoe-stone
    return re.sub(r"\s+", " ", t.replace("—", ", ").replace("–", ", ")).strip()


def titled(t):
    return " ".join(w.capitalize() for w in t.split())


def chunks(t: str, limit=380):
    out, cur = [], ""
    for s in re.findall(r"[^.!?]+[.!?\"”']*\s*", t) or [t]:
        if len(cur) + len(s) > limit and cur:
            out.append(cur.strip()); cur = ""
        cur += s
    if cur.strip(): out.append(cur.strip())
    return out


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FLOOR = {f"{n}F": f"the {w} floor" for n, w in enumerate(
    ("first", "second", "third", "fourth", "fifth", "sixth", "seventh"), 1)}
#  what a reader skips aloud: the References, each chapter's Further Reading, where THE OLD WORD's sources are, and
#  the page about the printing (its release and date, which a recording does not keep)
SKIP = {"references", "reading", "sources", "colophon"}
#  the same, where it is a section of a part rather than a part (EMBODIED's Sources ends its last part); never "reading",
#  which is QUICK START's step 2
SKIP_SUB = {"references", "sources", "colophon"}
DRAFTED = "Every word quoted from the game is a draft, until it is approved."
#  the books tools/manual.py prints, read from the same markdown: the TEXTBOOK (T-520), and the companion's MANUALS
#  and HISTORY AND STUDY shelves (C-320; the user, 2026-11-10: "if we have new books we should follow suit so they
#  also have a voice"). The title is the chapter mark; the opening is what is said first.
MANUALS = {
    "textbook": ("docs/manual-textbook", "Principles of Mind", "Principles of Mind. An Introduction in Seven Floors. By "
                 "the Faculty of Callow School. Every passage quoted from the game is a draft, every word, until it is approved."),
    "quick": ("docs/manual-quick", "Quick Start", f"Quick Start. What DAEMONS is, and how to play. {DRAFTED}"),
    "manual": ("docs/manual", "The Player's Manual",
               f"The Player's Manual. Every way to play DAEMONS, and how it all works. {DRAFTED}"),
    "companion": ("docs/manual-companion", "The Companion",
                  f"The Companion. Your daemons away: the app, the hub and the devices. {DRAFTED}"),
    "social": ("docs/manual-social", "Playing Together",
               f"Playing Together. Trading, lending, gifts, meetings and friends' homes. {DRAFTED}"),
    "tiiny": ("docs/manual-tiiny", "A Bigger Mind", f"A Bigger Mind. The Tiiny, set up for the companion. {DRAFTED}"),
    "etymology": ("docs/manual-etymology", "The Old Word",
                  f"The Old Word. How daimon branched, and why it is said DAY-mons. {DRAFTED}"),
    "watch": ("docs/manual-watch", "The Watch",
              f"The Watch. Your daemon on your wrist: the T-Watch Ultra and the T-Watch S3. {DRAFTED}"),
    "glass": ("docs/manual-glass", "The Glasses", f"The Glasses. Your daemon before your eye: the T-Glass. {DRAFTED}"),
    "cardputer": ("docs/manual-cardputer", "The Cardputers",   # C-393
                  f"The Cardputers. Your daemon under your fingers: the Cardputer, the A D V and the Zero. {DRAFTED}"),
    "kodedot": ("docs/manual-kodedot", "The Kode Dot",   # C-442: said as written, Code Dot
                f"The Code Dot. Every routine in your pocket. {DRAFTED}"),
    "retroid": ("docs/manual-retroid", "DAEMONS for Retroid Pocket 5+",   # C-834
                f"Daemons for Rettroid Pocket Five Plus. A Christmas manual, read by Father Christmas. {DRAFTED}"),
    "shadow": ("docs/manual-shadow", "The Spell Left Running",   # T-606
               "The Spell Left Running. A Book of Shadows, in Seven Brooms. A draft, every word, until it is approved."),
    "site": ("docs/manual-eudaimonia", "The Site",   # EUDAIMONIA, the web site's manual
             f"The Site. you-dye-mo-NEE-ah, the web site: Praxis and ah-reh-TAY, its tickets, its spaces and its points. {DRAFTED}"),
    "embodied": ("docs/manual-embodied", "Embodied",   # T-634: the DESIGNS shelf's book, read aloud
                 "Embodied. A daemon in a body: the design. A draft, every word, and nothing in it built yet."),
    #  THE STREAM as a textbook: each lecture ({{lecture mark 3}}) read from the companion's marks.json, as it is printed
    "stream": ("docs/manual-stream", "The Stream",
               "The Stream. Lectures of the MARKS and the ROOTS. Every passage quoted from the game is a draft, every "
               "word, until it is approved."),
    #  SUNG INTO BEING: read by its keeper, and at each daemon's page the daemon sings its own verse ({{songs TYPE}})
    "sung": ("docs/manual-sung", "Sung into Being",
             "Sung into Being. A Book of Enchantments. Every daemon's song: its words, its notes, and what it does. In "
             "this recording the pages are read aloud, and each daemon sings its own verse in its own voice. A draft, "
             "every word, until it is approved."),
}
SAY = {"←": " left ", "→": " right ", "↑": " up ", "↓": " down ", "⟷": " to ", "½": " half", "°": " degrees",
       "−": "minus ", "⚙": "the gear", "…": "...", "✚": "", "✦": "", "•": "", "▼": "", "▶": "", "○": "", "✕": "",
       "‹": "", "›": ""}   # what the manuals draw rather than say
#  a book's own words respelled before they are said, where Kokoro would misread them; a book's own, so no other
#  book's recording moves. THE CARDPUTERS (C-393): its keys by name (a bare ; or . is only a pause), its model names
#  and numbers as they are spoken
KEY_NAMES = {";": "semicolon", ",": "comma", ".": "period", "/": "slash", ":": "colon", "`": "backtick", "-": "dash"}
SPOKEN = {"cardputer": [
    (r"^\s*--\s*$", "none"), (r"\*; \.\*", "semicolon and period"),
    (r"\*\*([;,./:`-])\*\*", lambda m: KEY_NAMES[m.group(1)]),
    (r"\bADV\b", "A D V"), (r"CC1101", "C C eleven oh one"), (r"LoRa-1262", "LoRa twelve sixty-two"),
    (r"ESP32-S3", "E S P 32 S 3"), (r"1750 mAh", "seventeen fifty milliamp hour"), (r"868/915", "868 or 915"),
    (r"240 x 135", "two forty by one thirty-five"), (r"320 x 170", "three twenty by one seventy")],
    #  DAEMONS FOR RETROID POCKET 5+ (C-834): its buttons and its plus as they are spoken
    "retroid": [
    (r"Pocket 5\+", "Pocket Five Plus"), (r"Pocket 5\b", "Pocket Five"), (r"\bR2\b", "R two"), (r"\bL2\b", "L two"),
    (r"`?\.gba`?", "dot G B Eigh"), (r"\bUSB\b", "U S B"), (r"\b24th\b", "twenty-fourth"), (r"\b25th\b", "twenty-fifth"),
    (r"\bRetroid", "Rettroid"), (r"\b2026\b", "twenty twenty-six"),   # else "retro-ide"
    (r"\bA(?=(?:\*\*)? (?:brings|means|play|on|while|and B)\b)", "Eigh")],         # the button, not the word: else "uh means yes"
    #  THE KODE DOT (C-442): Kode is said as code; its launcher, its tool and its chips as they are spoken
    "kodedot": [
    (r"`?firmware/kodedot/README\.md`?", "the README in that folder"), (r"`?firmware/kodedot/`?", "firmware, code dot"),
    (r"\bkode-dot-", "code dot dash"), (r"\b[Kk]odeOS\b", "code O S"), (r"\bKode\b", "Code"), (r"\bkcli\b", "K C L I"),
    (r"\bdaemons\.bin\b", "daemons dot bin"), (r"125 kHz", "one twenty-five kilohertz"), (r"\bkHz\b", "kilohertz"),
    (r"2\.4 and 5 GHz", "two point four and five gigahertz"), (r"EM4100", "E M forty-one hundred"),
    (r"1000 mAh", "one thousand milliamp hour"), (r"\b4730\b", "forty-seven thirty"),
    (r"\bNFC\b", "N F C"), (r"\bLE\b", "L E"), (r"\bUSB\b", "U S B")],
    #  THE SITE: the site's Greek said plainly (EUDAIMONIA as you-dye-mo-NEE-ah, ARETE as ah-reh-TAY,
    #  daimon as DYE-mon), a ticket's id as its letter and number, and what only the page can show left to the page
    "site": [
    (r"\bEUDAIMON LAYER\b", "you-DYE-mon layer"), (r"\b[Ee][Uu][Dd][Aa][Ii][Mm][Oo][Nn][Ii][Aa]\b", "you-dye-mo-NEE-ah"),
    (r"\bdaemons-eudaimonia\b", "daymons, you-dye-mo-NEE-ah"), (r"\b[Aa][Rr][Ee][Tt][Ee]\b", "ah-reh-TAY"),
    (r"\*eu\*", "you"), (r"\*daimon\*", "DYE-mon"), (r"\bdashboard\.daemons\.codemusic\.ca\b", "dashboard dot daymons dot code music dot C A"),
    (r"`?Authorization: Bearer <key>`?", "an authorization header, the key in it"), (r"`?/#[a-z]+=[^`\s,]+`?", ""),
    (r"\b([TCEB])-(\d+)([a-z]?)\b", r"\1 \2 \3"), (r"\b([A-Z]{2,6})-(\d+)\b", r"\1 \2"), (r"\bTRY\b", "try"),
    (r"\bnpm\b", "N P M"), (r"\bTODO\b", "to-do"), (r"\badmin\b(?! /)", "admin"), (r"`admin` / `admin`", "admin, and admin")],
    #  EMBODIED (T-634): its chips and parts as they are said, an action in braces said as the word and "in braces", a
    #  file by its name, a route by its words, a date as a day, and the acronyms the title-casing would make words of
    #  (Api, Json, Mit, Mb)
    "embodied": [
    (r"\bAX630\b", "A X six thirty"), (r"\bLLM630\b", "L L M six thirty"), (r"\bSH3001\b", "S H three thousand and one"),
    (r"\bESP32\b", "E S P 32"), (r"\b18650s\b", "eighteen six fifties"), (r"\bZero 2 W\b", "Zero two W"),
    (r"\b4B\b", "four B"), (r"\bpidog-a1b2c3\b", "pidog dash A one B two C three"), (r"\bGo2\b", "Go two"),
    (r"\bros2_control\b", "ross two control"), (r"`?wrappers/_template`?", "the template wrapper"),
    (r"`?wrappers/<?your-body>?`?", "a wrapper of its own"), (r"\b([TCEB])-(\d+)\b", r"\1 \2"),
    (r"\{([^{}]+)\} in braces", r"\1 in braces"), (r"\{([^{}]+)\}", r"\1 in braces"),
    (r"\bis `?SHAKE_PAW`?", "is SHAKE underscore PAW"),         # where the underscore is the point; elsewhere, words
    (r"\b[A-Za-z]+(?:_[A-Za-z]+)+\b", lambda m: m.group(0).replace("_", " ")),
    (r"`?(GET|POST) /api/([\w/-]+)`?", lambda m: f"{m.group(1).lower()} A P I " +
     " ".join("A I" if w == "ai" else w for w in m.group(2).split("/"))),
    (r"`?(GET|POST) /([\w/-]+)`?", lambda m: f"{m.group(1).lower()} {m.group(2).replace('/', ' ')}"),
    (r"`?(?:[\w-]+/)*([\w-]+)\.(ts|tsx|py|cpp|md)\b`?",
     lambda m: {"deviceid": "device I D", "voiceof": "voice of", "ZEROKIT": "Zero kit"}.get(m.group(1), m.group(1)) +
     " dot " + {"ts": "T S", "tsx": "T S X", "py": "pie", "cpp": "C P P", "md": "M D"}[m.group(2)]),
    (r"\b2026-11-(\d\d)\b", lambda m: f"November {int(m.group(1))}"),
    (r"\bAPIs\b", "A P I's"), (r"\bAPI\b", "A P I"), (r"\bJSON\b", "Jason"), (r"\bUSB\b", "U S B"), (r"\bGPU\b", "G P U"),
    (r"\bMIT\b", "M I T"), (r"\bSSH\b", "S S H"), (r"\bROS\b", "Ross"), (r"\bOS\b", "O S"), (r"\bGPL\b", "G P L"),
    (r"\bTODO\b", "to-do"), (r"\bVLAs\b", "V L A's"), (r"(\d) MB\b", r"\1 megabytes"), (r"(\d) ms\b", r"\1 milliseconds"),
    (r"(\d) mm\b", r"\1 millimetres"), (r"(\d) V\b", r"\1 volts"), (r"\b([RDV])(\d+)\b", r"\1 \2")]}


#  the books whose chapter marks keep the page's own words while the voice says the respelled ones (C-442: THE KODE DOT's
#  first chapter is "The Kode Dot", said "The Code Dot"). THE CARDPUTERS was recorded with its spoken words as its marks,
#  and keeps them until it is next recorded, so no recording goes out of date for this. THE SITE keeps "ARETE: what
#  finishing earns" and "THE SITE" in its marks while the voice says ah-reh-TAY and you-dye-mo-NEE-ah
WRITTEN_MARKS = {"kodedot", "site", "retroid"}


def spoken(book, t):
    for pat, to in SPOKEN.get(book, ()):
        t = re.sub(pat, to, t)
    return t


def plain(t: str, letters=False) -> str:
    """A line of a manual's markdown as it is said: no marks, no links, no (1.3) pointing at a section. With letters
    (THE OLD WORD, which is about letters), *ae* and **d** are said letter by letter."""
    t = re.sub(r"\[[^\]]*\]\{\.greek\}", "", t)                       # the Greek letters; the next words spell them
    t = re.sub(r"\s*\(`[^`]*\s[^`]*`\)", "", t)                        # (`head -c ...`): a command, left to the page
    t = re.sub(r"\[([^\]]*)\]\{[^}]*\}", r"\1", t)                    # [Research Spotlight · ...]{.bh}, [A]{.btn}
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)                    # a link says its words
    t = re.sub(r"\s*\((?:intro|Ch\. \d+|\d+\.\d+)(?:, (?:intro|Ch\. \d+|\d+\.\d+))*\)", "", t)
    t = re.sub(r"(?<!\w)-(\w)", r"\1", t)                             # the -s of daemons: the s
    t = re.sub(r"(\w)-(?=[*\s,.)]|$)", r"\1", t)                      # un- and -able: un, able
    if letters:                                                       # *ae*, **d**: the letters, one by one
        t = re.sub(r"(?<![\w*])\*{1,2}([a-z]{1,2})\*{1,2}(?![\w*])", lambda m: ", ".join(m.group(1).upper()), t)
    t = t.replace("**", "").replace("*", "").replace(" · ", ". ").replace("&middot;", ". ")
    t = re.sub(r"\s+--\s+", ", ", t).replace("`", "")
    t = "".join(SAY.get(c, c) for c in t)
    t = re.sub(r"</?(?:br|span|div|b|i|em|strong|sup|sub|small|a|p|img|kbd|u|s|code)\b[^>]*>", "", t)
    t = re.sub(r"<([^<>]+)>", r"\1", t)                                # <its address>: the words it stands for
    return re.sub(r" {2,}", " ", t).strip()


def chalk(text):
    """The game's lines as the TEXTBOOK quotes them: a blank line parts them, a newline is a space."""
    return [" ".join(p.split("\n")) for p in text.split("\n\n") if p.strip()]


def table(rows, say=plain):
    """A table, row by row: two columns as "this: that"; more, each cell after its column's heading."""
    #  only a line of dashes is the separator: a header left empty (| | |) is a header, or its first row went unsaid
    cells = [[say(c) for c in r.strip().strip("|").split("|")]
             for r in rows if not re.match(r"^\|[\s|:]*-[\s|:-]*\|$", r.strip())]
    head, body = cells[0], cells[1:]
    if len(head) == 2:
        return [f"{r[0]}: {r[1]}." for r in body]
    said = lambda h, c: c if not h or c.lower().startswith(h.lower()) else f"{h}, {c}"   # no "CONTENT, CONTENT, ..."
    return [f"{r[0]}: " + "; ".join(said(h, c) for h, c in zip(head[1:], r[1:])) + "." for r in body]


def manual_script(book):
    """One of tools/manual.py's books, read from its markdown: every heading a chapter mark, every figure and screen by
    its caption, a table row by row, a block of commands left to the page; the TEXTBOOK's placards and boards from the
    build's export, as manual.py quotes them; no References, no Further Reading, nothing about the printing."""
    src, name, opening = MANUALS[book]
    school = {f["floor"]: f for f in json.load(open(f"{DATA}/school.json"))["floors"]} if book == "textbook" else {}
    lines = [("section", name, opening)]
    divs, chapter, skip_h1, para, rows, fence = [], 0, False, [], [], False
    skip_sub = 0                                                       # the level of a skipped section of a part
    def say(t): return plain(spoken(book, t), letters=book == "etymology")

    def flush():
        if rows:
            lines.extend(("para", None, r) for r in table(rows, say)); rows.clear()
        if para and not skip_h1 and not SKIP & set(divs):
            text = " ".join(para)
            text = say(text.replace(" · ", ", ") if "terms" in divs else text)   # Key Terms, as a list
            if text: lines.append(("para", None, text))
        para.clear()
    for raw in open(os.path.join(ROOT, src, "manual.md"), encoding="utf-8"):
        line = raw.rstrip("\n")
        if line.startswith("```"):                                     # commands and settings: the page shows them
            flush()
            if not fence and not skip_h1 and not skip_sub and not SKIP & set(divs):
                lines.append(("para", None, "That is printed on the page, to copy."))
            fence = not fence
            continue
        if fence: continue
        if not skip_sub and re.match(r"^`[^`]*\s[^`]*`\s*$", line):                    # a command on a line of its own
            flush(); lines.append(("para", None, "That is printed on the page, to copy.")); continue
        h = re.match(r"^(#{1,3}) (.+?)\s*(\{[^}]*\})?\s*$", line)
        if h:
            flush()
            title, attrs = say(h.group(2)), h.group(3) or ""
            mark = plain(h.group(2)) if book in WRITTEN_MARKS else None   # the page's words, where they are respelled
            level, ids = len(h.group(1)), set(re.findall(r"#([\w-]+)", attrs))
            if level == 1:
                skip_h1, skip_sub = bool(SKIP & ids), 0
                if skip_h1: continue
                if book == "textbook" and ".unnumbered" not in attrs:
                    chapter += 1; title = f"Chapter {chapter}: {title}"
                lines.append(("section", mark or title, title.replace(":", ".", 1) + "."))
            elif skip_sub and level > skip_sub:
                continue                                               # a heading inside a skipped section
            else:
                skip_sub = level if SKIP_SUB & ids else 0
                if not skip_sub and not skip_h1 and title != "Further Reading":
                    lines.append(("entry", mark or title, re.sub(r"^(\d+\.\d+) ", r"\1, ", title) + "."))
            continue
        if skip_h1 or skip_sub: continue
        d = re.match(r"^(:{3,})\s*(.*)$", line)
        if d:
            flush()
            if d.group(2): divs.append(" ".join(re.findall(r"[\w-]+", d.group(2))).split()[-1])
            elif divs: divs.pop()
            continue
        if line.startswith("|"):
            if para: flush()
            rows.append(line); continue
        sc = re.match(r"^\{\{(\w+) ?([^|}]*)(?:\|(.*))?\}\}\s*$", line)
        if sc:
            flush()
            kind, args, caption = sc.group(1), sc.group(2).split(), say(sc.group(3) or "")
            if kind == "placard":
                f = school[args[0]]
                text = f["placard"].split("\n\n", 1)[1] if "\n\n" in f["placard"] else f["placard"]
                lines.append(("para", None, f"The placard by the stairs, on {FLOOR[args[0]]}."))
                lines += [("para", None, p) for p in chalk(text)]
            elif kind == "board":
                f = school[args[0]]
                b = next(b for b in f["board"] if b["topic"] == " ".join(args[1:]))
                lines.append(("para", None, f"On the board, {FLOOR[args[0]]}, {titled(f['subject'])}: {titled(b['topic'])}."))
                lines += [("para", None, p) for p in chalk(b["text"])]
            elif kind == "lecture":                                      # THE STREAM: the TUTOR's lecture, as the game has it
                row = json.load(open(f"{DATA}/marks.json"))["marks" if args[0] == "mark" else "understandings"][int(args[1]) - 1]
                lines.append(("para", None, "On the STREAM, the lecture of %s." % titled(
                    row["title"] if args[0] == "mark" else row["name"])))
                lines += [("para", None, p) for screen in row["lesson"] for p in chalk(screen)]
            elif kind == "songlist":                                     # SUNG INTO BEING's contents: each key and its songs
                book_of = sung_book()
                for t in book_of["order"]:
                    ks = book_of["by"][t]
                    if ks:
                        lines.append(("para", None, "%s. %s, which hold %s. %s." % (
                            titled(t), titled(book_of["holds"][t]["songs"]), book_of["holds"][t]["hold"].split(":")[0],
                            "One song" if len(ks) == 1 else "%d songs" % len(ks))))
            elif kind == "songs":                                        # each daemon: said, then sung, then what it does
                book_of = sung_book()
                for k in book_of["by"][args[0]]:
                    d, w = book_of["sp"][k], book_of["words"][k]
                    name = titled(d["name"])
                    lines.append(("entry", "%s: %s" % (d["name"], w["song"]),
                                  "Number %d. %s. Its song is %s." % (int(d["national"]), name, w["song"])))
                    lines.append(("para", None, w["about"]))
                    lines.append(("song", None, "%d:own" % int(k)))
                    lines.append(("para", None, "What it does. " + w["does"]))
                    lines.append(("para", None, w["tale"]))
            elif kind == "sprites" and caption:                          # a row of daemons: who they are
                lines.append(("para", None, caption.rstrip(".") + ": " +
                              ", ".join(titled(a.replace("_", " ")) for a in args) + "."))
            elif kind in ("diagram", "screen", "screens", "pictures") and caption:
                lines.append(("para", None, re.sub(r"^(Figure \d+\.\d+) ", r"\1. ", caption)))
            continue                                                   # the cards, charts and covers: the page's own
        if not line.strip():
            flush(); continue
        if rows: flush()
        bh = re.match(r"^\[(.+)\]\{\.bh\}\s*$", line)
        if bh:                                                         # a box's own heading, said on its own
            flush()
            if not SKIP & set(divs): lines.append(("para", None, say(bh.group(1)) + "."))
            continue
        line = re.sub(r"\s*\(\{\{release\}\}[^)]*\)|,? like `\{\{release\}\}`", "", line)   # the printing's own release
        line = line.replace("{{release}}", "this release").replace(" ({{date}})", "").replace("{{date}}", "")
        glossary = divs and divs[-1] in ("glossary", "gloss", "words")
        if re.match(r"^\s*(?:- |\d+\. )", line) or (glossary and line.startswith("**")):
            flush()
            line = re.sub(r"^\s*- ", "", line)
            if glossary:                                               # **TERM** -- what it is: "Term. What it is."
                line = re.sub(r"^\*\*(.+?)\*\*\s+(?:--\s+)?(\S?)",
                              lambda m: f"{m.group(1)[:1].upper()}{m.group(1)[1:]}. {m.group(2).upper()}", line)
        para.append(line.strip())
    flush()
    return lines


def script(book: str):
    """[(kind, chapter_title_or_None, text)] in reading order. A line of kind "song" is a daemon's whole song, sung
    (T-614): its text is the species' number, ":shiny" after it for a shiny's."""
    if book in MANUALS:
        return manual_script(book)
    if book in KIT:
        d = next(b for b in json.load(open(f"{DATA}/daemicom.json"))["books"] if b["id"] == book)
    else:
        d = json.load(open(f"{DATA}/{book}.json"))
    lines = []
    head = d["title"] + (f". {d['subtitle']}" if d.get("subtitle") else "") + (f". By {d['author']}" if d.get("author") else "") + "."
    if d.get("draft"): head += " A draft, every word, until it is approved."
    lines.append(("section", titled(d["title"]), head))
    for s in d["sections"]:
        label = s.get("heading") or s.get("label")
        names = [x for x in (s.get("label"), s.get("heading")) if x]
        if len(names) == 2 and names[0].lower() == names[1].lower(): names = names[1:]
        lines.append(("section", label, ". ".join(names) + "."))
        for e in s["entries"]:
            lines.append(("entry", e["title"], e["title"] + "."))
            for p in e["paragraphs"]:
                lines.append(("para", None, p["text"] if isinstance(p, dict) else p))
    return lines


def sung(text):
    """A "song" line's text -- a species' number, ":shiny" after it for a shiny's, ":own" for its own verse alone -- as
    (species, shiny, own)."""
    n, *flags = str(text).split(":")
    return int(n), "shiny" in flags, "own" in flags


def sung_book():
    """SUNG INTO BEING's daemons as tools/manual.py prints them: each type's, in the INDEX's order, and their words. Who
    has a song is who the book has words for (manual.py refuses to print with one missing)."""
    src = os.path.join(ROOT, MANUALS["sung"][0])
    sp = json.load(open(f"{DATA}/species.json", encoding="utf-8"))
    words = json.load(open(os.path.join(src, "entries.json"), encoding="utf-8"))
    order = re.findall(r"^\{\{songs (\w+)\}\}", open(os.path.join(src, "manual.md"), encoding="utf-8").read(), re.M)
    by = {t: [] for t in order}                                        # the keys, in the order the book has them
    for k in words:
        by["ORACLE" if sp[k]["name"] == "MISSINGNO" else sp[k]["types"][0]].append(k)
    for t in by:
        by[t].sort(key=lambda k: int(sp[k]["national"]))
    return {"sp": sp, "by": by, "order": order, "words": words,
            "holds": json.load(open(os.path.join(src, "types.json"), encoding="utf-8"))}


def sources(book, voice):
    """What the recording is made of -- every word as spoken, every song as sung (tools/singsong.py) and the whole voice
    -- as a short hash."""
    import singsong
    lines = script(book)
    songs = iter(singsong.ids_many([sung(text) for kind, _, text in lines if kind == "song"]))
    said = [(kind, title, next(songs) if kind == "song" else speakable(text)) for kind, title, text in lines]
    made = [said, VOICES[voice]] + ([TAKE[book]] if book in TAKE else [])
    return hashlib.sha256(json.dumps(made, sort_keys=True).encode()).hexdigest()[:16]


def recorded(book, out_dir):
    """The sources hash a recording on disk was made from: None if there is none, "" if it carries no hash."""
    path = f"{out_dir}/{FILE.get(book, book)}" + (".zip" if book in SEALED else ".chapters.json")
    if not os.path.exists(path):
        return None
    if book in SEALED:
        with zipfile.ZipFile(path) as z:
            m = re.search(r"sources (\w+)", z.comment.decode("utf-8", "replace"))
        return m.group(1) if m else ""
    return json.load(open(path)).get("sources", "")


def silence(s): return np.zeros(int(s * SR), np.float32)


def ffescape(t): return re.sub(r"([=;#\\\n])", r"\\\1", t)


def seal(paths, zip_path, digest, book):
    """As tools/bookpdf.py seals its vaults: the book's key (read from its own first page, bookpdf.vault_key), names
    that say nothing, ZipCrypto, the hash in the comment. The key is never printed."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import bookpdf
    key = bookpdf.vault_key(book, bookpdf.layer_book(book))
    with tempfile.TemporaryDirectory(prefix="daemons-vault-") as work:
        tmp = os.path.join(work, "vault.zip")
        # -0: kept, not deflated (an MP3 does not shrink), so the companion opens it with ZipCrypto alone (C-277)
        r = subprocess.run(["zip", "-q", "-0", "-j", "-X", "-P", key, tmp, *paths], capture_output=True, text=True)
        if r.returncode:
            raise SystemExit("bookaudio: zip failed\n" + r.stderr)
        subprocess.run(["zip", "-q", "-z", tmp], input="sources %s\n" % digest, text=True, check=True)
        with zipfile.ZipFile(tmp) as z:                 # it opens with the key, and with nothing else
            z.setpassword(key.encode())
            if z.read(f"{SEAL_INSIDE}.mp3")[:3] != b"ID3":
                raise SystemExit("bookaudio: the vault does not open with its key")
        os.replace(tmp, zip_path)


def main(book, out_dir, voice):
    from kokoro_onnx import Kokoro
    v = VOICES[voice]
    k = Kokoro(f"{KOKORO}/kokoro-v1.0.onnx", f"{KOKORO}/voices-v1.0.bin")
    tot = sum(v["blend"].values())
    style = sum(k.get_voice_style(n) * (w / tot) for n, w in v["blend"].items()).astype(np.float32)
    clips = f"{CACHE}/{book}"; os.makedirs(clips, exist_ok=True)
    pause = v.get("pause", 1.0)
    parts, chapters, t = [], [], 0.0
    lines = script(book)
    for i, (kind, title, text) in enumerate(lines):
        if kind in ("section", "entry") and title and i:
            parts.append(silence(GAP[kind] * pause)); t += GAP[kind] * pause
        if title:
            chapters.append({"kind": kind, "title": title, "start": round(t, 2)})
        if kind == "song":            # T-614: the daemon's whole song, sung in its own voice over its music (singsong.py)
            import singsong
            species, shiny, own = sung(text)
            a = singsong.whole(species, shiny, sr=SR, own=own) * 0.8
            parts.append(a); t += len(a) / SR
            parts.append(silence(GAP["entry"] * pause)); t += GAP["entry"] * pause
            print(f"{book} {i + 1}/{len(lines)} {t / 60:.1f} min (a song)", flush=True)
            continue
        said = speakable(text)
        made = [said] + [v.get(x) for x in ("blend", "speed", "sentence", "clause")]
        wav = f"{clips}/{hashlib.sha1(json.dumps(made, sort_keys=True).encode()).hexdigest()[:20]}.wav"
        if not os.path.exists(wav):
            got = []
            for c in chunks(said):
                if got: got.append(silence(v.get("sentence", 0.25)))
                got.append(k.create(c, voice=style, speed=v.get("speed", 1.0), lang="en-us",
                                    sentence_pause=v.get("sentence", 0.25), clause_pause=v.get("clause", 0.1))[0])
            sf.write(wav, np.concatenate(got), SR, subtype="FLOAT")   # so a loud syllable reaches the limiter whole
        a, _ = sf.read(wav, dtype="float32")
        parts.append(a); t += len(a) / SR
        parts.append(silence(GAP["para"] * pause)); t += GAP["para"] * pause
        print(f"{book} {i + 1}/{len(lines)} {t / 60:.1f} min", flush=True)
    total = t
    for j, c in enumerate(chapters):
        c["end"] = chapters[j + 1]["start"] if j + 1 < len(chapters) else round(total, 2)
    digest = sources(book, voice)
    name = SEAL_INSIDE if book in SEALED else FILE.get(book, book)
    title = lines[0][1]
    with tempfile.TemporaryDirectory(prefix="daemons-audio-") as work:
        full = f"{work}/{book}.wav"; sf.write(full, np.concatenate(parts), SR, subtype="FLOAT")
        files = [f"{work}/{name}.chapters.json", f"{work}/{name}.mp3"]
        draft = is_draft(book)
        json.dump({"book": book, "voice": voice, **v, **({"draft": DRAFT} if draft else {}), "sources": digest,
                   "duration": round(total, 2), "chapters": chapters}, open(f"{work}/{name}.chapters.json", "w"), indent=1)
        meta = f"{work}/{book}.ffmeta"
        with open(meta, "w") as m:
            m.write(";FFMETADATA1\n")
            for c in chapters:
                if c["kind"] == "entry":
                    m.write(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(c['start'] * 1000)}\nEND={int(c['end'] * 1000)}\ntitle={ffescape(c['title'])}\n")
        shape = ([f"rubberband=pitch={2 ** (v['pitch'] / 12):.4f}:formant=preserved"] if v.get("pitch") else []) + \
                ([v["tone"]] if v.get("tone") else [])
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", full, "-i", meta, "-map_metadata", "1", "-map_chapters", "1",
                        *(["-af", ",".join(shape)] if shape else []),
                        "-metadata", f"title={title} (DRAFT)" if draft else f"title={title}",
                        "-metadata", "artist=Christopher Art Hicks", "-metadata", "album=DAEMONS books",
                        *(["-metadata", f"comment={DRAFT}"] if draft else []),
                        "-ac", "1", "-c:a", "libmp3lame", "-b:a", RATE.get(book, "64k"), f"{work}/{name}.mp3"], check=True)
        os.makedirs(out_dir, exist_ok=True)
        if book in SEALED:
            seal(files, f"{out_dir}/{FILE.get(book, book)}.zip", digest, book)
        else:
            for p in files:
                os.replace(p, f"{out_dir}/{os.path.basename(p)}")
    print(f"DONE {book} in {voice}, {total / 60:.1f} min, sources {digest}", flush=True)


def printed():
    """tools/manual.py's BOOKS, by this tool's names (its "main" is THE PLAYER'S MANUAL)."""
    tree = ast.parse(open(os.path.join(ROOT, "tools/manual.py"), encoding="utf-8").read())
    got = next(ast.literal_eval(n.value) for n in tree.body
               if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == "BOOKS")
    return {"manual" if b == "main" else b: v for b, v in got.items()}


def is_draft(book):
    """False only for a book manual.py prints with "draft": False."""
    return printed().get(book, {}).get("draft", True)


def books():
    """Every book there is: each one tools/manual.py prints, and each book file in the companion's data -- a title, and
    sections of entries."""
    found = set(printed())
    for f in glob.glob(f"{DATA}/*.json"):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except ValueError:
            continue
        if isinstance(d, dict) and "title" in d and isinstance(d.get("sections"), list) and d["sections"] \
                and isinstance(d["sections"][0], dict) and "entries" in d["sections"][0]:
            found.add(os.path.basename(f)[:-5])
        elif isinstance(d, dict) and os.path.basename(f) == "daemicom.json":   # T-622: four books in one file
            found |= {b["id"] for b in d["books"]}
    return found


def check(out_dir):
    """Say which recordings are current and which books have no voice; the count of what needs doing."""
    behind = 0
    for book, voice in BOOK_VOICE.items():
        have, want = recorded(book, out_dir), sources(book, voice)
        print(f"  {book}: {voice}, sources {want}; {FILE.get(book, book)} is " +
              ("missing" if have is None else "current" if have == want else "out of date"))
        behind += have != want
    for book in sorted(books() - set(BOOK_VOICE) - set(UNVOICED)):
        print(f"  {book}: NO VOICE -- choose one with the user from samples, then add it to VOICES and BOOK_VOICE")
        behind += 1
    return behind


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--check":
        sys.exit(1 if check(args[1] if len(args) > 1 else "docs/books/audio") else 0)
    else:
        voice = args[args.index("--voice") + 1] if "--voice" in args else BOOK_VOICE.get(args[0])
        if voice not in VOICES:
            raise SystemExit(f"bookaudio: {args[0]} has no voice; name one with --voice ({', '.join(VOICES)})")
        main(args[0], args[1], voice)
