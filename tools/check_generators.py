#!/usr/bin/env python3
"""Every generator must still RUN (T-213).

    python3 tools/check_generators.py            # run all of them in report mode; exit 1 if any fails
    python3 tools/check_generators.py gbasprite  # just the ones whose name contains that
    python3 tools/check_generators.py --times    # also print how long each took
    python3 tools/check_generators.py --writes   # run every tool's --write in a sandbox (T-292, below)

T-212 sat broken for a day because a generated file is correct on disk whether or not the thing that wrote it
still works. check_lexicon reads ARTIFACTS, so it had nothing to say about a tool that raised IndexError the
moment it was called -- and the only reason that one surfaced at all was that somebody needed to extend it.

So this runs every tool in tools/ that has a --write mode, WITHOUT --write, and holds each to three things:

    1. it exits 0                  a report that crashes is a generator that cannot regenerate
    2. it finishes in LIMIT s      a check nobody can afford to run is not a check
    3. it changes nothing          report mode that writes is a trap: the next "dry run" edits the build

Which tools: every one with a --write mode, found by reading them, not a list kept by hand -- a subset chosen by
hand is the same class of thing that broke. A tool excused below says why in one line, and the excuse is itself
checked: an excused tool that starts passing is reported, so nothing stays excused out of habit.
"""
import glob, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")
LIMIT = int(os.environ.get("CHECK_GEN_LIMIT", "180"))   # seconds per tool; raise it when the machine is busy
SELF = os.path.basename(__file__)

#  name -> why it may not pass in report mode. Keep this short; every line is a tool nobody is watching.
EXCUSED = {
    #  ONE-SHOT MIGRATIONS: each asserts the vanilla state it converts, and that state is gone because it ran.
    #  (gbahouses, gbamapedit and gbascholar went to tools/archive/ in T-421, which this does not scan.)
    "gbaground":  "one-shot: re-cut Kanto's ground tiles; asserts the tileset ends at vanilla's 160",
    #  TRANSCRIBERS, not generators: each needs an audio file named on the command line.
    "mp3midi":    "a transcriber: needs an .mp3 to read",
    "stems2midi": "a transcriber: needs a directory of stems",
}

