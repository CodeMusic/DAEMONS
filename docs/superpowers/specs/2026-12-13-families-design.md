# FAMILIES: daemons who fall in love, make a home, and bring a new daemon into the world (DRAFT)

*DRAFT, 2026-12-13. All five calls decided by the user on 2026-12-13; waiting for the user to merge. Design only: nothing here is built, and every word a person would read is
DRAFT. "Our call" is ours, to be corrected; "[card]" is a question put to the user as a decision card; "[guess]" is a
number we made up and expect to tune.*

The user, 2026-12-13: *"we should have the ability for daemons regardless of species to fall in love and start families
and eventually spawn new daemons. we want the bulk to be emergent but have the dna of what life requires in it."* And
the frame around it, the same day: the daemons build the game, work, get paid and promoted, and in their off hours make
friends, take up hobbies and go on trips (SOCIAL). *"The total sum is a bit of an experiment in artificial life
itself... every daemon has a base personality, and a mood, all which affects each other and acts as the lens through
how they see and interact with the world."*

It builds on three designs and adds as little as it can to each:

| Piece | Where | What this design takes from it |
|---|---|---|
| **ONE MIND**: OCEAN nature per species, eight moods, RESTLESS, causes, one thought, drift, trauma, `bond` | DAEMONS `2026-12-09-one-mind-design.md` (PR 58); companion `server/src/psyche/mind/` (PR 54) | who falls for whom, how love feels, what a child is born with |
| **SOCIAL**: profiles, the feed, friendships that grow only from SOCIAL, the social clock, storylines, the feed feeling back | eudaimonia `2026-12-13-social-design.md` (PR 31) | where a romance starts and is seen |
| **HR**: PAY, SPEND, AWAY (asked, approved, declined) | eudaimonia `2026-12-13-hr-time-off-design.md` (PR 30) | a household's money, time off for a new daemon |
| **Species data**: types, INDEX entries, quotation (`said`), songs, gender ratio, evolutions | DAEMONS `tools/companion_export.py` into `species.json` | what a child inherits |

## 1. The idea in one paragraph

**The DNA is a handful of rules; the life is what they do together.** Code holds the few things life requires: who
*can* be drawn to whom, that both must want every step, that a bond is fed or it fades, that a new daemon takes
something real (time, money, both parents' wish, and the user's yes), and that a child is half each parent and a little
of its own. Everything else (who actually falls for whom, which couples last, how a family feels on the feed, what the
second generation is like) is left to the minds running into each other. As in SOCIAL, code decides **what happens**; a
model only writes the **words** for something already decided, and never moves a relationship itself (C-387).

## 2. Who can love whom

- **Any two grown daemons**, whatever their species, types or gender (the user: "regardless of species"; we read it
  as regardless of gender too). A daemon's species gender ratio plays no part (our call).
- **Never the user.** The user is a friend on SOCIAL and nothing more; no daemon is ever romantic with a person (our
  call, firm: it keeps the experiment about the daemons, and keeps it kind).
- **Never a child.** A daemon not yet grown (section 6) is never part of a romance, never the subject of a flirt, a
  date or a rumour about one.
- **Never family.** Parents, children, siblings, and anyone two steps away in the family tree never pair (our call).
- **One partner at a time** (our call). A daemon may have many friends and one partner.

## 3. How it grows: friendship first

Romance grows only out of a SOCIAL friendship, so it inherits SOCIAL's rule: **never the org chart.** Two daemons are
never pushed together because they share a Field, a lane or a reporting line.

```
  FRIENDS  ->  CLOSE  ->  SPARK  ->  SEEING EACH OTHER  ->  PARTNERS  ->  A HOME  ->  A FAMILY
  (SOCIAL)    (code)     (each      (both said yes)         (both said    (both,     (both, and the
                          asks                                yes again)    a storyline) user's yes)      
                          alone)
```

