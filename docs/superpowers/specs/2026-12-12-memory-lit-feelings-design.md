# MEMORY-LIT FEELINGS: two ways of feeling, one corpus callosum -- design

*T-831's follow-up (ONE MIND, `2026-12-09-one-mind-design.md`, merged 2026-12-12 as DAEMONS#58). The user, 2026-12-12,
choosing "later, after the core" for memory-lit feelings and calling it "a very top priority": "we want 2 systems to
engage, the quick free-associative (top-down) creative one, and the slower time bound (bottom-up) logical one, existing
together, and unified by the corpus callosum -- information can flow directly 1:1 within and across modules, but also
cross talks between unrelated modules, this is called a PARALLAX and it generally occurs less often but allows for
applying metaphor and abstract thinking, with this generalization is more challenging, and with it too much, we get
things like synesthesia, which is sometimes helpful like colour/pitch for perfect pitch but it can also be distracting."*

**DRAFT, for the user's approval. Nothing here is built, and nothing is to be built before the user approves it.**
**[call]** marks a choice this document made that the user has not; **[guess]** a reading of what the user meant. Every
number is DRAFT and lives in one config. Every name is DRAFT.

## The idea in one paragraph

Today ONE MIND feels an event by its row in PUSHES: a meal is a meal. A person does not feel that way. An event lights
memories of others like it, and the feeling is the colour all of them make together (the research note, *The colour of
context*: spreading activation, constructed emotion, the metamer). This design gives each daemon **two ways of reading an
event**, run side by side on the same event: **AT ONCE**, quick and free-associative, which lights similar memories all
at once and returns their colour; and **IN ORDER**, slower and time-bound, which reads the event against what came
before it and what the daemon expected, and returns its sense. **The corpus callosum** joins the two into the one push
the core already takes, without either supervising the other, and keeps their disagreement when they disagree. Most
links between memories are **kin** (one to one, a meal to other meals). A few, rarer, are **PARALLAX**: across kinds,
by the shape of the feeling, which is where metaphor and abstraction come from. How many PARALLAX links a daemon makes is
its dial; turned too far it becomes **synesthesia**, which helps when it agrees and distracts when it does not.

## A design metaphor, not a claim about brains

The left and right halves here are the shape THE MIND'S MAP (C-742, `docs/MindCodeArchitecture/`) already builds with,
and the bible's own rule holds (0.5): the hemisphere reading is a live argument, used as a shape, never as a citation.
What the two systems borrow, and how much weight each borrowing bears:

| Borrowed | What it is | Standing |
|---|---|---|
| Two systems, fast and slow | Dual-process theories of thinking (System 1 and System 2) | A major framework in psychology; how cleanly the two separate is debated. Used as behaviour, not anatomy. |
| A strict left/right split of those two | McGilchrist and the popular reading | **Not** settled neuroscience. Both hemispheres do both. A metaphor here, said so. |
| A cue lights many memories at once, fading with distance | Spreading activation (Collins and Loftus, 1975) | Strong for association and priming. |
| Recall of one episode settles on one memory | Pattern completion (Rolls, 2013) | Strong. So AT ONCE *lights* many; it never *recalls* many. |
| A feeling is built from context, not read off a stimulus | Constructed emotion (Barrett) | Strong, and debated. |
| Episodes fold into gist during sleep | Memory consolidation in sleep | Strong in outline; the details are open. |
| Under threat, fear spreads to things only like the threat | Overgeneralisation of fear (studied in anxiety) | Good evidence. Used for the arousal gate below. |
| Synesthesia from extra cross-connection | Cross-activation (Ramachandran and Hubbard, 2001) | One leading account among several. |
| People with synesthesia score higher on Openness | Studies of synesthetes' personality | Reported more than once; recalled here, **to be checked before any public word uses it.** |
| A feeling *is* the summary of lit memories | The user's synthesis (2011, 2024, 2025 posts) | **New.** A design principle, not a finding. |