#  Tools that generate one named thing at a time are run once per thing, all of them.
#  gbadocs places only the documents its --text file holds, and that file is private: run without it, its write takes
#  every placed page out of the world -- which is not drift (found 2026-10-15).
_DOCS_TEXT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "private", "notebook_docs.json")
ARGS = {
    "gbadocs":   [["--text", _DOCS_TEXT]] if os.path.exists(_DOCS_TEXT) else [],
    "genanims":  [[f] for f in ("CONTENT LOWER AFFLICT RAISE FIELD LOGIC VECTOR GROWTH FLOW ENTROPY STRATUM SIGNAL "
                                "CORRUPT CONTEXT SWARM FROZEN PROTECT OPAQUE LATENT").split()]
                 + [["--type-sounds"]],                    # T-583: the shared sounds' table, by each routine's type
    "genstates": [["--wave", "1"]],
    #  T-446: gbadoors refuses a plain --write, so --writes saw nothing of it; with --approved its sandboxed write is
    #  real. (Its report needs no flag: it compares the engine with the approved write itself and exits 1 on a difference.)
    "gbadoors":  [["--approved"]],
    #  T-481 A: the same shape -- --write refuses without --approved, and the report exits 1 when the engine's
    #  battle_calendar.h is not what the approved write would make.
    "gbabattlebg": [["--approved"]],
    #  T-481 B and C: the same again -- calendar_panes.h, the panes' table.
    "gbacalendar_ui": [["--approved"]],
    #  T-523: --write refuses without --approved and --main; the user chose A on 2026-11-06, and the write copies
    #  gfx/drafts/t523_frames/A into the engine, so a sandboxed write of it changes nothing when the engine is right.
    "gbaframes": [["--approved", "--main", "A"], ["--approved", "--std", "1"]],   # T-554: the std frame, version 1
    #  T-564: gbatitle's other modes convert one named piece of art and need it on the command line; --t564 is its
    #  drafting mode (the boot's last pret pieces), and its write writes APPROVED_564 -- empty while T-564 is a DRAFT.
    "gbatitle": [["--t564", "--approved"]],
    #  T-566: gbaevolve's --write refuses without --approved; its write writes APPROVED (the evolution, the item scene,
    #  the relearner and the egg) -- empty while T-566 is a DRAFT -- and its report exits 1 when the engine drifts.
    "gbaevolve": [["--approved"]],
    #  T-568: gbanewgame, the same shape -- its write writes APPROVED (the new game's guide, panel, backdrop and
    #  platform, the naming screen's sprites), empty while T-568 is a DRAFT; its report exits 1 when the engine drifts.
    "gbanewgame": [["--approved"]],
    #  T-569: gbaislands, the same shape -- its write writes APPROVED (the islands' and the caves' last pret tiles and
    #  MT. SMOULDER's steam), empty while T-569 is a DRAFT; its report exits 1 when the engine drifts from a pick.
    "gbaislands": [["--approved"]],
    "gbamenus3": [["--approved", "--all"],                                         # T-554: the menu leftovers, all A
                  ["--t561", "--approved", "--pick", "emotes=A,itemfinder=A,questlog=1,qldesc=A,banner=A,helpscreen=1"],
                  ["--t563", "--approved", "--all"]],
    #              T-561: the field overlays, the user's picks of 2026-11-14 (its report exits 1 on drift); T-563: the
    #              INDEX and the map, all A (the user, 2026-11-14; its report exits 1 on drift too)
    #  T-524: the same shape; the user chose 2 Readout on 2026-11-06. The write copies gfx/drafts/t524_battle_ui/2 and
    #  splices tiles 66-70 into the elements sheet, so a sandboxed write changes nothing when the engine is right.
    "gbabattleui": [["--approved", "--main", "2"]],
    #  T-525: --write refuses without --approved; the user said "Build all 41", "Build all 47" and "Build all 57" on
    #  2026-11-07 and "Build all" (batch 4, "Keep all 20" berries) on 2026-11-09 (APPROVED is every icon in batches 1-4,
    #  and --all writes all four), and the report exits 1 when the engine is not what that write makes.
    "gbaitemicons": [["--approved", "--all"]],
    #  T-527: the same shape; the user picked "A outdoors, B indoors" on 2026-11-07 (APPROVED is all nine terrains,
    #  and --all writes them). The write copies each pick into graphics/battle_terrain and reruns gbabattlebg's write,
    #  and the report exits 1 when the engine is not what that write makes.
    "gbabattleart": [["--approved", "--all"]],
    #  T-530: the same shape; the user said "A for all four" (party, SUMMARY, item screens, PC: the paw, all 16
    #  wallpapers) on 2026-11-07. APPROVED holds the picks, --all writes them, and the report exits 1 when the engine is
    #  not what that write makes.
    "gbamenus": [["--approved", "--all"]],
    #  T-530's second pass: the same shape; the user said "Build all in A", with B SCORE for the INDEX's area map, on
    #  2026-11-08 (the TOOLKIT, the MART, the INDEX's icons and area map, the TRAP TABLE's pocket, the hold marks, the
    #  PC's box menu/arrows/waveform/DATA panel). APPROVED holds the picks, --all writes them, and the report exits 1
    #  when the engine is not what that write makes.
    "gbamenus2": [["--approved", "--all"]],
    #  T-537: the same shape; the user picked "A Foundry stock, no blink" on 2026-11-09. The write redraws gbabuilding's
    #  LATER tiles of primary/building's tiles.png, and the report exits 1 when the engine is not what that write makes.
    "gbamachines": [["--approved", "--pick", "A"]],
    #  T-538 batch 1: the same shape; the user picked "A Hearth" on 2026-11-10. The write redraws generic_building_2's
    #  and generic_building_1's tiles and own rows and gbabuilding's LATER_T538 tiles of primary/building's tiles.png,
    #  and the report exits 1 when the engine is not what that write makes.
    "gbahomes": [["--approved", "--pick", "A"]],
    #  T-538 batch 2: the same shape; the user picked "A THE WORKBENCH" on 2026-11-10. The write redraws bike_shop's,
    #  sea_cottage's and lab's tiles and own rows, and the report exits 1 when the engine is not what that write makes.
    "gbaworkrooms": [["--approved", "--pick", "A"]],
    #  T-538 batch 3: the same shape; the user picked "A The keeping" on 2026-11-10. The write redraws fan_club_daycare's
    #  tiles and rows 8, 9, 10, burgled_house's tiles and underground_path's tiles (gbacaves' T538_TUNNEL), and the
    #  report exits 1 when the engine is not what that write makes.
    "gbadwellings": [["--approved", "--pick", "A"]],
    #  T-541: the same shape; the user picked "A The slate" on 2026-11-10. The write redraws museum's tiles and rows 8,
    #  9, 10 (SLATE's MUSEUM OF ERRATA, the WARDEN's house, SELPHY's house), and the report exits 1 when the engine is
    #  not what that write makes.
    "gbamuseum": [["--approved", "--pick", "A"]],
    #  T-540: the same shape; the user picked "C THE GLASSHOUSE" (and the GATEKEEPER's shelf to match) on 2026-11-14.
    #  The write redraws safari_zone_building's tiles and rows 8, 9 and museum tiles 129..136 (gbamuseum's LATER_T540),
    #  and the report exits 1 when the engine is not what that write makes.
    "gbagarden": [["--approved", "--pick", "C"]],
    #  T-542 batch 1: the same shape; the user picked "A Hearth" on 2026-11-10. The write redraws batch 1's 53 tiles of
    #  primary/general's tiles.png (THE ROAD GATES; never a palette, block or map), and the report exits 1 when the
    #  engine is not what that write makes. Batch 2 (THE TOWN PIECES): the user, 2026-11-10, "build as drawn; cave
    #  mouth A" -- its write is a second run, each sandboxed on its own; the report checks both batches either way.
    #  Batch 3 (THE EDGES AND DOORS): the user, 2026-11-10, "A Clear pane" -- a third run; then gbadoors' frames follow.
    "gbaprimary": [["--approved", "--pick", "A"], ["--batch", "2", "--approved", "--pick", "A"],
                   ["--batch", "3", "--approved", "--pick", "A"], ["--batch", "4", "--approved", "--pick", "B"]],
    #  T-447 pair 4: the same shape; the user picked "MANSION A The rack hall, TOWER A The dot screen" on 2026-11-10.
    #  APPROVED holds both picks; the write redraws the MANSION's tiles and rows 7, 8, 12, the diary's four primary
    #  tiles and DAEMON TOWER's tiles and rows 7, 8, 9, 12 (never the stones' slots), and the report exits 1 when the
    #  engine is not what that write makes.
    #  T-447 pair 5: the user picked "PLANT B Growing untended, TANOBY A Carved, not lit" on 2026-11-11 -- a second run,
    #  `--pair 5 --approved`, whose write redraws KEEPALIVE PLANT's tiles and rows 7, 8 (gbacaves' slots kept) and the
    #  seven chambers' tiles and rows 7..12 (each chamber's slots kept); either report checks both pairs in the engine.
    #  T-447 pair 6: the user picked "LEAGUE A The four vessels, HALL A The index card" on 2026-11-11 -- a third run,
    #  `--pair 6 --approved`, whose write redraws the LEAGUE's tiles and rows 7..12 (the nine named blocks keep their
    #  ids) and the HALL OF FAME's own tiles and rows 7, 10, 11 (never the UNION ROOM's); any report checks all three.
    "gbalandmarkrooms": [["--approved"], ["--pair", "5", "--approved"], ["--pair", "6", "--approved"],
                         ["--pair", "7", "--approved"]],
    #  gbatowns' --write refuses without --approved, so --writes never saw its write (found by T-447 pair 5's build,
    #  2026-11-11: an approved write would have changed pokemon_league and sevii_islands_45). With --approved its
    #  sandboxed write is real; the LEAGUE and the HALL are LANDMARKS now (pair 6), and FOUR ISLAND's two post copies
    #  are recorded in generator_drift.json.
    "gbatowns": [["--approved"]],
    #  T-562: the towns' last pret tiles, built 2026-11-14 (engine 0dabcb96e); its --approved write is the user's
    #  picks drawn from BASE, so a sandboxed write is a no-op when the engine is right, and its report exits 1 when not.
    "gbatownslast": [["--approved"]],
    #  T-532: genmusaiseasons needs no flag (the user decided the build 2026-11-08): it writes the 18 seasonal forms --
    #  copies of today's art until gfx/drafts/t532_musai_seasons/finals/ holds a drawing NAMED IN ITS APPROVED_FINAL
    #  (the user's picks, 2026-11-08), the approved summers into gfx/daemons/, and its table and coordinates blocks --
    #  and its report exits 0. port_index's whole-tree --write refuses (generator_drift.json); its seasonal header is --write --seasons.
    "genmusaiseasons": [[]],
    #  T-445: gbapreviews' --write refuses without --approved, so --writes never saw a card written. The user picked
    #  "PLANT A, TANOBY A" on 2026-11-11 (CARDS_APPROVED); `--cards --approved` writes those two into the plant's and
    #  MONEAN's card folders, so a sandboxed write changes nothing when the engine is right. The plain run keeps the report.
    #  Since 2026-11-21 it also writes the seven TANOBY chambers' palettes beside MONEAN's picture (BAND, palette only).
    "gbapreviews": [[], ["--cards", "--approved"]],
    #  T-546: gbacaves' --write refuses without --approved, so --writes never saw it. The user picked "B LIGHT IN THE
    #  SEAMS" on 2026-11-11 (BLACKOUT_APPROVED); `--approved` writes every approved cave and lays THE BLACKOUT's B over
    #  batch E's rock_tunnel last (and hides its threads in OTHER CAVE's four lights). The card ("B only the threads")
    #  is in gbapreviews' CARDS_APPROVED, which the `--cards --approved` run above writes.
    "gbacaves": [["--approved"]],
    #  T-565 batch 1: genuisounds' --write refuses without --approved; its write writes APPROVED (the menu and UI
    #  sounds; the user picked C BOTH for all twenty on 2026-11-17), so a sandboxed write changes nothing when the
    #  engine is right, and its report exits 1 when the engine drifts from a pick.
    "genuisounds": [["--approved"]],
    #  T-565 batch 11: gencries, the same shape -- its write writes APPROVED's cries over pret's .wav (the 388, A THE
    #  TYPE'S VOICE shaped by B THE NAME, the user's pick 2026-11-17; APPROVED is empty while they are a DRAFT), and its
    #  report exits 1 when the engine drifts from an approved cry.
    "gencries": [["--approved"]],
    #  T-490 step 3: gbasplit, the same shape -- its write writes APPROVED (contact is physical, with the user's ten
    #  keeps of 2026-11-18) into battle_moves.h's .split lines, so a sandboxed write changes nothing when the engine is right.
    "gbasplit": [["--approved"]],
    #  These two print their help and exit 1 unless told what to report on: a cycle that is over, and each book.
    "demoaudio": [["R1C1F"]],
    "reviewpdf": [["review"], ["press"], ["lineage"], ["rovernet"]],
}
#  A tool given no runs above is SKIPPED, and says so (T-421): gbadocs used to vanish from the count without a word.
SKIPPED = {name: "docs/private/notebook_docs.json is missing (private, not in git), and gbadocs without it is not a check"
           for name in ("gbadocs",) if ARGS.get(name) == []}
