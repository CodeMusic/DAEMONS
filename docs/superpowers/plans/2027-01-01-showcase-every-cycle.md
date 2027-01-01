# The ShowCase made every cycle: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** When a cycle ends, a ticket for its ShowCase opens for a Conductor's channel, Ready in the running cycle, so
the wake that exists makes the ShowCase with no action from the user.

**Architecture:** A new tool, `tools/showcase.py`, decides with no model: whether a ShowCase is owed, whose turn it is,
and which finished tickets each channel presents. THE METRONOME's daily hook asks it once a day. The making itself is
the five steps that exist (`demoaudio.py`, `demopage.py`), done by the woken channel's session from a written
procedure. The page gains an ALSO FINISHED list, and both page builders learn LATENT cycles.

**Tech Stack:** Python 3 standard library and `unittest` (DAEMONS `tools/`); TypeScript on Node 22.18+ with `node --test`
(EUDAIMONIA).

**Spec:** `docs/superpowers/specs/2027-01-01-hosted-ceremonies-design.md`, section 5 and Waystep 1 of *The order*. This
is the first of five plans, one a Waystep. Hosting (the rungs, the claim, the host's opening and closing, the report)
is not in this plan.

## Global Constraints

- Every new word a person reads is DRAFT, and marked so where the file marks its others.
- A ShowCase's words are checked by a session before they are recorded. `demoaudio.py`'s `--checked` gate is not
  weakened or bypassed.
- Only a channel worked by Claude makes a ShowCase, and never `writer` (`metronome.ALONE`).
- One ShowCase ticket a cycle, ever. A cancelled one is not opened again.
- AUTO MERGE may merge a ShowCase (the user, 2027-01-01): its ticket is not flagged.
- A channel presents at most **two** features (DRAFT, `PRESENTS = 2`); the rest are ALSO FINISHED.
- The tool never merges, never pushes, and changes tickets only through `tickets.py`'s functions.
- `tools/showcase.py` imports nothing heavier than the standard library and `tickets`, `org`, `metronome` at import.
  `demoaudio` (numpy, the companion) is imported inside the one function that needs it, so the tests run without them.
- Tests isolate their home and org: `testhome.isolate()` and `testhome.environ(DAEMONS_ORG="first")` in `setUpModule`.
- Run tools and tests on the laptop with `~/.pyenv/shims/python3`. Commit by path in the shared checkout.
- Do not run `showcase.py due --act` by hand: it opens a real ticket that wakes a channel.

## Review Focus

1. **The running cycle is not in the tracker yet** (its version was never made): `due` opens nothing and says so, and
   never opens a ticket it cannot then make Ready.
2. **The ticket was opened but never made Ready** (the second call failed): the next day's `due` makes that same ticket
   Ready, and opens no second one.
3. **Nothing was finished**, or only an earlier ShowCase's own ticket: no ShowCase is owed.
4. **The site cannot be reached** and the org falls back to its first names, which have no Conductors: nothing is
   opened, and the reason is said. A maker is never guessed.
5. **A channel's finished tickets all tie** (no pictures, no estimates): the choice is the same every run, by ticket
   order.

Each has its test in the task that owns the code (Tasks 1 and 2).

---

### Task 1: What each channel presents

**Files:**
- Create: `tools/showcase.py`
- Create: `tools/test_showcase.py`
- Modify: `tools/demoaudio.py` (`features`, lines 129-151)
- Modify: `tools/check_generators.py` (one `SKIPPED` entry, beside the one for `syncup`)

**Interfaces:**
- Produces:
  - `SUBJECT: re.Pattern`, `^ShowCase (R[1-9]\d{0,3}(?:C[1-9][FH]|L))\b`: a ShowCase ticket's title, its cycle in group 1.
  - `PRESENTS = 2`
  - `chosen(features: list[dict], pictured: set[str], presents: int = PRESENTS) -> tuple[list[dict], list[dict]]`
    returning `(presented, also)`. A feature is `demoaudio.features`' dict: `ticket`, `title`, `lead`, `estimate`.
  - `listing(cy: dict) -> dict`: `{"cycle": str, "presented": [ticket], "also": [{"ticket", "title", "lane"}]}`
  - the file `FRM/<cycle folder>/showcase.json`, holding `listing`'s dict (Task 4 reads it).
  - `demoaudio.features` dicts gain `"estimate": str` ("" where none) and leave out ShowCase tickets.

- [ ] **Step 1: Write the failing tests** in `tools/test_showcase.py`, a `unittest` file with the `setUpModule` the
  Global Constraints name and `if __name__ == "__main__": unittest.main()`.

```python
def f(ticket, lead="game", estimate="", title=None):
    return {"ticket": ticket, "title": title or ticket, "lead": lead, "estimate": estimate}

class Chosen(unittest.TestCase):
    def test_two_a_channel_pictures_first(self):
        shown, also = s.chosen([f("T-1"), f("T-2"), f("T-3"), f("E-9", "hub")], {"T-3"})
        self.assertEqual([x["ticket"] for x in shown], ["T-3", "T-1", "E-9"])
        self.assertEqual([x["ticket"] for x in also], ["T-2"])

    def test_then_the_larger_estimate(self):
        shown, _ = s.chosen([f("T-1", estimate="2"), f("T-2", estimate="8"), f("T-3", estimate="5")], set())
        self.assertEqual([x["ticket"] for x in shown], ["T-2", "T-3"])

    def test_a_tie_goes_by_ticket_order(self):          # Review Focus 5
        every = [f("C-4"), f("T-30"), f("T-4"), f("E-1")]
        self.assertEqual([x["ticket"] for x in s.chosen(every, set())[0]], ["T-4", "T-30"])
        self.assertEqual(s.chosen(every, set()), s.chosen(list(reversed(every)), set()))

    def test_no_channel_is_only_listed(self):
        shown, also = s.chosen([f("T-1", lead=None)], {"T-1"})
        self.assertEqual((shown, [x["ticket"] for x in also]), ([], ["T-1"]))

    def test_a_showcases_own_title(self):
        self.assertEqual(s.SUBJECT.match("ShowCase R2C1F: what the cycle finished").group(1), "R2C1F")
        self.assertEqual(s.SUBJECT.match("ShowCase R3L: what").group(1), "R3L")
        self.assertIsNone(s.SUBJECT.match("The ShowCase page"))
```

- [ ] **Step 2: Run them and see them fail**

Run: `~/.pyenv/shims/python3 tools/test_showcase.py`
Expected: an import error, `No module named 'showcase'`.

- [ ] **Step 3: Implement `SUBJECT`, `PRESENTS` and `chosen` in `tools/showcase.py`**

Order within a channel: pictured first, then the estimate as a number, larger first (none is 0), then ticket order,
which is `("TCEB".index(letter), number)` as `demopage.features` sorts. `presented` keeps that order channel by
channel, channels in the order their first ticket sorts; `also` is every other feature in ticket order.

- [ ] **Step 4: Run the tests and see them pass**

Run: `~/.pyenv/shims/python3 tools/test_showcase.py`
Expected: `OK`, 5 tests.

- [ ] **Step 5: `demoaudio.features` gives the estimate and leaves out a ShowCase's own ticket**

In `features`, skip an issue whose `title` matches `showcase.SUBJECT`, and add
`"estimate": tickets.cf(i).get("Estimate") or ""` to each dict. `demoaudio` may import `showcase` at its top.

- [ ] **Step 6: Implement `listing(cy)` and the `features` command**

`listing` imports `demoaudio` inside itself, takes `demoaudio.features(cy)`, calls a feature pictured when
`demoaudio.pictures(ticket)` is not empty, and treats one whose channel has no daemon (`demoaudio.daemon_of`) as having
no channel. `python3 tools/showcase.py features R2C1F` prints each channel's presented tickets and then the rest;
with `--write` it writes `showcase.json` into `tickets.frm_folder(cy)`, by a temporary file and a rename.

- [ ] **Step 7: Name it in `check_generators.py`**

```python
SKIPPED["showcase"] = "its write is a cycle's list of what is presented, made by the session that makes the ShowCase; tools/test_showcase.py checks it"
```

- [ ] **Step 8: Commit**

```bash
git add -- tools/showcase.py tools/test_showcase.py
git commit -m "T-930: what each channel presents at a ShowCase, two at most; the rest are listed" -- tools/showcase.py tools/test_showcase.py tools/demoaudio.py tools/check_generators.py
```

---

### Task 2: The ShowCase's ticket at a cycle's end

**Files:**
- Modify: `tools/showcase.py`
- Modify: `tools/test_showcase.py`

**Interfaces:**
- Consumes: `SUBJECT` (Task 1); `tickets.frm_cycle`, `frm_cycle_on`, `frm_folder`, `Redmine`, `new_ticket`, `update`,
  `find`, `cf`, `DONE`, `PROJECT_OF`; `org.refresh`, `org.FIELDS`, `org.SIGNERS`, `org.WORKERS`; `metronome.ALONE`;
  `refinement.lane_of(issue) -> str | None`, the channel a ticket is assigned to.
- Produces:
  - `previous(cy: dict) -> dict | None`
  - `makers(fields: dict, signers: dict, workers: dict) -> list[str]`
  - `turn(makers: list[str], made: list[str]) -> str | None`, `made` being the lanes of earlier ShowCase tickets,
    oldest first.
  - `due(today: datetime.date, rm) -> dict` with keys `cycle`, `into`, `do` (`"open"`, `"ready"` or `None`), `why`,
    `maker`, `ticket`.
  - `act(d: dict, rm) -> str | None`: does what `due` said, returns the ticket's id.
  - the ticket's title: `ShowCase <cycle>: what the cycle finished, shown by its daemons` (DRAFT).

- [ ] **Step 1: Write the failing tests.** A fake tracker stands in for `tickets.Redmine`:

```python
class Fake:
    """issues by project; versions by project; in_version by version id."""
    def __init__(self, issues=(), versions=("R2C1F", "R2C2F"), done=2):
        self._issues, self._versions, self._done = list(issues), versions, done
    def issues(self, ident): return self._issues if ident == "daemons" else []
    def versions(self, ident): return {n: k for k, n in enumerate(self._versions, 1)}
    def in_version(self, vid): return [issue(f"T-{n}", "Done") for n in range(1, self._done + 1)] if vid == 1 else []
    def statuses(self): return {"Ready for Development": 7}

def issue(key, status="Backlog", version=None, lane="game", title=None):
    return {"id": int(key[2:]), "subject": f"{key} {title or 'about it'}", "status": {"name": status},
            "assigned_to": {"name": f"Lane {lane}"}, "fixed_version": {"name": version} if version else None,
            "custom_fields": [{"name": "Ticket", "value": key}]}

DAY = datetime.date(2027, 1, 4)                         # R2C2F's first day; R2C1F ended the day before
CONDUCTORS = {"Worlds": ["game"], "Companions": ["app"], "Platform": ["ops"], "Voices": ["writer"]}
FIELDS = {"Worlds": ["game", "story"], "Companions": ["app"], "Platform": ["hub", "ops"], "Voices": ["writer"]}
```

  and, with `org.FIELDS`, `org.SIGNERS`, `org.WORKERS` patched to those and `showcase.has_page` patched to `False`
  unless the test says otherwise:

```python
class Turn(unittest.TestCase):
    def test_the_first_cycle_has_none_before_it(self):
        self.assertIsNone(s.previous(tk.frm_named("R1C1F")))
        self.assertEqual(s.previous(tk.frm_named("R2C2F"))["name"], "R2C1F")

    def test_conductors_claude_works_and_never_writer(self):
        self.assertEqual(s.makers(FIELDS, CONDUCTORS, {"app": "openrouter"}), ["game", "ops"])

    def test_never_made_first_then_longest_ago(self):
        self.assertEqual(s.turn(["game", "app", "ops"], []), "game")
        self.assertEqual(s.turn(["game", "app", "ops"], ["game"]), "app")
        self.assertEqual(s.turn(["game", "app", "ops"], ["game", "app", "ops", "game"]), "app")
        self.assertIsNone(s.turn([], ["game"]))

class Due(unittest.TestCase):
    def test_owed(self):
        d = s.due(DAY, Fake())
        self.assertEqual((d["cycle"], d["into"], d["do"], d["maker"]), ("R2C1F", "R2C2F", "open", "game"))

    def test_the_page_is_there(self):
        with mock.patch.object(s, "has_page", lambda cy: True):
            self.assertIsNone(s.due(DAY, Fake())["do"])

    def test_one_ticket_a_cycle_even_a_cancelled_one(self):
        for status in ("In progress", "Done", "Cancelled"):
            had = issue("T-940", status, "R2C2F", title="ShowCase R2C1F: what the cycle finished")
            d = s.due(DAY, Fake([had]))
            self.assertEqual((d["do"], d["ticket"]), (None, "T-940"), status)

    def test_opened_but_never_made_ready(self):          # Review Focus 2
        had = issue("T-940", "Backlog", None, title="ShowCase R2C1F: what the cycle finished")
        d = s.due(DAY, Fake([had]))
        self.assertEqual((d["do"], d["ticket"]), ("ready", "T-940"))

    def test_the_running_cycle_is_not_in_the_tracker(self):   # Review Focus 1
        d = s.due(DAY, Fake(versions=("R2C1F",)))
        self.assertIsNone(d["do"]); self.assertIn("R2C2F", d["why"])

    def test_nothing_was_finished(self):                  # Review Focus 3
        self.assertIsNone(s.due(DAY, Fake(done=0))["do"])

    def test_an_earlier_showcase_is_not_a_finished_feature(self):   # Review Focus 3
        rm = Fake(done=1)
        rm.in_version = lambda vid: [issue("T-900", "Done", title="ShowCase R1C3H: what the cycle finished")] if vid == 1 else []
        self.assertIsNone(s.due(DAY, rm)["do"])

    def test_no_conductor_known(self):                    # Review Focus 4
        with mock.patch.object(s.org, "SIGNERS", {}):
            d = s.due(DAY, Fake())
        self.assertIsNone(d["do"]); self.assertIn("Conductor", d["why"])

    def test_the_turn_reads_earlier_tickets(self):
        had = issue("T-900", "Done", "R2C1F", lane="game", title="ShowCase R1C3H: what the cycle finished")
        self.assertEqual(s.due(DAY, Fake([had]))["maker"], "app")

class Act(unittest.TestCase):
    def test_opened_for_the_maker_and_made_ready_in_the_running_cycle(self):
        with mock.patch.object(s.tk, "new_ticket", return_value="T-941") as new, mock.patch.object(s.tk, "update") as update:
            self.assertEqual(s.act(s.due(DAY, Fake()), Fake()), "T-941")
        a = new.call_args[0][0]
        self.assertEqual((a.lane, a.project, a.to, a.estimate), ("ops", "daemons", "game", "5"))
        self.assertTrue(s.SUBJECT.match(a.title)); self.assertNotIn("\n", a.body)
        key, change = update.call_args[0][1], update.call_args[0][2]
        self.assertEqual((key, change), ("T-941", {"status_id": 7, "fixed_version_id": 2}))

    def test_nothing_owed_does_nothing(self):
        with mock.patch.object(s.tk, "new_ticket") as new:
            self.assertIsNone(s.act({"do": None}, Fake()))
        new.assert_not_called()
```

- [ ] **Step 2: Run them and see them fail**

Run: `~/.pyenv/shims/python3 tools/test_showcase.py`
Expected: failures naming `previous`, `makers`, `turn`, `due` and `act`.

- [ ] **Step 3: Implement `previous`, `makers`, `turn` and `has_page(cy) -> bool`**

`makers` walks `fields` in its own order and, in each, the lanes `signers` names, keeping one that
`workers.get(lane, "claude") == "claude"` and is not in `metronome.ALONE`. `turn` gives the first maker absent from
`made`, else the one whose last place in `made` is earliest. `has_page` is whether `demo.html` is in
`tk.frm_folder(cy)`.

- [ ] **Step 4: Implement `due(today, rm)`**

The cycle owed is `previous(tk.frm_cycle_on(today))`. Its checks, in this order, each with a plain `why`: none before
it; its page is there; a ticket for it exists (then `do` is `"ready"` only if that ticket is in Backlog with no cycle,
else `None`); the running cycle has no version in `daemons`; nothing finished (tickets with a status in `tk.DONE`
across `tk.PROJECT_OF`'s projects, ShowCase tickets not counted); no maker. Otherwise `do` is `"open"`. A ticket's
title is its `subject` without its own id, exactly as `demoaudio.features` strips it
(`re.sub(r"^%s\s+" % re.escape(key), "", subject)`, `key` being `tk.cf(issue)["Ticket"]`); `made` for `turn` is
`refinement.lane_of` of every ShowCase ticket in `daemons`, by issue id, those with no channel left out.

- [ ] **Step 5: Implement `act(d, rm)` and the `due` command**

`act` opens with `tk.new_ticket` as `ops`, for the maker (`to`), in `daemons`, estimate `"5"`, `where` set to
`FRM/README.md, Making a ShowCase`, `source` set to `THE METRONOME, <today>`, and this one-line body (DRAFT):
`Make <cycle>'s ShowCase by FRM/README.md's Making a ShowCase: the list, the words, the check, the recording, the page, then a pull request.`
`new_ticket` takes an `argparse.Namespace` and reads all of `title`, `body`, `where`, `source`, `lane`, `project`,
`to`, `estimate`, `step_of` (`None`), `latent` (`False`), `goal` (`None`) and `relate` (`[]`): give it every one.
It then makes the ticket Ready with `tk.update(rm, key, {"status_id": ..., "fixed_version_id": ...}, note)`, the
status from `rm.statuses()["Ready for Development"]` and the version from `rm.versions("daemons")[d["into"]]`, as
`metronome.py` line 430 does. For `"ready"` it does only that second call. `python3 tools/showcase.py due` prints the cycle, what it would do and
why; `--act` calls `org.refresh()` first and then does it.

- [ ] **Step 6: Run the tests and see them pass**

Run: `~/.pyenv/shims/python3 tools/test_showcase.py`
Expected: `OK`, 19 tests.

- [ ] **Step 7: Commit**

```bash
git commit -m "T-930: a cycle's end opens its ShowCase's ticket, Ready, for the Conductor whose turn it is" -- tools/showcase.py tools/test_showcase.py
```

---

### Task 3: THE METRONOME asks once a day

**Files:**
- Modify: `tools/metronome.py` (`syncups`, lines 723-740)
- Modify: `tools/test_metronome.py` (beside the test at lines 746-758)

**Interfaces:**
- Consumes: the command `tools/showcase.py due --act` (Task 2).

- [ ] **Step 1: Write the failing test** in `tools/test_metronome.py`, with the same home and `Popen` stand-ins as the
  test of `syncups` beside it:

```python
    def test_the_day_asks_whether_a_showcase_is_owed(self):   # T-930
        ...                                                   # HOME and Popen stood in, as in the test above
        self.assertTrue(m.syncups(m.datetime.date(2027, 1, 18)))
        said = started[0][2]                                  # the shell's one line
        self.assertIn('"$0" tools/showcase.py due --act', said)
        self.assertLess(said.index("tools/showcase.py"), said.index("tools/syncup.py"))
```

- [ ] **Step 2: Run it and see it fail**

Run: `~/.pyenv/shims/python3 tools/test_metronome.py -k showcase`
Expected: FAIL, the line has no `tools/showcase.py`.

- [ ] **Step 3: Add `"$0" tools/showcase.py due --act; ` to `syncups`' line**, straight after
  `tools/tickets.py latent --write; `, so the ticket is open before the day's voices are made. Add `T-930` to the
  comment that names what the line runs.

- [ ] **Step 4: Run the file and see it pass**

Run: `~/.pyenv/shims/python3 tools/test_metronome.py`
Expected: `OK`.

- [ ] **Step 5: Commit**

```bash
git commit -m "T-930: THE METRONOME's first wake of a day asks whether a ShowCase is owed" -- tools/metronome.py tools/test_metronome.py
```

---

### Task 4: The page, and how a ShowCase is made

**Files:**
- Modify: `tools/demopage.py` (`folder` at lines 93-94, `demo`, the `CSS`)
- Modify: `tools/test_showcase.py`
- Modify: `FRM/README.md` (the paragraph "A demo follows every cycle", line 64, and a new section after "A demo page")

**Interfaces:**
- Consumes: `showcase.json` (Task 1).
- Produces: `demopage.also(cy: dict) -> list[dict]`, the file's `also` list or `[]`;
  `demopage.cycles(today: datetime.date | None = None) -> list[dict]`.

- [ ] **Step 1: Write the failing tests**

```python
class Page(unittest.TestCase):
    def test_a_latent_cycle_has_its_folder(self):
        self.assertEqual(demopage.folder({"name": "R3L", "kind": "Latent"}).name, "R3L Latent")
        self.assertEqual(demopage.folder(tk.frm_named("R2C3H")).name, "R2C3H Horizon")

    def test_what_was_also_finished_is_listed(self):
        cy = tk.frm_named("R2C1F")
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(demopage, "FRM", Path(tmp) / "FRM"), mock.patch.object(demopage, "ROOT", Path(tmp)):
            demopage.folder(cy).mkdir(parents=True)
            (demopage.folder(cy) / "showcase.json").write_text(json.dumps({"cycle": "R2C1F", "presented": [], "also": [
                {"ticket": "T-822", "title": "Two dreams <b>", "lane": "game"}, {"ticket": "E-70", "title": "THE MACHINES", "lane": None}]}))
            html = demopage.demo(cy, [], demopage.from_folder)
        self.assertIn("Also finished", html); self.assertIn("Two dreams &lt;b&gt;", html)
        self.assertIn(f'href="{demopage.SITE}T-822"', html); self.assertIn("E-70", html)

    def test_a_cycle_without_the_list_is_as_before(self):
        cy = tk.frm_named("R1C1F")
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(demopage, "FRM", Path(tmp) / "FRM"), mock.patch.object(demopage, "ROOT", Path(tmp)):
            self.assertNotIn("Also finished", demopage.demo(cy, [], demopage.from_folder))

    def test_a_cycle_with_no_folder_hides_none_after_it(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(demopage, "FRM", Path(tmp) / "FRM"), mock.patch.object(demopage, "ROOT", Path(tmp)):
            for name in ("R1C1F", "R2C1F"):                 # R1C2F and R1C3H have none
                demopage.folder(tk.frm_named(name)).mkdir(parents=True)
            self.assertEqual([c["name"] for c in demopage.cycles(datetime.date(2027, 1, 4))], ["R1C1F", "R2C1F"])
```

- [ ] **Step 2: Run them and see them fail**

Run: `~/.pyenv/shims/python3 tools/test_showcase.py -k Page`
Expected: FAIL on the folder's name and on `Also finished`.

- [ ] **Step 3: `demopage.folder(cy)` returns `tk.frm_folder(cy, ROOT)`; implement `also(cy)`; `demo` ends with the list**

One `<section class="also">` after the features, only when `also(cy)` is not empty: the heading `Also finished`
(DRAFT), then its tickets grouped by channel in the list's order, each a link to `SITE + ticket` and its title, every
word escaped with the file's `x`. Tickets with no channel come last under `No channel` (DRAFT).

`cycles()` today stops at the first cycle with no folder, so one such cycle (a LATENT one nothing wrote to) would hide
every ShowCase after it. It becomes `cycles(today=None)`: every cycle from the first to the one running on `today`
whose folder is there, oldest first.

- [ ] **Step 4: Run the tests, then prove the pages there already are untouched**

Run: `~/.pyenv/shims/python3 tools/test_showcase.py` and then `~/.pyenv/shims/python3 tools/demopage.py`
Expected: `OK`; and every line from `demopage.py` ends `current`.

- [ ] **Step 5: Write "Making a ShowCase" into `FRM/README.md`** and bring line 64's paragraph current (a ShowCase's
  ticket opens at each cycle's end, T-930). The section, in the README's own voice, says exactly these steps:

```
1. python3 tools/showcase.py features CYCLE --write      what each channel presents (two at most), and the rest
2. python3 tools/demoaudio.py CYCLE --words T-… E-…      the model's words for the presented ones, by name
3. Read each <ticket>.json against its ticket and its commits, and correct it there.
4. python3 tools/demoaudio.py CYCLE --checked T-… E-…    say which were read
5. python3 tools/demoaudio.py CYCLE --write T-… E-…      record them
6. python3 tools/demopage.py --write                      the page and the index
7. Commit the cycle's folder and FRM/index.html; open the pull request; ask for its review.
```

  and these rules: what step 3 checks (true to the ticket, nothing from `docs/private/`, none of the four secrets,
  no real name, the house's name never spelled as the word it is taken for); that in a worktree `COMPANION` must be set
  to the companion's checkout, since `tools/singsong.py` looks beside the repository; that the maker may present
  another ticket by naming it in steps 2, 4 and 5; and that if the house model or voice cannot be reached the session
  leaves a note on the ticket and stops, and the two-day wake brings its channel back.

- [ ] **Step 6: Commit**

```bash
git commit -m "T-930: a ShowCase's page lists what was also finished; LATENT cycles; how a ShowCase is made" -- tools/demopage.py tools/test_showcase.py FRM/README.md
```

---

### Task 5: The site serves a LATENT cycle's ShowCase (EUDAIMONIA, its own branch and pull request)

**Files:**
- Modify: `eudaimonia/src/frm.ts` (the five places a cycle is spelled: `CYCLE` at line 20, inside `find` at 117, `shown`
  at 135, `folder` at 140, and the check at 146)
- Modify: `eudaimonia/test/frm.test.ts`

`src/resonance.ts` spells cycles the same narrow way; it is RESONANCE's and is left alone here.

**Interfaces:**
- Produces: `/frm/FRM/R3L Latent/demo.html`, its `retro.html` and its `.mp3` files are found, with `cycle: "R3L"`.

- [ ] **Step 1: Write the failing test** in `test/frm.test.ts`. Its `daemons()` helper makes the temporary root; add
  three files to it (`put("FRM/R3L Latent/demo.html", ...)`, `put("FRM/R3L Latent/T-1.mp3", ...)`, and
  `put("FRM/R3L Forward/demo.html", ...)`, a folder whose word is wrong for its name), then:

```ts
test("a LATENT cycle's ShowCase is served", () => {
  const f = new Frm({ root: daemons() });
  const page = f.find("FRM/R3L%20Latent/demo.html");
  assert.deepEqual([page?.kind, page?.page, page?.cycle], ["demo", true, "R3L"]);
  assert.equal(f.find("FRM/R3L%20Latent/T-1.mp3")?.cycle, "R3L");
  assert.equal(f.find("FRM/R3L%20Forward/demo.html"), null);      // a cycle's folder says its own kind
  assert.ok(f.shown().includes("R3L"));
});
```

- [ ] **Step 2: Run it and see it fail**

Run: `cd eudaimonia && PATH=/opt/homebrew/opt/node@22/bin:$PATH node --test test/frm.test.ts`
Expected: FAIL, `find` returns `null` for the LATENT page.

- [ ] **Step 3: One pattern for a cycle's name and folder, used in all four places**

A cycle's name is `R\d{1,3}(?:C\d{1,2}[FH]|L)`, and its folder is that name, a space and `Forward`, `Horizon` or
`Latent` by its last letter. Keep the capture groups `find` reads where they are (`index`, the cycle, the kind), and
refuse a folder whose word does not match its name's letter.

- [ ] **Step 4: Run the site's tests**

Run: `cd eudaimonia && PATH=/opt/homebrew/opt/node@22/bin:$PATH npm test`
Expected: every test passes.

- [ ] **Step 5: Commit on a branch of daemons-eudaimonia and open its pull request**

```bash
git commit -m "T-930: /frm/ serves a LATENT cycle's ShowCase and retro" -- src/frm.ts test/frm.test.ts
```

---

### Task 6: Look at it against the real tracker, changing nothing

- [ ] **Step 1:** Run `~/.pyenv/shims/python3 tools/showcase.py due`. Expected: it names the cycle before the running
  one, the Conductor whose turn it is, and `would open`; or a plain reason why not. It changes nothing.
- [ ] **Step 2:** Run `~/.pyenv/shims/python3 tools/showcase.py features R2C1F` on a machine with the companion
  beside the repository. Expected: at most two tickets a channel, the pictured ones first, and the rest listed. Read
  it: if the choice looks wrong for a real cycle, say so before the pull request.
  (Checked 2027-01-01: on roverbyteseer the house model answers at `127.0.0.1:4000` and the companion is beside the
  repository, which is where `tools/singsong.py` finds the model's key. So a woken session there can make the words.)
- [ ] **Step 3:** Run `~/.pyenv/shims/python3 tools/test_showcase.py`, `tools/test_metronome.py`, `tools/test_frm.py`
  and `tools/check_generators.py` (about three and a half minutes, on a quiet tree). Expected: all pass, and
  `showcase` is named as skipped with its reason.
- [ ] **Step 4:** Open the DAEMONS pull request, its title starting with the Waystep's id, and ask for its review
  (`tickets.py review`). The first real `due --act` is THE METRONOME's, after the merge.