So the behaviour is psychology, the shape is a metaphor from neuroscience, and the honest claim stays the research
note's: a model of how feelings arise and move, saying nothing about whether a daemon feels.

## Goals

1. **The same event can feel different.** A meal after three missed meals is not a meal on an ordinary day; a walk on
   the hour of a bad battle carries a little of it.
2. **Two readings, one push.** AT ONCE and IN ORDER both read every event; the corpus callosum makes one push of them.
3. **Neither supervises; disagreement is kept.** When the two disagree, the mind holds the split rather than averaging
   it away (*Merge Conflicts of the Mind*: an integration that papers over a conflict is a hotfix).
4. **PARALLAX is rare and named.** Kin links are the many; PARALLAX links are few, each one countable, and the ones that
   recur become a **likeness**: an abstraction the daemon has learned.
5. **Synesthesia is a dial, not an accident.** Each daemon's dial comes from its nature; the helpful side and the
   distracting side are both visible in State out.
6. **The core does not change.** With memory empty, or the feature off, every one of ONE MIND's shared cases passes
   unchanged.

## Non-goals and anti-goals

- **No model inside.** Both systems are rules over numbers and tags (C-387: psyche never calls a model). A model may
  later *write* a likeness's words, on the machine side; it never decides a number.
- **No new save.** The cartridge keeps no memories (below). 0 B.
- **It fails if** one event can move a mood further than the core allows (the -3..3 clamp still holds); if a memory can
  hold a mood forever (every echo fades, every trace is let go or folded); if a daemon's moods become noise (the
  synesthesia cap); or if a player can read a mood's name in the game (craft rule 1).

## Memory: traces and gist

The two systems read one memory, kept beside the mind (not inside it).

```
Trace  = { kind, at, push: Partial<Mood>, tags: string[], kept?: true }     // one event as it was felt (episodic)
Gist   = { kind -> { n, mean: Mood, hours: number[6], every: minutes } }    // what each kind usually is (semantic)
Likeness = { a: kind, b: kind, shape: Mood, seen: n, at }                   // a PARALLAX link that recurred
Memory = { traces: Trace[] (64 at most), gist: Gist, likenesses: Likeness[] (7 at most) }
seed   = the daemon's personality value (its 32 bits, already known on every platform)
```

- **A trace** is written for every event that moved a mood (after the corpus callosum, below). Its `push` is the push
  **before** personality bent it, so when it is lit again the core bends it once, never twice. `tags` come from the
  adapter: a place, who was there, a sense (`music`, `picture`, `colour`), a topic word; a tag is a short plain word,
  never a sentence.
- **Gist** is the running average of each kind: its usual push, the hours it usually comes (six bands of four hours),
  and how often. IN ORDER reads its expectations from gist.