#  C-321: companion_shots' write starts a throwaway hub and photographs the companion's site in Chrome (minutes, and the
#  site exported first): its report is the check; its write is run when THE COMPANION is printed, not here.
ARGS["companion_shots"] = []
SKIPPED["companion_shots"] = "its write photographs the companion's site in Chrome against a throwaway hub; run by hand before printing THE COMPANION"
#  THE SITE (the user, 2026-11-22): eudaimonia_shots' write starts a throwaway EUDAIMONIA and photographs it in
#  Chrome, as companion_shots does the companion's
ARGS["eudaimonia_shots"] = []
SKIPPED["eudaimonia_shots"] = "its write photographs a throwaway EUDAIMONIA in Chrome; run by hand before printing THE SITE"
#  T-835: syncup's write is the day's SyncUp, made by THE METRONOME's first wake: run here it would make one, and its
#  report reads Redmine and EUDAIMONIA. tools/test_syncup.py is its check.
ARGS["syncup"] = []
SKIPPED["syncup"] = "its write is the day's SyncUp, made by THE METRONOME; tools/test_syncup.py checks it"
SKIPPED["showcase"] = "its write is a cycle's list of what is presented, made by the session that makes the ShowCase; tools/test_showcase.py checks it"
ARGS["oneone"] = []   # T-839: the same, for the week's 1:1s
SKIPPED["oneone"] = "its write is the week's 1:1s, made by THE METRONOME; tools/test_oneone.py checks it"
ARGS["parallax"] = ["--offline"]   # T-841: the year's PARALLAX plan, and what is due
SKIPPED["adhoc"] = "it writes only the meeting a person calls on EUDAIMONIA (E-101); tools/test_adhoc.py checks it"
SKIPPED["parallax"] = "its write is the day's PARALLAX and the year's plan, made by THE METRONOME; tools/test_parallax.py checks it"
#  T-852: resonance's write is the day's numbers (and, with --notes, a cycle's LINER NOTES by a model), made by THE
#  METRONOME's first wake. tools/test_resonance.py is its check.
SKIPPED["resonance"] = "its write is the day's RESONANCE numbers, made by THE METRONOME; tools/test_resonance.py checks it"
#  metronome only passes --write on to the meetings' tools; it has no write mode of its own.
SKIPPED["metronome"] = "it has no write of its own; tools/test_metronome.py checks it"


