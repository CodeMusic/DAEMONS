# One run of THE METRONOME (T-767)

Two scheduled tasks of the desktop app on roverbyteseer, `daemons-metronome-a` and `-b`, each run this every half hour, a
quarter of an hour apart. The user approved the routine on 2026-12-06 (FRM/README.md, THE METRONOME). A run cannot start
another session (T-764), so **the run becomes the lane's own session**. Nobody is watching it.

You start in the shared checkout, `~/Projects/DAEMONS`. Never edit in it or switch its branch.

1. `git pull --ff-only` there, if it is on `main`; if that fails, carry on.
2. `python3 tools/metronome.py tidy --act`.
3. Read the plan's use with `mcp__ccd_session_mgmt__get_usage`. Then
   `python3 tools/metronome.py due --take --usage-week P`, P being "Weekly · all models", with `--usage-5h P` too where the
   plan has a 5-hour window. Add `--usage-credit C`, C being `plan.extraUsage.percentUsed`, only when
   `plan.extraUsage.enabled` is true and that percent is there; otherwise leave `--usage-credit` out (there is then no
   credit check). If the week's use could not be read, leave `--usage-week` out: no Claude channel is woken.
4. If it says `"refine"`, do refinement's apply first, and then GAMEPLAN's; if it says `"gameplan"`, do GAMEPLAN's (both below).
5. `"started"` names the channels another harness works (E-152). Their runs are going already, in the background, and look after
   themselves: do nothing for them. If `"wake"` is empty, end at once, in one line. Keep no task list.
6. Otherwise it names one lane, whose lock is now taken. Give this session its `session_title`
   (`mcp__ccd_session_mgmt__set_session_title`), make your own worktree with `EnterWorktree`, and follow its `prompt`. If you
   cannot begin, `python3 tools/metronome.py release LANE --not-started` and end.

**Refinement's apply**, once a cycle, from two hours past its Monday's 8:00 deadline (a session may have done it first). Run
`python3 tools/refinement.py apply --cycle CYCLE --write`, which reads the user's picks from EUDAIMONIA, then
`python3 tools/metronome.py refined CYCLE`. If it stops because the picks could not be read, do neither: never take a page you
could not read for a page left unanswered. If it says they went in already, run only the second.

**GAMEPLAN's apply** (T-894), right after refinement's, from R2C2F on; for an earlier cycle skip it. Run
`python3 tools/gameplan.py apply --cycle CYCLE --write` (it may take ten minutes: the daemons vote on what they have not yet), then
`python3 tools/metronome.py planned CYCLE`. If it stops for any other reason than having gone in already, do not run the second: the
next run tries again.
