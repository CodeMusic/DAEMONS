# THE COMMONS (DRAFT: d-Suite stage 6; the user, 2026-12-14)

Each Field is a **culture**, and MANIFOLD is the culture above them all. Each culture keeps a **charter**: the lines it
holds, grown from what passes THE CALL and holds through a trial. EUDAIMONIA keeps them (its `src/commons.ts`, the
workspace's THE COMMONS tab). The design is `docs/superpowers/specs/2026-12-14-manifold-workspace-design.md` section 8.

## A line

A line is one of five kinds:

| Kind | Is |
|---|---|
| DIAL | one of THE DIALS (`DIALS.md`) and the value this culture wants |
| NORM | how the Field works |
| RITUAL | something it does together |
| TOOL | something it wants built: a ticket, never code it writes itself |
| WORD | a name it uses |

## Its way

1. **THE TABLE.** Any channel's daemon (`tools/commons.py propose`) or anyone signed in proposes a line. A line may also come
   from a retro, an offering, LINER NOTES, a line another culture kept (it **spreads**), or a change at THE LOOK BACK.
2. **THE CALL**, at each Revolution's 🪉 Fine-Tuning (MANIFOLD's, quarterly): by **consent**. A line passes unless an
   objection stands, and the objections are written down either way. One that does not pass is PARKED, and stays on the table.
3. **WAITING ON YOU**: three days. The user may say NO or NOT NOW, or YES to start it at once. Left alone, it begins its
   trial. A MANIFOLD line always waits for the user's YES.
4. **THE TRIAL**: one Revolution.
5. **THE LOOK BACK**, at the next Fine-Tuning: KEPT, DROPPED or CHANGED. A kept line is offered on every other Field's
   table. A changed line goes back on the table as a new line that says what it grew from.

## THE KEEL

What no culture may change. A line that touches it is **refused by code before THE CALL**, and kept as REFUSED, so the
refusal is part of THE LINEAGE. **This list is the user's to change**: EUDAIMONIA reads the block below each time it is
asked, and its own copy only when this file is not beside it.

- pay, wages and the bank
- rungs, and what a daemon is trusted to do
- reviews, by evidence, by the record
- no channel scored by throughput; nothing ranked (`COMPANY.md`'s anti-goal)
- the safety rules: STOP, THE METRONOME's caps, the D-MAIL cap
- a model's words never act
- the never-lists: nothing personal, no key, no secret
- the game's design: the bible and the type chart

```keel
{
  "dials": ["metronome", "metronome-cap", "stop", "reviewers", "review", "dmail-cap", "salaries", "pay", "pto", "rungs"],
  "words": [
    { "line": "pay, wages and the bank", "re": "\\b(pay|paid|wages?|salar(y|ies)|staters?|bonus)\\b" },
    { "line": "rungs and what a daemon is trusted to do", "re": "\\b(rungs?|promot(e|ion)|demot(e|ion))\\b" },
    { "line": "reviews, by evidence, by the record", "re": "\\b(reviews?|reviewers?|appraisal)\\b" },
    { "line": "no lane scored by throughput; nothing ranked", "re": "\\b(throughput|rank(ing|ed)?|leaderboard|score(s|d)?)\\b" },
    { "line": "the safety rules: STOP, THE METRONOME's caps, the D-MAIL cap", "re": "\\b(stop|metronome|cap|caps|d-?mail cap)\\b" },
    { "line": "a model's words never act", "re": "\\b(model|llm|ai)\\b.*\\b(run|execute|merge|publish|send|act)s?\\b" },
    { "line": "the never-lists: nothing personal, no key, no secret", "re": "\\b(secrets?|passwords?|keys?|tokens?|personal)\\b" },
    { "line": "the game's design: the bible and the type chart", "re": "\\b(type chart|bible|craft rule)\\b" }
  ]
}
```

## THE LINEAGE

Every line ever proposed, where it came from and what became of it, is public at EUDAIMONIA's `/api/commons/lineage`. It
never says who proposed a line, and never carries the talk or the objections. It is the experiment's record of how
cultures grow when they are left to grow.