def release_patches():
    """The newest release's patches, which are gitignored: a worktree or a fresh clone has its notes and none of them."""
    import ghrelease
    return glob.glob(os.path.join(ghrelease.newest()[1], "PATCHES", "*.bps"))


if not release_patches():
    SKIPPED["ghrelease"] = "the newest release's patches are not here (gitignored: a worktree or a fresh clone), and it refuses without them"


def generators(only):
    out = []
    for f in sorted(os.listdir(TOOLS)):
        if not f.endswith(".py") or f == SELF:
            continue
        src = open(os.path.join(TOOLS, f), encoding="utf-8", errors="ignore").read()
        if "--write" not in src or "__main__" not in src and "sys.exit(main())" not in src and "main()" not in src:
            continue
        if only and not any(o in f for o in only):
            continue
        out.append(f)
    return out


def dirty():
    """Every changed or untracked path in both repos -- a report-mode run must leave this unchanged."""
    seen = set()
    for repo in (ROOT, os.path.join(ROOT, "engineGba")):
        r = subprocess.run(["git", "-C", repo, "status", "--porcelain", "-uall"], capture_output=True, text=True)
        for line in r.stdout.splitlines():
            path = line[3:]
            st = os.path.join(repo, path)
            try:
                seen.add((repo, path, os.path.getmtime(st), os.path.getsize(st)))
            except OSError:
                seen.add((repo, path, None, None))
    return seen