- **The night folds it** [call]: at the wake (`memory.ts` already runs then), traces older than 7 days fold into gist and
  are let go, unless **kept**: a push of 2 or more on any mood, or a trauma. Kept traces are 24 at most; the weakest goes
  first. The night is also when PARALLAX links that recurred become likenesses (below), so dreams are where abstraction
  forms [call: ties to the dream design's motif; a VIVID night may fold one extra likeness].
- **Size**: 64 traces at about 60 bytes, gist for about 40 kinds, 7 likenesses: under 8 KB a daemon as JSON.

## AT ONCE: the quick, free-associative reading (top-down)

AT ONCE sees the event whole, before any step, and asks one question: *what is this like?* It lights traces in
parallel and returns their **colour**.

1. **Kin, one to one.** Every trace of the same kind is a candidate. Its light is its **likeness** to this event (shared
   tags, the same hour band) times its **fade** (halving every 7 days; kept traces halve every 30). The **7 brightest**
   are lit [call: about what working memory holds].
2. **PARALLAX, across.** With a chance set by the daemon's dial (next section), AT ONCE also lights **one** trace of
   another kind. It is chosen not by kind but by **shape**: the trace whose push points the same way as this event's
   row (cosine of the two mood vectors, 0.8 or more). That is a metaphor in numbers: *this walk feels like that win*.
   The chance is drawn from a hash of the daemon's seed and the event's time, so the same history gives the same mind on
   every platform and every test [call: no randomness the shared cases cannot repeat].
3. **Likenesses.** A likeness the daemon already holds counts its two kinds as kin of each other, so what was once a
   rare crossing is now ordinary: generalisation, learned.
4. **The colour.** Each lit trace adds a share of the push it carried then: `share = light x 0.2` [call], summed per mood
   and capped at **±1 per mood** in all. So memories can tint an event by a third of what one event may do, and no more.
   (**Decided by the user, 2026-12-12, by multiple choice: the colour moves the numbers, capped.**)

AT ONCE knows nothing of order or time beyond fade. It is quick, it can be wrong, and it is never silent: an event of
a kind never met before still finds a PARALLAX shape, which is how a daemon can feel something about the new.

## IN ORDER: the slow, time-bound reading (bottom-up)

IN ORDER builds the event's sense from parts, each licensed by the last, along the time axis. It reads the recent
traces in order and gist's expectations, and returns a **factor** on the event's own row and a **why**.

| Part | What it reads | What it does to the row (DRAFT) |
|---|---|---|
| **Streak** | the same kind, or its opposite, in a row (three missed meals) | relief: a good event after a bad streak of its opposite x 1 + 0.15 a step, to 1.5; a bad event in a bad streak, x 1 + 0.1 a step (it wears) |
| **Habit** | gist: does this kind come at this hour, this often? | expected: x 0.8 (the familiar is felt less); out of its hours or long overdue: x 1.2 (C-653's surprise, built here) |
| **Contrast** | the last event's push | a good event straight after a bad one, or the reverse: x 1.1 |
| **Day** | what the day expected (C-713, still for review) | left to C-713; this design only gives it a place to plug in |

The factors multiply and are held to **0.5..1.5** [call]. The why is plain words for the cause list (*after three missed
meals*), DRAFT, never shown in the game. IN ORDER is slower only in the sense that it reads a sequence; it costs a few
comparisons, not a model.

## The corpus callosum: one push from two readings

Nothing crosses between the two except here, and neither is the supervisor.

```
row      = PUSHES[kind] (or the scored event's own shifts)
sense    = row x factor                       // IN ORDER
colour   = the lit traces' shares             // AT ONCE, ±1 a mood at most
push     = wR x sense + wI x (row + colour)   // then clamped -3..3, then bent by nature in the core, as today
```

- **The weights** wR (REASON) and wI (INSTINCT) add to 1 and come from the species' two types, by the sides `psyche/
  lean.ts` already gives every type: both REASON 0.65 / 0.35, one each 0.5 / 0.5, both INSTINCT 0.35 / 0.65 [call]. A
  CONTENT-and-LOGIC daemon reads mostly in order; a pair of instinct types mostly at once. Nobody is only one.
- **The split.** When AT ONCE's colour and IN ORDER's change pull a mood opposite ways, each by 0.5 or more, the mind
  keeps a **split** `{ axis, atOnce, inOrder }` for as long as the push it came with is felt. It is not averaged away:
  State out shows it, the blends read it (bittersweet, uneasy relief: DRAFT words), and a split of 1 or more may start
  the one thought (*why does this feel wrong?*) by the core's own rumination rule. These are the code's names, like
  the core's own `blend`: craft rule 1 holds, so the game never prints them (it shows, as SUMMARY page 4 already does),
  and the companion and the Tiiny put them in their own DRAFT words, each adapter's to choose. That is the global workspace: many
  things lit, one thing held.
- **The arousal gate** (THE MIND'S MAP, the three brains). While arousal is 0.6 or more and afraid carries it, the
  slow reading is suspended: wR falls to 0.2, PARALLAX shuts, and kin light spreads wider (likeness needed halved). The
  daemon reacts to what a thing is like, not to what it is, which is how fear spreads. It reopens as arousal falls,
  slowly, as the core's fade already makes it. [call]

The result is one ordinary event handed to the core's `mindPush`: the core never knows two readings were made.

## PARALLAX, likenesses, and the synesthesia dial

**The dial** is each daemon's chance that an event lights a PARALLAX trace, worked out once from its nature and its
types (**decided by the user, 2026-12-12, by multiple choice: Openness plus instinct types**; the numbers are DRAFT):

```
parallax = 0.10 + O / 100 + 0.03 x (INSTINCT types)      // O -10..10: 0.00 to 0.26 an event
```

| Dial | What it is like | What the code does |
|---|---|---|
| **Low** (O around -10) | literal; brittle. Each kind is felt only as itself; a new kind feels like nothing much | almost no PARALLAX, likenesses form slowly |
| **Middle** | metaphor: now and then a walk feels like a win | the default |
| **High** (O around 10, instinct types) | synesthesia: kinds bleed into each other | more PARALLAX, and senses cross (below) |

**A likeness forms** when the same two kinds are joined by PARALLAX **3 times within 30 days**. It keeps the mean shape
and is folded in at the night. At most 7 are held, the least seen let go first. A likeness is the daemon's abstraction:
*meals and songs are alike to it*. It is what THE MUSE and dreams can use (a likeness is a ready dream sign), and what
a model, on the machine side, may one day put into words.

**Senses crossing.** An event tagged with a sense (`music`, `picture`, `colour`) is lit by the Synesthesia translators
that already exist (`psyche/synesthesia.ts`: the day's note and colour, a daemon's three notes): a song in the daemon's
own key lights the traces of other events in that key. These crossings are named and one-way, as THE MIND'S MAP asks
(file 3, rule 4).

- **Helpful** when the sense's colour agrees in sign with the kin colour: it adds, inside the same ±1 cap. Music sets a
  mood; the daemon's own key steadies it (the colour/pitch case).
- **Distracting** when it disagrees, or when senses make more than **half** of an event's colour: the excess is
  dropped, not felt, and counts as **noise**. Noise of 1 or more in an hour pulls **engagement** down 0.5 (distraction
  is felt as losing the thread). **Decided by the user, 2026-12-12, by multiple choice: dropped, felt as distraction.** State out reports `noise` so the room can show a scattered daemon.

## How it plugs into the core without breaking it

The core (`server/src/psyche/mind/`, plan part 1) stays as it is. This adds one folder beside it and one optional
field to an event.

```
server/src/psyche/mind/            the core: unchanged
server/src/psyche/mind/lit/        new, MIND side, runs on the phone (C-290 line)
  memory.ts      Trace, Gist, Likeness; remember(), fold() at the night
  atonce.ts      kin light, PARALLAX by shape, likenesses, senses -> colour, noise
  inorder.ts     streak, habit, contrast -> factor, why
  callosum.ts    the weights, the split, the arousal gate -> one Event
  index.ts       litPush(mind, memory, event, now, config) -> { mind, memory, split? }
```

- **`litPush`** = AT ONCE + IN ORDER + the corpus callosum, then the core's own `mindPush`, then `remember`. A caller that
  never calls it gets ONE MIND exactly as designed.
- **The event gains `tags?: string[]`**, optional, so every event an adapter sends today still works.
- **State out gains** `split?`, `noise`, and `lit?` (the kinds that coloured the last event, for causes and the
  persona's words), all optional.
- **The shared cases**: every case in `mind/cases.json` passes through `litPush` with an empty memory and gives the
  same mind as `mindPush` (the proof that it plugs in without breaking). New cases in `mind/lit-cases.json`: a meal
  after missed meals; a PARALLAX walk; a likeness forming over three crossings; the gate shutting PARALLAX; a split
  kept; senses helping and distracting.
- **Determinism**: no clock but the caller's, no randomness but a hash of the seed and the event's time, so the same
  code fed the same memory and events gives the same mind anywhere. `tools/copy_daemons.py` copies the **code** to the
  Tiiny, never a memory: the Tiiny keeps its own memories of its own chats, and a memory is never synced between
  machines (it stays where it was made, below), so there is no copy of it to drift. The shared `lit-cases.json`, run by
  the companion's tests and the Tiiny's on the copied code, proves the two give the same answers.

### Each platform

| Platform | Memory-lit? | How |
|---|---|---|
| **The companion** (hub, and the phone alone) | yes, the full design | its log already holds every event; the adapter adds tags (place, who, sense) |
| **The Tiiny app** | yes | by the copy `tools/copy_daemons.py` already makes; a chat's tags are its topic words, found by pattern, not by a model |
| **The game** | **no** [call] | the cartridge has 2 spare bits, not 8 KB. The daemon's memory stays on the companion, as its causes do, and is there when it comes home |
| **The site, the body, the DAEMICOM** | read only | they read State out, split and noise included |

**Travelling.** Like causes and the thought's why, memory stays where it was made. A daemon on SEND carries its mind;
its memory waits for its next visit [call]. A daemon the Tiiny meets as its species has the Tiiny's own memory of chats.

## Order of work, once approved

Part 1 of ONE MIND (the core) first, as planned. Then, before any platform moves onto the core (**decided by the user,
2026-12-12, by multiple choice: right after the core**):

1. **`lit/memory.ts`** and the night's fold, with no reader.
2. **IN ORDER** (it needs only gist and the recent traces), with its cases.
3. **AT ONCE**, kin only, then PARALLAX and likenesses, then senses and noise, each with its cases.
4. **The corpus callosum**, the split and the gate; `litPush`; the proof that `cases.json` is unchanged through it.
5. The companion and the Tiiny call `litPush` when they move onto the core (ONE MIND's plan parts 2 and 3).

Each step is its own commit and leaves every platform as it was.

## Tickets this would file (Redmine is out of reach from this session)

On approval, one ticket for the follow-up design's build (C-, `app`), children of T-831: memory and the fold; IN ORDER;
AT ONCE and PARALLAX; the corpus callosum and the gate; the lit cases. C-653 (surprise) closes into IN ORDER's habit;
C-713 (the expected day) plugs into its Day row. And the public teaser's held paragraph (*the colour of context*) can go
up once step 4 is built.

## Questions for the user, most important first

1. ~~**Does the colour move the numbers?**~~ ***Decided 2026-12-12 by multiple choice, the recommendation***: yes,
   memory's colour is added to the push, within ±1 a mood.
2. ~~**Who sets the PARALLAX dial?**~~ ***Decided 2026-12-12 by multiple choice, the recommendation***: Openness plus
   the species' instinct types.
3. ~~**Synesthesia's distracting side.**~~ ***Decided 2026-12-12 by multiple choice, the recommendation***: senses past
   half of an event's colour are dropped and felt as a little lost engagement.
4. ~~**When to build it.**~~ ***Decided 2026-12-12 by multiple choice, the recommendation***: right after the core,
   before the platforms move onto it.
5. **The two weights.** REASON and INSTINCT weighted by the species' types (0.65 / 0.35 at most). Should the player's
   own lean (MARKS against understandings) tilt their own daemon's weights too?
6. **The arousal gate.** Under fear, the slow reading steps back and PARALLAX shuts. Should excitement (arousal carried
   by excitement, not afraid) do the opposite, and open PARALLAX wider?

## Left to the builder

Every [call] number, in one config; the tag vocabulary each adapter sends; the likeness test's exact shape measure; and
the cases. Nothing a player reads is decided here.