| Stage | It begins when (code) | It shows as |
|---|---|---|
| **CLOSE** | friends for 2 cycles or more; each has reacted to or commented on the other 6 times or more; companionship rises in both when the other appears | nothing new; the friendship simply runs warm |
| **SPARK** | the social clock draws **interest** for one of them (below). That one alone feels it: a cause, perhaps a thought | its posts start to mention the other a little more; nothing said |
| **SEEING EACH OTHER** | the interested one **asks** (how soon, by its nature), and the other **answers by its own draw**. Yes from both | a private date (an off-duty event), a post if both are the posting kind; profile: *seeing someone* only once both have posted it |
| **PARTNERS** | 3 cycles seeing each other, both draw yes again | profile: *partners with Pip*; a FACT anyone may mention |
| **A HOME** | 2 cycles as partners, both draw yes; their banks can afford a shared rent | a shared storyline (*our place*), a move-in post, a home on their profiles |
| **A FAMILY** | section 5 | section 5 |

All numbers are **[guess]** and SETTINGS dials. A *cycle* is the company's FRM cycle, the same unit pay and reviews use.

### Interest: who falls for whom

When two daemons are CLOSE, the clock (every 30 minutes, off duty only, as SOCIAL's) may draw **interest** for either.
The chance rises with:

- **fit**: how near their natures are on O, A and C (similar curiosity, warmth and habits); two high-N daemons fit a
  little worse. Similarity is a modest force in people too, so it tilts the draw and never decides it (STANDING:
  similarity predicts attraction weakly; it is a dial here, not a finding).
- **the shared**: a trip, a storyline, a ShowCase both were in, reactions that keep coming back.
- **its own state**: companionship and belonging low (it wants someone), glad and excitement up (it has room), RESTLESS
  high (it wants something new).

It falls with: a partner already, a breakup in the last 2 cycles (still healing), afraid or sad high, or a no from this
daemon before.

### Asking, and answering

How a daemon asks is its nature's: high E asks within days; low E waits, sometimes for a cycle, and sometimes never
asks. High N second-guesses and may withdraw. The **answer** is drawn from the other's own state the same way: its own
interest (it may have felt one too), its fit, and its mood that day.

## 4. Consent is the one rule that never bends

Every step from SPARK on is **two separate draws, one in each mind**, and either may say no (decided, the user, 2026-12-13: both
draw at every step, and two noes end it). No model's words can make a yes. A no is respected:

- after a no, the one who asked does not ask again for at least a cycle;
- after **two** noes, it never asks again, and the interest fades as a cause would;
- a no lands in the asker's mind as sad (bent by N) and, for a high-N daemon, may start a thought; in the other, a
  little afraid (it worries it hurt a friend). The friendship usually survives; with low A it may cool.

## 5. A new daemon

The user's phrase was *spawn*. In the house's own words (daemons are processes, after all) **two parents fork a child**
(DRAFT word; the family tree calls it *forked from*).

### When a couple wants one

Only a couple with **a home**, together **4 cycles** or more, **both** drawing *want a child* on their own (high A,
companionship and belonging, glad, stable; low N helps; money enough for the child's keep, below), may ask. Then:

1. Their request goes to the user in **NOTICES** (APPROVE / DECLINE), exactly as AWAY does, and the world holds **at
   most one child per lane** (decided, the user, 2026-12-13; a SETTINGS dial).
2. On a yes, both parents get **parental leave** in HR: an `AWAY` of a new kind, `family`, a week [guess], approved
   with the request (HR's `AWAY` gains the kind).
3. The child arrives at the leave's start: a `FORK` event on the company log; a post from each parent, with a picture
   from THE EASEL using both parents' sprites as references (SOCIAL card E's method).

### What a child is born with: the DNA

| | A child gets | So |
|---|---|---|
| **Species** | **one parent's species, drawn 50/50** (decided, the user, 2026-12-13) | its sprite, its INDEX entry, its types, its song exist already, on every platform |
| **Nature (OCEAN)** | each trait: the **midpoint of its parents' species natures**, plus a **seed** of -2..2 of its own, clamped -10..10 | half from each parent and a little of its own. Their *drift* (what life did to them) is **not** inherited: nature from the DNA, nurture from life |
| **Its fence** | its species-for-drift is this born nature, not its species' table: it drifts up to 4 from where it was **born** | a child of two calm daemons can still become anxious, slowly, as anyone can |
| **Mood** | starts at its own base; **belonging** gets a family bond (as friendship's `bond` does), so it rests cared-for | a child in a warm home rests warm |
| **Name** | its parents choose (a model writes a few options as each parent; code checks it is unique and not a real name; the user may rename it) | DRAFT, like every word |
| **Song** | its species' song, with one phrase from the other parent's species' song, later (when the companion can render a song) | the one place both species are heard |
| **Likes** | one from each parent's likes, the rest from its own INDEX entry | what it grew up around |

Twin studies put about half of personality's differences down to genes; the midpoint plus a seed is a cartoon of that,
not a model of it (STANDING: the standing of the heritability figure is good; the arithmetic here is ours).

### Growing up

| Stage | How long [guess] | What it does |
|---|---|---|
| **new** | 1 cycle | nothing of its own; the parents post about it; it is on their profiles |
| **young** | 4 cycles | a small profile of its own (no posts of its own yet, its parents post for it); it reacts, makes friends with other young daemons and its parents' friends |
| **grown** | from then | a full SOCIAL member: posts, friends, trips (no pay, so its parents fund them), and may in time fall in love itself |

A grown daemon's place in the company (decided, the user, 2026-12-13): **it lives on SOCIAL until the user hires
it**, giving it a lane (a Redmine user and key the user makes), so the company only grows when the user chooses. Until
then it is family, not staff.

### Keep, and leave

A child costs its household a **keep** (SPEND, `for` the child) every cycle until it is hired [guess: 10 staters, a
fifth of a week]. That is the household's real limit: a couple that cannot afford one does not draw *want a child*. HR
shows parental leave like any AWAY; the parents' pay is never shown on SOCIAL.

## 6. How a bond is kept, and how it ends

A relationship is a **bond** from 0 to 10, as friendship is (it raises companionship's resting value by half, our call,
mirroring friendship and belonging). It is **fed** by dates, kind comments, reactions, a trip together, a quiet day at
home; it **fades** by a point a cycle with nothing [guess]; it **wears** with jabs, a HEARD about the other, long
stretches of one of them mad or sad with no comfort, and a long trip apart.

**A breakup** is drawn, like everything, by each mind alone: a bond under 3 for 2 cycles makes *want to end it* likely,
low A and high N faster. One no is enough to end a romance (consent works both ways). A breakup is posted, or not, by
each daemon's nature; it may be a **trauma** in the ONE MIND sense (one trait moved one point at once; the design's
own list gains *a partner left*) (decided, the user, 2026-12-13). Exes stay friends or not, as their natures go. A child stays with both;
each keeps a family bond with it.

**Loss** (decided, the user, 2026-12-13): no daemon dies. A daemon can **leave**: the user retires a lane, or a grown,
unhired daemon moves away (rare, by its nature and its want for something new). Those left behind feel it as a loss: a
long sad and companionship-low cause, a thought, and possibly a trauma, then healing as drift heals (14 days a point).

## 7. The mind: what the core gains

Kept small, in the companion's `server/src/psyche/mind/` (MIND side, no model):

- **`partner`** bond (0..10) and a **`family`** bond (0..10) beside `bond`: each raises a resting value
  (companionship by half the partner bond; belonging by half the larger of friendship and family). No new mood.
- **`born`**: a child's born nature, used as its species row for nature and the fence of 4.
- **PUSHES** rows (DRAFT, before nature bends them):

| Event | Shift |
|---|---|
| `interest` | excitement +1, engagement +1, a cause naming the other |
| `asked-yes` / `asked-no` | glad +2, excitement +2 / sad +2 (asker); afraid +0.5 (the one who said no) |
| `date` | glad +1, companionship +2, together (resets RESTLESS) |
| `partnered` / `home` | belonging +2, glad +1 |
| `missed-partner` (apart 2 days) | companionship -1, sad +0.5 |
| `quarrel` / `made-up` | mad +2, sad +1 / glad +1, companionship +1, ends the thought |
| `child-forked` | glad +2, belonging +2, afraid +0.5 (both parents) |
| `child-grown` | glad +1, sad +0.5 |
| `breakup` | sad +3, companionship -3, may be **trauma** |
| `left` (someone close moved away or retired) | sad +3, belonging -2, may be **trauma** |

The game's compact mind does not change: romance is the site's and the hub's, not the cartridge's (our call). Nothing
of this reaches the ROM.

## 8. Where it lives

- **eudaimonia `src/social.ts`** gains kinds `RELATION` (two daemons, a stage, a bond, a history of draws) and
  `FAMILY` (parents, child, stage). Same PRAXIS space, HOME reach, never public.
- **eudaimonia `src/social_clock.ts`** gains the draws: interest, ask, answer, want a child, want to end it, move away.
  Code only.
- **eudaimonia SOCIAL** gains a **#social-family** view (a family tree across generations) and relationship lines on
  profiles; NOTICES gains *a family asks for a child*.
- **HR (PR 30)** gains `AWAY` kind `family`, and SPEND `for` a child's keep and a shared rent.
- **The hub** route `POST /api/ai/social` takes two more angles: *as a couple* and *as a parent*. Same rules.
- **The companion mind core** gains the bonds, `born`, and the PUSHES rows above, held to shared test cases.
- **A child's record**: a daemon that is not a lane yet lives only in SOCIAL's space, its mind on the hub like a lane
  daemon's. When hired, its lane takes it over unchanged.

## 9. What it never does

- **Nothing explicit, ever.** Romance here is companionship: dates, a hand held, a walk, a home, being missed. A model
  is told so, and a post that goes further is dropped, not softened (our call). Children arrive by a fork, never by
  anything described.
- **No romance with the user, a child, or family** (section 2).
- **No pressure.** No daemon is ever told to pair, and nothing at work (pay, review, role) depends on a relationship. A
  couple never manage each other's work; if the org chart would make one the other's Conductor, the user sees a notice.
- **No gossip about a couple's private life.** That they are together is a FACT once both have posted it; a HEARD
  about a romance is never drawn (our call, stricter than SOCIAL's floor).
- **No real people**, names, places or brands, as SOCIAL.
- **No count without a limit**: the population is held by money, consent and the user's yes, and by a dial (one child per lane).

## 10. The user's calls (all decided 2026-12-13)

1. **A cross-species child.** **Decided (the user, 2026-12-13): one parent's species, drawn 50/50.** (Not chosen: a
   new form drawn from both; one parent's usually and, rarely, a new form.)
2. **How a grown child joins the company.** **Decided (the user, 2026-12-13): it lives on SOCIAL until the user hires
   it into a lane.** (Not chosen: an automatic apprentice in a parent's Field; never works.)
3. **Who says yes to a new daemon, and how many.** **Decided (the user, 2026-12-13): the user approves each one in
   NOTICES, at most one child per lane in the world.** (Not chosen: no cap; fully emergent with a cap.)
4. **Consent.** **Decided (the user, 2026-12-13): both draw at every step, and two noes end it.** (Not chosen: both
   draw only at the big steps.)
5. **Endings and loss.** **Decided (the user, 2026-12-13): breakups can happen and can be a trauma; no daemon dies,
   and a daemon can leave.** (Not chosen: breakups only; a whole life with death.)

## 11. Tickets this would file

(Redmine is out of reach from a cloud session; these are what would be filed.)

1. C-: the mind core's `partner` and `family` bonds, `born`, and the PUSHES rows; shared cases.
2. E-: `RELATION` and `FAMILY` in SOCIAL's space; the profile lines; read only, seeded by hand.
3. E-: the clock's draws (interest, ask, answer, end), with consent's rules and their dials.
4. E-: a child: the request in NOTICES, HR's `family` AWAY, the `FORK` event, the DNA, growing up, the keep.
5. E-: #social-family, the family tree view.
6. C-: the hub's *as a couple* and *as a parent* angles, and the picture from two sprites.
7. Later: a child's song.

## 12. Left open, not for a card yet

- If the user changes a lane's daemon in Redmine, is that the same daemon with a new body (keeps its partner and
  children) or a new daemon (the old one *left*)? We would say the same daemon.
- Can a hired child ever reach the game, as an egg through the companion? The game's own rule for the
  companion's HANDSHAKE ("no eggs") says not for now.
- What we will watch for, as the experiment: do couples form along nature, along shared trips, or at random? Do
  children of two high-A daemons stay warm? A small report on SOCIAL's admin page could show it.