#  T-421: a report-mode preview goes to /tmp/<name> unless DAEMONS_PREVIEW_DIR says otherwise (daemonslib.preview),
#  so this run's previews go to a directory of its own, removed at exit -- not over another session's /tmp/<name>.
_PREVIEWS = None


def preview_env():
    global _PREVIEWS
    if _PREVIEWS is None:
        import atexit, shutil, tempfile
        _PREVIEWS = tempfile.mkdtemp(prefix="check_generators-previews-")
        atexit.register(shutil.rmtree, _PREVIEWS, True)
    return dict(os.environ, DAEMONS_PREVIEW_DIR=_PREVIEWS)


def run(f):
    t0 = time.time()
    code, last = 0, ""
    for extra in ARGS.get(f[:-3], [[]]):
        try:
            r = subprocess.run([sys.executable, os.path.join(TOOLS, f)] + extra, cwd=ROOT, capture_output=True,
                               text=True, timeout=LIMIT, stdin=subprocess.DEVNULL, env=preview_env())
            out = (r.stderr.strip() or r.stdout.strip()).splitlines()
            if r.returncode != 0:
                code, last = r.returncode, " ".join(extra) + ": " + (out[-1] if out else "")
                break
        except subprocess.TimeoutExpired:
            code, last = "timeout", "did not finish in %ds" % LIMIT
            break
    return f, code, time.time() - t0, last


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    tools = generators(args)
    before = dirty()
    #  Serial, because several of these read and rewrite the same trees and a parallel run would make rule 3
    #  unanswerable -- which tool touched the file?
    bad, results = [], []
    for f in tools:
        if f[:-3] in SKIPPED:
            print("  skipped %s: %s" % (f, SKIPPED[f[:-3]]))
            continue
        b0 = dirty()
        f, code, secs, last = run(f)
        wrote = sorted(p for (_, p, _, _) in (dirty() - b0))
        results.append((f, code, secs))
        name = f[:-3]
        fail = None
        if code != 0:
            fail = "exit %s: %s" % (code, last[:120])
        elif wrote:
            fail = "wrote in report mode: %s" % ", ".join(wrote[:4])
        if name in EXCUSED:
            if fail is None:
                bad.append((f, "passes now -- take it out of EXCUSED (%s)" % EXCUSED[name]))
            continue
        if fail:
            bad.append((f, fail))
        if "--times" in sys.argv:
            print("  %6.1fs  %s" % (secs, f))
    if dirty() != before:
        bad.append(("(all)", "the trees changed during the run"))
    total = sum(s for _, _, s in results)
    if bad:
        print("  %d of %d generators do not run cleanly in report mode:" % (len(bad), len(tools)))
        for f, why in bad:
            print("     %-30s %s" % (f, why))
        return 1
    skipped = sum(1 for f in tools if f[:-3] in SKIPPED)
    excused = sum(1 for f in tools if f[:-3] in EXCUSED)
    print("  all %d generators run in report mode, exit 0, and write nothing; %d excused, each with its reason%s (%.0fs)."
          % (len(tools) - excused - skipped, excused, "; %d SKIPPED (above)" % skipped if skipped else "", total))
    return 0


