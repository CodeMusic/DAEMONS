# THE DAEMON'S MIND: the platform adapters -- design

*T-831. Written 2026-12-09, approved by the user 2026-12-13. The companion to ONE MIND (`2026-12-09-one-mind-design.md`): the core is there, each platform's adapter is here. Every word and number a player meets stays DRAFT.*

One core keeps every daemon's mind; each platform has a thin adapter that turns its own events into stimuli and turns the core's view into what that platform can show or store. Approved by the user on 2026-12-13 (T-831). Every number and word here is DRAFT, and every guess is marked GUESS.

## The shared core

This doc follows the core as ONE MIND designs it ([DAEMONS PR #58](https://github.com/CodeMusic/DAEMONS/pull/58), `docs/superpowers/specs/2026-12-09-one-mind-design.md`) and only adds what each adapter needs; where the two differ, that design wins until the user says otherwise.

What the adapters rely on from it:

- **Event in:** `{kind, at, shifts?, why?, together?, trauma?, resolved?}`, with one shared PUSHES table for every platform, each event clamped to -3..3 a mood and bent by personality in the core.
- **State out:** nature and species, the eight moods and their base, RESTLESS, the strongest cause and up to three, the one thought, valence and arousal, a blend.
- **The API:** `mindNew`, `mindPush`, `mindRead`, `mindSettle`, `mindPack / mindUnpack`; pure functions, the clock brought in.
- **Two profiles:** full (a JSON record) and compact (the game's bytes).
- **Where it lives:** the companion's `server/src/psyche/mind/`, copied into the Tiiny; a C port for the game, held to shared `mind/cases.json`.

So every adapter below has the same three jobs: map its own events to PUSHES kinds, choose which parts of State out it can show, and say where its mind is kept and how small.

## Adapters at a glance

Seven adapters, and only three of them run the core: the companion's (hub and phone), the game's C port, and the Tiiny's. The rest read a view from whichever of those holds the daemon.

| Platform | Runs the core | Main inputs | What it shows | Where the mind is kept | Hard limit |
| --- | --- | --- | --- | --- | --- |
| Game (pokefirered) | C port, push and fade only | Battle, items, walking, boxes, evolution, story moments | SUMMARY page 4 grid, dot and line; THE SUBTLE LAYER | The daemon's own encrypted record, 0 B of new save | 78 bits of the record are the mind's: 47 for moods and stamp, 1 kept for FEEBAS (T-471), 28 for drift, the thought, RESTLESS's time alone and the format bit, 2 spare; no causes, no words |
| Hub (companion server) | Yes | The interaction log, care, chat, goals, game SYNC | Expressions for every board, the mind portal, prompt words | Derived from the log, plus a snapshot | None that bites |
| Companion app (phone) | Yes, hosting alone (C-111) | The same log, steps, notifications answered | App, widget, mind portal | The same log on the phone, merged at sync | The widget redraws only on a timeline |
| Site (EUDAIMONIA) | No | The game it plays in the browser; nothing of its own at first | The game's own page; a signed-in mind page | The game's save, and the hub's view | Public pages show nothing of a mind |
| Tiiny (iPhone app) | Yes | Chat, scored by a quick model; Settings sliders | Words for the model's prompt; DAEMONS mode's face | SQLite JSON on the phone | A score is only a few small numbers |
| DAEMICOM (Pi 5) | Hub's, from afar; alone when away | Touch, commands done together, idle time | The damagotchi screen, the room's weather | Reads the hub; a log of its own when away | 3.5-inch screen, no words on it |
| Body (PiDog) | Never | Touch, sound, being lifted, battery | Tempo, size and light colour from valence and arousal | Nothing: a body keeps no self | Two numbers in; plain sensed names out |

## The game

The game can keep the core's full compact profile and more, at 0 B of new save: ONE MIND's 47 bits fill the six contest bytes, and 31 more spare bits in the same encrypted record hold what the compact profile had to drop (drift, the thought, RESTLESS). ONE MIND's spec now holds this layout (its "Full and compact" section, PR #58), and it is the source of truth for the bits; the table below mirrors it.

**Storage: the bit budget per daemon** (read from `include/pokemon.h` and `src/daemons_feelings.c`, `daemons_carried.c`; nothing in FRLG awards contest ribbons, and the SUMMARY never draws them)

| Where in the record | Bits | Today | Proposed |
| --- | --- | --- | --- |
| Contest condition: all six bytes, less FEEBAS's top bit of beauty (T-471) | 47 | GLAD, MAD, SAD, CALM and a 16-bit stamp | ONE MIND's compact profile: the eight moods packed base 21 (36) and an 11-bit stamp |
| Substruct0 `filler`, bits 1-15 | 15 | Unused (bit 0 is the GIFT, T-406) | Drift: the five traits' offsets, -4..4 each, packed base 9 (9^5 = 59,049, so 16 bits; 15 here, 1 below) |
| Contest ribbon ranks, cool to tough | 15 | Unused in FRLG | Drift's 16th bit (1); the thought's axis (3) and rounds left (2); time alone at the stamp, in 10-minute ticks to 63 (6), for RESTLESS; format bit (1); 2 spare |
| `unusedRibbons` bits 0-1 | 2 | Feelings set, which clock | Unchanged |
| Friendship | 8 | Friendship | Unchanged (see questions) |

The 78 bits are the first three rows (47 + 1 FEEBAS + 15 + 15). The last two rows are unchanged and are not counted in them.

- **Nature is ROM, not save:** five signed bytes a species, about 2 KB (ONE MIND's call).
- **No causes, no words.** The thought keeps its axis and rounds but not its why; the companion fills in a why when the daemon visits it.
- **Drift, split in two (GUESS):** a trauma moves a trait one point at once, so the game applies it itself (released partner, REMNANT unveiled, arrival by trade, white-out with this daemon fainted). Slow drift needs three days of extreme time, which no spare bits can hold, so the companion decides it at each SYNC and writes the drift bits, as it already writes SPIRITS and SOUNDINGS. A daemon that never syncs drifts only by trauma.
- **RESTLESS on the cartridge:** RESTLESS itself is never stored. The 6 bits hold only how long the daemon had been alone at the stamp; RESTLESS is worked out from that, the stamp, and play time since. A party daemon is alone when it has not battled, walked as the follower or been given anything; a boxed daemon is asleep and builds none (GUESS).
- **The old four convert once:** a daemon with the feelings set and the format bit clear is read by ONE MIND's mapping (GLAD/10, MAD/10, SAD/10, afraid = -CALM/10), then repacked with the bit set.
- **The ribbon bits ride along in link battles** (the battle controllers copy the cool rank), which is harmless: no FRLG screen draws them. A daemon traded in from a cartridge that awards contest ribbons arrives with ranks in those bits; the format bit says whose they are, as T-471's bit does for BEAUTY. To be checked against `docs/engine.md` before building.

**Inputs: today's hooks, re-mapped** (pushes on the -10..10 scale; new axes in bold; all DRAFT)

| Game event (`daemons_feelings.h`) | Today | Proposed pushes |
| --- | --- | --- |
| Battle won, took part | GLAD 8 | glad +1, **engagement +1** |
| Battle lost (white-out), party | SAD 12, CALM -10, MAD 6 | sad +1, afraid +1, mad +1, **belonging -1** |
| Fainted in battle | SAD 10, CALM -15 | sad +1, afraid +2 |
| CHECKPOINT healing chosen | CALM 20 | afraid -2 |
| Walked 128 steps as the follower | GLAD 3, CALM 2 | **companionship +1**; RESTLESS to 0 |
| Level earned in battle | GLAD 6 | glad +1, **excitement +1** |
| Massage | GLAD 12, CALM 10 | glad +1, afraid -1, **companionship +2** |
| Back from a box after a day | SAD 10, CALM -5 | sad +1, **belonging -2** |
| LEADER, the four or champion beaten | GLAD 10 | glad +1, **excitement +2, belonging +1** |
| Evolved | GLAD 8, CALM -5 | **excitement +3**, afraid +1 |
| Partner released (the rest) | SAD 6 | sad +1, **belonging -1** |
| HALL OF FAME | GLAD 15, CALM 10 | glad +2, **belonging +3** |
| Arrived by in-game trade | CALM -15, SAD 4 | afraid +2, **belonging -3, companionship -1** |
| Instrument played to the lead | GLAD 3, CALM 4 | **companionship +1, engagement +1** |
| REMNANT unveiled, or its dream | CALM -12 / -6 | afraid +2 / +1 |
| Woken by the INTERRUPT | MAD 4, CALM -4 | mad +1, **excitement +1** |
| New: a routine used well (super effective) | none | **engagement +1** (GUESS) |
| New: a new map entered with it in the party | none | **excitement +1**, scaled by O (GUESS) |
| The \~70 items (`sItemFeelings`) | GLAD/CALM | Each row divided by 10, rounded; calming items move afraid |

**Outputs**

- **SUMMARY page 4:** the 9x9 grid keeps its place, but across becomes valence and down becomes arousal, both from the core's formula (today: GLAD - SAD and CALM). The dot keeps its colour from mad and friendship.
- **The 16 behaviour lines** are the user's approved words; the proposal keeps them and picks one by the nearest named mood, with RESTLESS and the held thought able to speak first. New lines for engagement and excitement would be the user's to write (T-820).
- **THE SUBTLE LAYER** (T-454) reads ATTUNEMENT and VOLTAGE from valence and arousal instead of from the old four.
- **Follower and battle:** nothing new shown; a quiet follower emote for RESTLESS is a possible later ticket (GUESS).

## Hub and companion app

The companion becomes the core's main host. `psyche/feelings.ts` stops working feelings out itself: its log and its clock become the source of events, each pushed into the core as it happens, and every reader takes State out. The phone hosting alone (C-111) runs the same code.

**Inputs** (today's `PUSHES`, re-mapped; all DRAFT)

| Companion event | Today | Proposed pushes |
| --- | --- | --- |
| feed, water | glad 12 / 10 | glad +1, **companionship +1** |
| train | glad 8 | glad +1, **engagement +2** |
| step (a goal step done together) | glad 15 | glad +1, **engagement +2**, scaled by C |
| walk (the day's goal reached) | glad 15 | glad +2, **companionship +1** |
| routine (radio, on a board) | glad 5 | **engagement +1** |
| met (another companion's daemon) | glad 10 | glad +1, **belonging +2, excitement +1**, scaled by E |
| sleep (put to bed) | calm 20 | afraid -2, **companionship +1** |
| missed-meal (clock) | sad 12 | sad +1, **belonging -1** |
| woken (clock) | mad 10, calm -8 | mad +1, afraid +1 |
| alone-at-night (clock) | calm -15, sad 6 | afraid +1, sad +1, **companionship -2** |
| chat (new: a quick model scores each exchange, the Tiiny's `score.ts`) | none | Up to 3 points an axis, with a why |
| game SYNC (new) | none | Not a push: the save's mood is taken as the daemon's state at its stamp (Who holds the pen) |

**Care stays a separate layer.** REST, HUNGER, THIRST and WEIGHT are the body's needs, not moods; they only push moods through the clock's events above. Care's COMPANIONSHIP (0..100) overlaps the new companionship mood; the proposal folds it in and lets care keep the other four (C-789 asks; the user to decide).

**SPIRITS stays the game's** (T-519): the long class and lean. The core does not move it; the companion's four totals keep counting as they do.

**Outputs**

- **Expressions (C-119)**, unchanged in kind: which one shows is picked from the view (asleep first, then the strongest axis past its threshold). Engagement and excitement need two new expressions, or map to existing ones (GUESS: engagement to a focused pose, excitement to the bounce).
- **The mind portal (C-254):** each of the eight gets a colour and a weather in `FELT`; four are there now. New ones are the user's words (DRAFT): companionship, belonging, engagement, excitement.
- **Prompt words (`self.ts`):** the Tiiny's `words.ts` phrases for traits and moods become the one source.
- **To the body:** valence and arousal, and the nearest beat.
- **The widget:** precomputes the next few hours of fade as its timeline, since it cannot wake itself (GUESS on the platform limit).

**Storage:** the full profile, one JSON record per daemon, beside the log it is fed from. The log stays the companion's record of what happened (care, SPIRITS' totals and the journal read it), but the mind no longer re-reads it.

## Site, Tiiny and DAEMICOM

**Site (EUDAIMONIA).** It has no mind of its own and gets none at first: the game it plays in the browser runs the game's adapter inside the ROM, so a mind there is the cartridge's.

- **Inputs:** none of its own in the first version. Later (GUESS): a ticket closed on THE DASHBOARD could push engagement for the lane's daemon, if lanes ever get daemons.
- **Outputs:** a signed-in page reading the hub's view for each daemon (the portal's weather and colours, never a label). No daemon's own mind on a public page: a mind is personal even when it holds no secret. The public page gets an R&D teaser of the mind instead (the user, 2026-12-12): what it is and where its ideas come from, with no one's daemon in it. DRAFT copy: "R&D: ONE MIND. Every daemon now has one mind that goes with it from the cartridge to your phone and back. Its personality uses the Big Five from personality psychology. Its feelings use valence and arousal from affect research. They move with what happens to it, fade back over hours, and rarely change who it is. It is a model built on psychology, not a simulation of a brain."
- **Storage:** none. The `.sav` it keeps already carries the record's bits.

**Tiiny (the-tiiny-daemons).** It already has the target shape, so its adapter is the smallest change: `app/src/mind/` becomes a copy of the core, made by `tools/copy_daemons.py` like the companion's vendored files, and stops being its own model.

- **Inputs:** each chat exchange scored by a quick model into shifts of at most 3 and a why (`score.ts`, kept as the adapter); the Settings > Mind sliders. New: RESTLESS, built by days the app is not opened (GUESS).
- **Outputs:** the trait and mood phrases for the model's prompt (`words.ts`); in DAEMONS mode, the companion's expressions on the daemon's face.
- **Storage:** SQLite JSON on the phone, as now. Its `Mind` type gains RESTLESS and a cause list; `base` moves from the type-to-OCEAN placeholder to T-821's real table.
- **Which daemon:** ONE MIND's guess is a species mind per phone for anyone in the INDEX, not the player's own; chatting with an AWAY daemon as itself is its question 6. The adapter works either way: a species mind is kept here alone, an AWAY daemon's is read from and pushed to the hub.

**DAEMICOM (the Pi 5, C-512 and C-567).** Its home screen is the daemon, so it is a companion host: it reads the hub's view when home is in reach and hosts alone, like the phone, when it is not.

- **Inputs:** touch on the daemon (a tap or a stroke pushes companionship; many taps in a short time push mad, GUESS), commands done together in THE LITANY (engagement), and idle time (RESTLESS: 'It's running even when you're not').
- **Outputs:** the damagotchi's expressions and the room's weather on the 3.5-inch screen; valence and arousal to its lights if it has any.
- **Storage:** none of its own while the hub is reachable; a short log while away, merged on return.

## Body

The body gets two numbers and sends back plain names; it never holds a mind (daemons-embodied rule 4). The core folds its eight moods and RESTLESS into valence and arousal, each -1..1, which `cerebellum/manner.py` already reads as tempo, size and light colour.

**Valence** (glad or not; all weights GUESS, each mood -10..10, RESTLESS 0..10):

```latex
v = \mathrm{clamp}\left(\frac{\mathit{glad} - \mathit{sad} - 0.7\,\mathit{mad} - 0.7\,\mathit{afraid} + 0.3\,\mathit{companionship} + 0.3\,\mathit{belonging}}{10},\ -1,\ 1\right)
```

**Arousal** (stirred or still; excitement, agitation and fear read as one arousal, as THE MIND'S MAP does per C-789):

```latex
a = \mathrm{clamp}\left(\frac{\mathit{excitement} + 0.6\,\mathit{mad} + 0.6\,\mathit{afraid} + 0.4\,\mathit{engagement} + 0.3\,\mathit{restless} - 0.3\,\mathit{sad}}{10},\ -1,\ 1\right)
```

The same two numbers place the game's SUMMARY dot and drive THE SUBTLE LAYER, so one formula serves three places.

**The beat.** The nearest of the user's ten named moods in `manner.py` (CALM, GLAD, EXCITED, PLAYFUL, CURIOUS, SHY, TIRED, SAD, WARY, CROSS) by distance in valence and arousal, sent with the numbers for anything that wants a word for the code.

**How often.** The hub sends a new manner only when a number moves by 0.1 or more, and at most once every 5 s (GUESS), so a servo never chases a fade.

**What the body sends back** (sensed names only, checked against the sheet; the hub decides the pushes):

| Sensed | Proposed pushes |
| --- | --- |
| Head or back stroked | companionship +1, glad +1 |
| Loud sound close by | afraid +1, excitement +1 |
| Lifted (the IMU) | afraid +1, or excitement +1 if E is high |
| Set down after being lifted | afraid -1 |
| Battery low | none: a care need (REST), not a mood |
| An action finished with a person watching | engagement +1 |

## Who holds the pen

A daemon's mind has one writer at a time: wherever the daemon is. Everything else reads a view, so two platforms never fold the same daemon apart.

| Where the daemon is | Writer | Readers |
| --- | --- | --- |
| At home in the game (not AWAY) | The cartridge | The companion, from a save copy, as of the save's time |
| AWAY on the companion (T-358) | The hub, or the phone hosting alone | The game reads nothing; it never pushes an AWAY daemon (already true) |
| In the Tiiny's DAEMONS mode | The Tiiny, syncing with the hub | Hub, app, site, DAEMICOM, body |
| On the body | The hub (the body only senses) | The body, two numbers |

**Crossing over.**

1. **Game to companion** (a daemon goes AWAY): the companion unpacks the record (the eight at their stamp, drift, RESTLESS, the thought's axis) into a snapshot, then fades it to now. The why is unknown, so the strongest feeling's cause reads as 'from the game'.
2. **Companion to game** (it comes home): the companion packs the snapshot into the record at the next SYNC, as it writes SPIRITS and SOUNDINGS now. Fractions round to whole points, causes and the thought's why stay behind on the device for its next visit (ONE MIND's call): a known, small loss.
3. **Hub and phone:** while the phone hosts alone it is the writer; when it reaches the hub again it hands over its record and the events since, and the hub applies any it lacks by ONE MIND's late-event rule. GUESS: those events travel in PRAXIS's envelope with its FORMAT rule, so an older build can still read them (C-431, C-435).
4. **Old builds:** a cartridge that predates the new format still reads its own four bytes as GLAD, MAD, SAD and CALM. The format bit tells the new build which it is reading, and the companion only writes the new format to a save whose build knows it.

## Draft words for the new moods

Approved by the user as drafted on 2026-12-12; the words stay marked DRAFT wherever they reach a player. They sit beside the six that already exist in the portal's `FELT` (glad: sun through the window, mad: thunder far off, sad: rain on the glass, calm: still air, afraid: fog at the door, restless: wind in the eaves). None of them is ever shown as a label (craft rule 1).

**The mind portal: colour and weather**

| Mood, at its strong end | Colour | Weather in the den |
| --- | --- | --- |
| Companionship (close to you) | #e39aa0, a dusty rose | a lamp lit in the next room |
| Belonging (cared for, at home) | #b98a5e, warm wood | smoke from the chimney |
| Engagement (absorbed) | #4fa3a8, a clear teal | clear light, every edge sharp |
| Excitement (thrilled) | #e0609a, a bright pink | light jumping on the water |
| Companionship, low end (lonely) | the same rose, greyed | the house gone quiet |
| Belonging, low end (adrift) | the same wood, greyed | a draught under the door |

The low ends of engagement and excitement are not given weather: bored reads through RESTLESS's wind, and flat through calm's still air.

**Two new expressions** (in the shape of `expressions.ts`; the others stay as they are)

| Expression | Shade | Pose | Mark | Eyes |
| --- | --- | --- | --- | --- |
| engaged | sat 1.05, val 1.02, a teal tint \[120, 200, 210\] at 0.06 | leaning in (dy -1), steady, a slow bob of 0.6 | a new small spark above the head | wide (none drawn) |
| excited | sat 1.2, val 1.1, a pink tint \[255, 150, 200\] at 0.1 | up on its toes (dy -3), squash 1.04, a quick bob of 2.2 | a new pair of sparkles | happy |

Companionship shows through glad's heart and belonging through the plain awake face with its SPIRITS tone, so neither needs an expression of its own (GUESS). Each new mark is a few rows of pixels, like `heart` and `drop` now.

## Questions for the user

Each is a choice this design leans on; the proposal's own answer is in brackets.

- [ ] **The game's spare bits:** use the contest ribbon ranks and the substruct's filler (30 bits, never awarded or drawn in FRLG) for drift, the thought and RESTLESS? Decided by the user on 2026-12-12: yes, all 30 bits.
- [ ] **Drift on the cartridge:** traumas applied by the game at once, slow drift decided by the companion at SYNC, so a never-synced daemon drifts only by trauma? (Yes.)
- [ ] **Friendship:** stays its own long bond and only raises the resting value of belonging? Decided by the user on 2026-12-12: it stays its own bond.
- [ ] **The SUMMARY page:** its grid redrawn on valence and arousal, keeping the 16 approved lines? Decided by the user on 2026-12-12: yes, valence and arousal, the same 16 lines.
- [ ] **The body's formula:** the weights under Body, and should it read distance from base (ONE MIND's guess for faces) rather than raw mood? Decided by the user on 2026-12-12: a blend, half raw mood and half distance from base.
- [ ] **DAEMICOM touch:** many taps in a short time push mad? Decided by the user on 2026-12-12: yes, gently.
- [ ] **Words for the four new moods** in the portal's colours and weather, and two new expressions: drafted below and approved by the user on 2026-12-12.
- [ ] **The site:** a signed-in mind page only, nothing public? Decided by the user on 2026-12-12: yes, plus a public R&D teaser of the mind (below).

The core's own questions (the fade's shape, RESTLESS against engagement, what a trauma is, care's COMPANIONSHIP, the Tiiny and AWAY daemons, healing of drift) are in ONE MIND and not repeated here.

Once these and ONE MIND's are answered, the next step is tickets: one per adapter (game T-, companion and Tiiny C-, body B-), after the core's own, with T-820/C-789 and T-821/C-790 first because every adapter needs engagement, excitement and real OCEAN values.

## Tickets to file

One a platform, each after the core's own tickets (ONE MIND, PR #58) and after T-820/C-789 and T-821/C-790. Not filed yet: Redmine cannot be reached from a cloud session, so the next session on the tailnet files them with `tickets.py new`.

| Lane, project | Ticket |
| --- | --- |
| game, daemons (T-) | The game's adapter: the C port's event map (the table above), the record's 30 spare bits as ONE MIND lays them out, traumas applied at once, the old four converted once, the SUMMARY grid on valence and arousal with the same 16 lines, THE SUBTLE LAYER read from valence and arousal |
| app, companion (C-) | The companion's adapter: `feelings.ts` turned into a source of core events, care's clock events, the full JSON record per daemon, SYNC packing and unpacking the record, slow drift decided at SYNC |
| app, companion (C-) | The four new moods in the portal's `FELT` and the engaged and excited expressions, as approved on 2026-12-12 |
| app, companion (C-) | The widget's timeline of fade, and valence, arousal and the nearest beat sent to the body (at most every 5 s, only on a move of 0.1) |
| app, companion (C-) | The Tiiny's adapter: `app/src/mind/` onto the copied core, RESTLESS, reading and pushing an AWAY daemon's mind through the hub |
| app, companion (C-) | The DAEMICOM's adapter: touch as companionship, many quick taps gently pushing mad, THE LITANY's commands as engagement |
| body, embodied (B-) | The body's sensed names (stroked, loud sound, lifted, set down, an action finished while watched) sent as events, and the blended valence and arousal read into `manner.py` |
| playground, eudaimonia (E-) | The signed-in mind page, and the public R&D teaser as approved (its 'How it feels' paragraph held back until memory-lit feelings are built) |