# ---------------------------------------------------------------------------------------------------------------------
# --writes: EVERY TOOL'S WRITE, FOR REAL, IN A SANDBOX (2026-09-25, T-292).
#
# Report mode proves a tool still runs; it proves nothing about the write. gbaowslots.py --write stopped at a NameError
# for four days while its report passed (engine.md trap 34), and port_hearsay.py --write would quietly undo later work
# -- TM for PLUGIN, "Freezing" for FROZEN, the leaders' music cues -- because a tool's output is layered over by later
# passes and nothing compares the two (trap 32). So this makes a throwaway worktree of BOTH repos, runs every tool's
# --write there, one at a time, and resets between them. Two things are held:
#
#   CRASH  a traceback. A refusal with its own message (a one-shot that is already done) is not a crash.
#   DRIFT  the files the write would change. Drift is not always wrong -- a tool can be stale, or right about files
#          that drifted from it -- so it is compared with tools/generator_drift.json, the known state, which says for
#          each drifting tool which files and why. NEW drift fails; drift that has gone is reported, to update the file.
#
# A tool in generator_drift.json must not be run with --write on the whole tree: read what it would change first.

SANDBOX = os.path.expanduser("~/.cache/daemons/writes-sandbox")
DRIFT = os.path.join(TOOLS, "generator_drift.json")
#  Tools the sandbox cannot hold: each needs something a fresh worktree does not have. One line each.
SANDBOX_EXCUSED = {
    "romrelease":    "builds all four ROMs and files a release",
    "port_gamedata": "writes into the AI playtester's fork (engineAi), which is never sandboxed",
    "port_prompts":  "writes into the AI playtester's fork (engineAi), which is never sandboxed",
    #  2026-11-16: it crashed here on companion/server/data/art -- the sandbox holds no companion/, and linking the real
    #  one would let a sandboxed write reach it. Its report still runs in the plain check.
    "shelfcovers":   "reads and writes the companion's shelf art (companion/server/data/art), a repo never sandboxed",
    "check_reach":   "a check, not a generator",
    #  T-476: it draws each daemon from the BUILT front.4bpp and normal.gbapal, which a fresh worktree has none of.
    "manual":        "reads the build's .4bpp and .gbapal pictures (gitignored), and writes the manual's PDF",
    "demoaudio":     "records a cycle's demo with the house's voices",
    "reviewpdf":     "prints the reviews' PDFs in Chrome, from the build's pictures (gitignored)",
    "genscore":      "draws its sheet's daemons from the build's .4bpp and .gbapal pictures (gitignored)",
}


def sandbox():
    """Fresh detached worktrees of both repos at HEAD, linked as setup.sh links the real ones, with the engine's built
    helpers and link maps copied in (all gitignored, so a reset leaves them)."""
    import shutil
    d, e = os.path.join(SANDBOX, "docs"), os.path.join(SANDBOX, "engine")
    eng = os.path.realpath(os.path.join(ROOT, "engineGba"))
    for repo, path in ((ROOT, d), (eng, e)):
        subprocess.run(["git", "-C", repo, "worktree", "remove", "--force", path], capture_output=True)
        subprocess.run(["git", "-C", repo, "worktree", "prune"], capture_output=True)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        subprocess.run(["git", "-C", repo, "worktree", "add", "--detach", path, "HEAD"], check=True, capture_output=True)
    #  engineAi is only READ by the tools sandboxed here (gbadreams reads its progress steps) -- the real fork is linked,
    #  and the two that write it are SANDBOX_EXCUSED (found 2026-10-15: gbadreams crashed without it).
    for link, target in (("engineGba", e), ("engine", os.path.realpath(os.path.join(ROOT, "engine"))),
                         ("engineAi", os.path.realpath(os.path.join(ROOT, "engineAi")))):
        if os.path.exists(target):
            os.symlink(target, os.path.join(d, link))
    for t in os.listdir(os.path.join(eng, "tools")):
        b = os.path.join(eng, "tools", t, t)
        if os.path.isfile(b) and os.access(b, os.X_OK):
            shutil.copy2(b, os.path.join(e, "tools", t, t))
    #  agbcc installs INTO the engine's tools/ and is gitignored, so a worktree has none; gbabudget measures the save
    #  blocks with it and, without it, silently dropped engine.md's whole save table (found 2026-10-15).
    if os.path.isdir(os.path.join(eng, "tools", "agbcc")) and not os.path.exists(os.path.join(e, "tools", "agbcc")):
        os.symlink(os.path.join(eng, "tools", "agbcc"), os.path.join(e, "tools", "agbcc"))
    #  T-421: the build writes ten headers from json (map_groups.h, layouts.h, region_map_sections.h, items.h ...) and
    #  gitignores them, so a worktree has none -- companion_export and genholidays crashed on map_groups.h. Made here
    #  as the build makes them, from the worktree's own json, by the helpers just copied in (`make generated`); they
    #  are ignored files, so a reset keeps them.
    subprocess.run(["make", "-C", e, "generated", "-j8"], check=True, capture_output=True)
    for f in os.listdir(eng):
        if f.startswith("daemonsCont") and f.endswith((".map", ".elf", ".gba")):
            shutil.copy2(os.path.join(eng, f), os.path.join(e, f))
    return d, e


def writes():
    import json
    d, e = sandbox()
    known = json.load(open(DRIFT)) if os.path.exists(DRIFT) else {}
    def reset():
        for r in (d, e):
            subprocess.run(["git", "-C", r, "checkout", "--", "."], capture_output=True)
            subprocess.run(["git", "-C", r, "clean", "-fdq", "-e", "engineGba", "-e", "engine", "-e", "engineAi", "-e", "tools/agbcc"], capture_output=True)
    crashes, drift, t0 = [], {}, time.time()
    for f in generators([]):
        name = f[:-3]
        if name in EXCUSED or name in SANDBOX_EXCUSED:
            continue
        if name in SKIPPED:
            print("  skipped %s: %s" % (name, SKIPPED[name]))
            continue
        for extra in ARGS.get(name, [[]]):
            reset()
            try:
                #  --over-later-work: a tool the record marks STALE refuses a plain --write now (driftguard.py, T-293),
                #  and this is the one place that must see what it WOULD do, to keep the record true.
                r = subprocess.run([sys.executable, os.path.join(d, "tools", f)] + extra + ["--write", "--over-later-work"], cwd=d,
                                   capture_output=True, text=True, timeout=600, stdin=subprocess.DEVNULL,
                                   env=preview_env())
                if "Traceback (most recent call last)" in r.stderr:
                    crashes.append((name, extra, r.stderr.strip().splitlines()[-1]))
            except subprocess.TimeoutExpired:
                crashes.append((name, extra, "did not finish in 600s"))
            #  A change of line endings alone is not drift: the engine's .gitattributes asks CRLF of every .pal, and a
            #  tool that writes LF would read as drifting on every run (found 2026-10-15). So: content changes, and
            #  new files -- not git status.
            for repo, tag in ((d, "docs"), (e, "engine")):
                changed = subprocess.run(["git", "-C", repo, "diff", "--ignore-cr-at-eol", "--name-only"],
                                         capture_output=True, text=True).stdout.splitlines()
                new_files = subprocess.run(["git", "-C", repo, "ls-files", "--others", "--exclude-standard"],
                                           capture_output=True, text=True).stdout.splitlines()
                for path in changed + new_files:
                    if path not in ("engineGba", "engine", "engineAi"):
                        drift.setdefault(name, set()).add("%s:%s" % (tag, path))
    reset()
    new = {n: sorted(fs - set(known.get(n, {}).get("files", []))) for n, fs in drift.items()}
    new = {n: fs for n, fs in new.items() if fs}
    #  a tool that is never sandboxed cannot be seen to drift, so its entry stays (port_prompts, T-319)
    unseen = set(EXCUSED) | set(SANDBOX_EXCUSED)
    gone = sorted(n for n in known if n not in drift and n not in unseen)
    for n, extra, last in crashes:
        print("  !! %s%s --write crashes: %s" % (n, (" " + " ".join(extra)) if extra else "", last[:140]))
    for n, fs in sorted(new.items()):
        print("  !! %s --write would change what generator_drift.json does not know: %s" % (n, ", ".join(fs[:4])))
    for n in gone:
        print("  %s no longer drifts -- take it out of generator_drift.json" % n)
    print("  %d tools' writes run in a sandbox (%.0fs): %d crash, %d drift as known, %d drift anew"
          % (len(generators([])) - len(EXCUSED) - len(SANDBOX_EXCUSED), time.time() - t0, len(crashes),
             sum(1 for n in drift if n in known), len(new)))
    if "--record" in sys.argv:
        out = {n: {"why": known.get(n, {}).get("why", "UNREVIEWED"), "files": sorted(fs)} for n, fs in sorted(drift.items())}
        out.update({n: known[n] for n in known if n in unseen and n not in out})
        json.dump(out, open(DRIFT, "w"), indent=1, ensure_ascii=False)
        open(DRIFT, "a").write("\n")
        print("  recorded %d drifting tools in generator_drift.json" % len(out))
    return 1 if crashes or new else 0


if __name__ == "__main__":
    sys.exit(writes() if "--writes" in sys.argv else main())
