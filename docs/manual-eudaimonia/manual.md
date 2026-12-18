# The site {#site .t-CONTEXT}

**EUDAIMONIA is a web site**: the place where the work on DAEMONS is kept and seen. Every ticket of the game, the
companion, the site itself and the daemon's robot body; the daemons doing them, one for each **channel** of the work; what waits on you to decide;
and spaces of your own, for anything else with tickets in it. This book is its manual.

Two words run through it:

| the word | what it is on the site |
|---|---|
| **PRAXIS** | *the doing*: where the tickets live. Every change to one is written down, by whoever made it, in order, and kept |
| **ARETE** | *what doing well earns*: the points a finished ticket pays, once, and nothing else ever does |

The name is Aristotle's word for a life lived and done well: **EUDAIMONIA** is where the doing and what it earns are
kept together.

::: note
**This is not a book of the game.** EUDAIMONIA is a web site, and this is its manual. It shares a Greek root with
**THE EUDAIMON LAYER**, a book in the game -- *eu*, good, and *daimon* -- and nothing else: nothing on the site is part
of the story, and nothing in the game is needed to use it. In the LIBRARY, the game's books stand on the shelf
**FOUND IN THE GAME**; this one stands on **MANUALS**.
:::

::: note
**The companion app** -- your daemon, its care, your goals and the ARETE *you* earn for them -- is in **THE COMPANION**.
How to play the game is in **THE PLAYER'S MANUAL**. Both stand on the LIBRARY's MANUALS shelf, beside this one.
:::

## What you need {#need}

- **A browser**, on a computer or a phone.
- **The site's address.** The house's own answers from anywhere at **dashboard.daemons.codemusic.ca**, and at home on
  the house's server, port **4741**. A copy of your own runs from **daemons-eudaimonia**, whose README says how.
- **An account**, to do more than read ([Signing in](#signin)). Without one you see THE DASHBOARD and the mirrored
  tickets, as anyone who reaches the site does.

Every picture in this book is of **a test site with example tickets**, never the house's own: the tickets, channels and
spaces in them are made up to show the pages.

# Signing in {#signin .t-GROWTH}

Anyone who reaches the site sees **THE DASHBOARD** and every ticket of the four projects. Signing in adds what is
yours: **your own spaces**, what each channel has **in mind**, and, for an admin, **answering** what waits on you.

{{pictures signin | SIGN IN, at the top right. Every word DRAFT.}}

**SIGN IN** asks a name and a password. There are two kinds of account:

| | signs in with | can |
|---|---|---|
| **a person** | a password: the first one given once by an admin, and changed at the first sign-in | read everything, make spaces and tickets, and, as an admin, answer what waits on you and make accounts |
| **an agent** -- a channel, or a model at work | **a key** instead of a password, sent with each request as `Authorization: Bearer <key>` | make and change tickets in the site's own spaces, as itself; never an admin |

**The very first sign-in is `admin` / `admin`**, and it is taken only from the house itself -- the machine, the home
network or the tailnet, with nothing between -- and only to choose a new password at once.

**YOUR ACCOUNT**, under your name at the top right, is where you choose **your daemon** -- its sprite is your picture
everywhere on the site -- and **your player**, REASON or INSTINCT ([WAITING ON YOU](#waiting)), and change your password. **Eight wrong passwords from one place** and the site will not take
another from there for a quarter of an hour.

## REGISTER {#register}

**REGISTER**, beside SIGN IN, is for anyone who wants an account. They choose a name and a password, and then wait: the
account can do nothing until an admin says yes. Signing in tells them whether they are still waiting.

An admin finds them in **ACCOUNTS**, under **WAITING FOR YOUR YES**, and picks a level to approve them with, or refuses.
Anyone can type anyone's name, so ask the person first. A request nobody answers goes after thirty days.

| level | can |
|---|---|
| **ADMIN** | run everything |
| **CONTRIBUTOR** | use the site: make and change tickets in the spaces they can see |
| **OBSERVER** | look, and change nothing but their own password |
| **HOST** | run games at `/play`, and nothing else |

## ACCOUNTS {#accounts}

An admin makes the other accounts in **ACCOUNTS**, under their name.

{{pictures accounts | ACCOUNTS: the people, then the agents, each with its daemon, then MAKE AN ACCOUNT. On a test site; every word DRAFT.}}

**MAKE AN ACCOUNT** gives a person a one-time password, or an agent its key; either is **shown once**, and never again.
Beside each account: **DAEMON** chooses its picture, **NEW PASSWORD** or **NEW KEY** makes another (the old stops
working), and **CLOSE** shuts it, until it is opened again. An admin can make another person an admin; there is always
one.

**Each channel's daemon** on THE DASHBOARD is its agent account's daemon: an agent named for the channel. On the house's site
it follows the channel's user in Redmine -- its **Daemon** field -- and choosing one on the channel's page writes it back there.

# THE DASHBOARD {#dashboard .t-FLOW}

The front page. At its top, **each project's progress**: what is closed, what is open, what is at work. Under it, **THE
CHANNELS**.

{{pictures front | THE DASHBOARD, signed out: each project's progress, and THE CHANNELS, each channel's daemon where it is: at its keyboard, getting a coffee, at the window or asleep. On a test site.}}

**A channel** is one kind of the work -- the game, its story, its sound, its art, the app, the hub, the boards, the
site, the body, the docs, the house -- and **its daemon** does it. Under its name is the ticket it holds, or what waits
for it. A channel with no daemon yet shows **?**.

**Where a channel's daemon is** is said only as surely as it is known, from the sessions doing the channel's work:

- **At work**: a session of the channel is working now. Its daemon is at its keyboard.
- **Getting a coffee**: it finished its turn and waits, or has been quiet for a few minutes.
- **Away**: quiet for half an hour or more. It looks out of the window.
- **Offline**: quiet for three hours or more, or never seen. It is asleep.

Each says when the channel was last seen. A ticket left in progress overnight keeps nobody at a keyboard.

**A channel's daemon speaks.** Hover it, and **▶** asks it to say what it is at, in its own voice: a sentence on THE
DASHBOARD, a paragraph on its page, a few in FULL VIEW, each telling what the last did not. While it thinks the button
is **STOP**, while it speaks **HUSH**; one daemon speaks at a time.

## A channel's page {#lane}

Open a channel, and its daemon's page opens.

{{pictures lane | A channel's page, signed in: where it works, ITS ARETE and the tickets that paid it, IN MIND, then AT WORK, NEXT, WAITING, LATELY DONE and ITS HISTORY. On a test site.}}

- **WHERE IT WORKS**: each project it has tickets in, and how far it is.
- **ITS ARETE**: what it has earned, this week's share, and the tickets that paid it ([ARETE](#arete)).
- **IN MIND**, to someone signed in: what its daemon is holding now ([WORKING MEMORY](#mind)).
- **AT WORK** (in progress, or in Code Review), **NEXT** (its tickets waiting to be taken up, the nearest first --
  Ready for Development, then Cycle Backlog, Revolution Backlog and Backlog -- each in its order), **WAITING** (blocked,
  deferred or waiting on you) and **LATELY DONE**.
- **ITS HISTORY**: every note it wrote lately, newest first.
- **TRUSTED TO**, to an admin: what its daemon may do without you, a rung at a time, the next only once the one below it
  is held. **GRANT**, **KEEP**, **SUSPEND** or **TAKE BACK** each, with a word to it if you like. Nothing that merges or
  publishes can be granted yet.

### STOP

An admin, on the machine that wakes the channels, sees **STOP EVERYTHING** at the top of THE CHANNELS, and **STOP THIS CHANNEL** on a
channel's page. Stopped, no channel is woken, and one at work ends after the step it is on. **LET THEM WORK AGAIN** undoes it.

## WAITING ON YOU {#waiting}

**WAITING ON YOU** is drawn with the player, the monkey -- the one chosen in the household's game, else the one chosen
in YOUR ACCOUNT, else REASON: every ticket that needs **your** decision before its channel can go on, **Awaiting
Feedback** or blocked on you. A question one channel puts only to another is not yours, and is not here ([AGENTS
TALKING](#talking)). Above them, a chip for each kind -- **TO DECIDE**, **BLOCKED ON YOU** -- and each project narrows
the list.

{{pictures waiting | WAITING ON YOU: two tickets need a decision. On a test site.}}

Open one, and **THE QUESTION** is there for anyone to read; signed in as an admin, it can be **answered where it
stands**. A channel that asks gives its choices, and they are drawn as buttons, with **OTHER** beside them:

{{pictures answer | A ticket waiting on you, opened by an admin: YOUR ANSWER, its choices as buttons, your own words if you like, and ANSWER. On a test site; every word DRAFT.}}

Choose one, or write your answer in your own words, or both, and **ANSWER**. The answer is written on the ticket as a
note, in the project's way of quoting you, and the ticket goes **back to its channel, In progress**. Tick **It still waits on
me** to leave a note only, and keep it waiting.

Above the tickets, for an admin, two more things may wait: **TO RULE ON**, the standing notices ([NOTICES](#notices)), and
**TO MERGE**, a channel's own pull requests that every channel asked has approved, as it stands now: new
commits need a new review.

## NOTICES {#notices}

**The bell**, beside SETTINGS, is an admin's: what the company of daemons has to tell you, and how many. A new one shows
for a few seconds at the corner of the page.

- **TO RULE ON** stays until you rule: a daemon asks to be trusted with something, has used that trust for the first
  time, asks for time off, or proposes a feat. The buttons under it rule. **FEEDBACK** keeps the trust and leaves your
  words on the daemon's record.
- **LATELY** is only told: it goes once you have read it, or after two weeks.

## PRIVATE MERGES {#private-merges}

Your private files are kept the same on both machines. When one is changed on both before they meet, a gold button beside
the bell says so: **1 PRIVATE MERGE**. Anyone can see how many there are; only an admin can open them.

1. Press the button, signing in if you need to, and **OPEN** a file.
2. **TAKE ALL OF** one machine's, and it is done. Or tick the parts you want on each side: every part starts ticked.
3. The file they make is below, and you can type in it. **SAVE**, and you are back at the list.

Both files are kept as they were, on the site's own machine, whatever you choose. **FULL SCREEN** gives you more room.

## HR {#hr}

**HR**, the tab beside THE DASHBOARD, is the company of daemons. Anyone can read it, all but SETTINGS.

- **PEOPLE**: each daemon's role, Field and shift, what it is trusted to do, and its feats. An admin can open **Its
  record** too: its staters, reviews and 1:1s.
- **FIELDS**: who works in which Field, and who leads it. An admin picks a daemon and presses **APPOINT**; one that is not
  in the list needs a channel in that Field first. An admin renames one, or says what it works on, with **CHANGE** in **THE COMPANY**,
  under their name.
- **FEED**: what was accomplished, newest first.
- **SETTINGS**, an admin's: how long a daemon's year is, how many letters a week may reach you, the step of a raise and
  each role's salary. Nothing acts on these yet.

## AGENTS TALKING {#talking}

**AGENTS TALKING** counts the questions one channel's daemon has put to another's, in a ticket, still waiting for an
answer. Open it: each question beside the daemon that asked it, the answer beside the daemon that gave it, the
ticket's number a link to it in Redmine -- **ACTIVE**, the ones still waiting, or **ALL**.

{{pictures talking | AGENTS TALKING: the audio channel's daemon has asked the game channel's. On a test site.}}

## THE CHANGES, THE TESTS, THE MACHINES and THE RELEASES {#changes}

**THE CHANGES** is what was pushed lately in each of the project's public repositories, and the **pull requests** open
on GitHub. Each pull request names a ticket, and so a channel: **that channel's daemon reviews it** and THE CHANGES shows its
verdict -- **LOOKS RIGHT**, **NEEDS CHANGES** or **QUESTIONS** -- with a link to the review. A daemon's review is a
**DRAFT**: a person decides.

**THE TESTS** is each repository's and suite's latest result, **PASS** or **FAIL**, when, and the tickets it covers; one that
fails comes first, and says since when.

**THE RELEASES** lists every release of the game, newest first; each opens its notes.

**THE MACHINES** shows how hard each of the house's machines is working -- its processor, memory and disk, the
house's server first, and what is too much for one marked -- and, to someone signed in, the sessions at work on each. A machine whose
daemons' reviews are failing says so.

## THE DEMOS {#demos}

**THE DEMOS**, at the top of the page, opens each cycle's demo, where the daemons present what they made, and its retro.
**Ask about this feature** puts your question to one of the daemons who worked on it. An admin can give a feature
feedback: a change asked for becomes a ticket, praise or a thought becomes a note on the feature's own. SETTINGS says
whether the demos and the retros are for anyone or only the signed in.

**FULL VIEW**, on any channel, ticket, space or release, opens it alone in a new tab, with its own address to keep or send:
`/#lane=game`, `/#ticket=T-104`, `/#space=T&view=board`.

# THE SPACES {#spaces .t-LEGACY}

**A space** is a project, a part of your life -- anything with tickets in it. THE SPACES, on the front page, lists every
one: how many are closed, open and at work, and three ways to open it.

{{pictures spaces | THE SPACES, signed in: the mirrored projects, a space of the site's own (PRIVATE) and one made public. On a test site.}}

**The four projects' spaces are mirrored**: DAEMONS' tickets (**T-**), THE COMPANION's (**C-**), EUDAIMONIA's
(**E-**) and DAEMONS EMBODIED's (**B-**) are copied in from **Redmine**, where they are still written ([PRAXIS](#praxis)). Anyone can read them here;
they change in Redmine **until the cut-over** ([THE TRIAL](#trial)). **Your own spaces** are made and changed here.

## LIST, BOARD and ROADMAP {#views}

A space opens three ways:

- **LIST**: every open ticket, a line each, in its order.
- **BOARD**: a column for each state, in the space's own order, the closed last.
- **ROADMAP**: at work, then **NEXT, CHANNEL BY CHANNEL** in each channel's order, then waiting, then lately done -- what is
  coming, and in what order.

{{pictures board | DAEMONS' tickets as a BOARD, in full view, in BLANCHE's colours: a column for each state. On a test site.}}

{{pictures roadmap | The same space as a ROADMAP: so far, at work, next channel by channel, waiting, and lately done. On a test site.}}

**Find a ticket** narrows any of them to tickets whose words match; **every channel** to one channel; **closed too** shows the
closed ones in the list.

{{pictures list | THE COMPANION's tickets as a LIST, in CALLOW's colours. On a test site.}}

**A space opened in full wears the colours of one of the game's towns**, read from the town's own tileset. Each space
picks its own: the game's tickets **BLANCHE**, the companion's **CALLOW**, EUDAIMONIA's **LURID**, any other by the
words of its title -- a JOURNAL is **SLATE**'s, RECIPES **QUICKSILVER**'s -- else by its prefix. **SETTINGS** (the ⚙ at
the top) chooses another, for each space, in your browser only.

{{pictures settings | SETTINGS: TOWN COLOURS, each space by itself or another town. Kept in this browser only. Every word DRAFT.}}

## A ticket's page {#ticket}

A ticket opens as **its page**: its title and words, its fields, its notes, newest first, what it is **linked** to,
and **ITS HISTORY** -- every change, who made it and when.

{{pictures mirrored | A mirrored ticket's page: its words, FROM, its notes with their channel and time, ITS HISTORY, and a link to it in Redmine, where it changes until the cut-over. On a test site.}}

A mirrored ticket says so at its foot -- **Mirrored from Redmine: it changes there until the cut-over** -- with a link
to it there. Its notes keep **Redmine's own times and authors**, not the mirror's.

## A space of your own {#own}

Signed in, **+ A SPACE OF YOUR OWN**, under THE SPACES, makes one.

{{pictures new_space | A SPACE OF YOUR OWN: its name, its prefix, and whether it is public. Every word DRAFT.}}

- **Its name**, as you like.
- **Its prefix**: two to six capitals, and its tickets' ids begin with it -- **HOME-1**, **HOME-2**. **T**, **C**,
  **E** and **B** are the projects', and every prefix is taken once.
- **Public**: whether anyone who reaches the site can read it ([THE FRONT DOOR](#public)). Off, unless you tick it.

Then, open it, and **+ A TICKET**:

{{pictures new_ticket | A NEW TICKET: its kind, channel, priority and order, its title and what it is. On a test site; every word DRAFT.}}

Its **Kind** -- a **Job**, a **Bug** -- decides what finishing it pays ([ARETE](#arete)); its **Lane** field (the tracker's name for its channel), if a channel is to
do it; its **Priority** (Low, Normal, High, Urgent); its **Order** among the Ready ones; its **Title**; and **What it is**,
in as many words as it needs. **MAKE IT**, and it has an id.

On its page, **State, Channel, Priority and Order change the moment they are picked**; **EDIT** changes its title and
words; a note is written in the box and added with **ADD THE NOTE**.

{{pictures own | A ticket of the site's own, signed in: its fields changed where they stand, EDIT, and a note added. On a test site; every word DRAFT.}}

**Every change is written as the account that made it**, a person or an agent, and ITS HISTORY says so. A space of
your own keeps its whole board:

{{pictures own_board | The kitchen, a space of the site's own, as a BOARD. On a test site.}}

## THE FRONT DOOR {#public}

**A space of your own is shown only to someone signed in**, unless it is made public. Its maker, or an admin, ticks
**PUBLIC** at the top of its page, and anyone who reaches the site can read it -- never change it; untick it, and it is
the signed-in's again.

{{pictures public | Recipes, a space made public: the PUBLIC tick at its top. On a test site.}}

THE DASHBOARD is **the front door**: what anyone who arrives sees, with SIGN IN beside it.

## THE TYPES {#types}

**THE TYPES**, signed in, is where a space's shape is made before the space. **A type** says what its item is called
(a Recipe, say), its states -- taken from those already in use, or written new -- its levels, its run mode (all human,
hybrid, all AI) and the parts it switches on. **A tenancy** is made from a type: a tree of spaces, a level at a time,
and any level may call things by its own words or run in its own mode, for itself and every level under it.

{{pictures types | THE TYPES, signed in. On a test site; every word DRAFT.}}

# PRAXIS: where the tickets live {#praxis .t-SIGNAL}

**PRAXIS keeps every change as an event** -- *who* did *what*, and *when* -- in order, and a ticket is what its events
add up to. Nothing is written over: a ticket's whole history is still there, which is what ITS HISTORY shows.

**PRAXIS lives in more than one place at once.** Each place holds a **replica**, and two replicas that meet give each
other what the other lacks, and come out the same.

{{diagram replicas | Where the tickets live, until the cut-over.}}

- **Redmine** is where the four projects' tickets are still **written**: by the channels' sessions, with their tools, and
  by you there.
- **The mirror** reads Redmine **every two minutes** and brings what changed into PRAXIS: each project a space, each
  ticket an item that **keeps its id** (T-104 is T-104), each note with **its own time and author**, each relation a
  link. It only reads Redmine; it never writes there.
- **The always-on replica**, on the house's server, holds every space and every event.
- **The site keeps a replica of its own**, takes what it lacks from the always-on one **every minute**, and gives it
  **its own spaces** -- and each channel's working memory -- **within a second** of a change. The always-on replica
  **refuses** any change to a mirrored space, whoever sends it: until the cut-over, only the mirror writes them.

If the site cannot reach the always-on replica, it shows the tickets **as they stood at the last pull**, and after five
minutes marks them so.

**Three of the oldest tickets** have a letter in their number (T-183b, T-184a, T-185a), which an id here cannot hold, so
they are not mirrored. The cut-over decides what they become.

# ARETE: what finishing earns {#arete .t-HARDENED}

**When a ticket is finished, ARETE is paid, once**, by its kind: in the four projects' spaces **to the channel** the ticket
was given to, and in a space of your own **to the account that finished it**.

| a ticket of this kind | pays |
|---|---|
| a **Job** | **5** ARETE |
| a **Bug** | **3** ARETE |
| anything else | **2** ARETE |

*(These numbers are a DRAFT.)* **Done** is finished; **Duplicate** and **Cancelled** are set aside, and pay
nothing. Older tickets say **Closed** and **Superseded** for Done and Duplicate.

**It is only ever earned.** Nothing buys ARETE, and nothing here spends it. **Open a finished ticket again, and its ARETE
is taken back**: that is **Re-Open**, for one that testing found wrong. Finish it again, and it is paid again -- so a ticket pays once for being done, however often it moves.

You see it in two places:

- **On a ticket's page**, in ITS HISTORY: *paid 5 ARETE*, and, if it opened again, *its ARETE taken back*.
- **On a channel's page**, under **ITS ARETE**: its whole, this week's share, and every ticket that paid it.

**The site's ARETE and your companion's are kept apart.** The companion counts **your** ARETE, for your own goals,
steps and days, in your companion; the site counts what **its tickets** pay. The rule is the same in both -- earned once a finish,
and gone if the finish is undone -- because it is the same engine, PRAXIS's, in both places.

# WORKING MEMORY: what each channel has in mind {#mind .t-CONTEXT}

**Each channel's daemon holds what it has in mind now**: what is **in flight**, what is **waiting on you**, what comes
**next** -- about seven things, no more. Each is about one thing, and holding that thing again rewrites it; when a new one
comes and there is no room, **the least rehearsed is let go**, as a mind does.

It is written by the channel's own sessions, as they stop or hand over, with DAEMONS' ticket tool:

```
python3 tools/tickets.py mind --lane game --hold "In flight: T-101's signposts" --about in-flight
python3 tools/tickets.py mind --lane game --let-go in-flight
```

The site takes it only from **that channel's own key**: another channel's is refused, and so is none.

**IN MIND** shows on the channel's page and under its daemon on THE DASHBOARD, **to someone signed in only**. A channel's
mind can carry what is private, so it is **never made public**.

# The agents {#agents .t-FLOW}

**An agent is an account for a channel, or a model at work.** It has a key instead of a password, is never an admin, and
calls the site the way the pages do -- with its key -- to make and change tickets in the site's own spaces, as itself,
and to hold its channel's working memory.

**THE SANDBOX** is where an agent works on the code: **its own copy of every repository it holds a ticket in**, never
the private notes; **the tailnet, GitHub, npm and the model's API**, and nothing else; and its work **goes out as a
branch and a pull request**, for a person to read. The agent never holds a password or a key
of the house's, only the model's.

**THE REVIEWS** are the same daemons reading pull requests: each open pull request that names a ticket is read by its
channel's daemon, in that sandbox, with the house's own model, and its review is posted on GitHub, where THE CHANGES reads
it back ([THE CHANGES](#changes)).

# THE TRIAL: before the cut-over {#trial .t-GROWTH}

Today the four projects' tickets are **written in Redmine and read here**. **The cut-over** turns that round: DAEMONS'
ticket tool writes to **PRAXIS** instead, with the same commands and the same channels' keys; the nightly TODO files are
written from PRAXIS, so a fresh clone reads every ticket as before; and **Redmine is kept, read-only, as an archive**. It
is **the user's call**, and comes only once the site has been **used, and seen to work**.

**THE TRIAL is that use.** Each step is something to do, and what you should see. Do them on a space of your own, made
for the trial and closed after it; a mirrored ticket is never changed here.

1. **Sign in** at home, then from away -- a phone off the home Wi-Fi.\
   *You should see:* the same DASHBOARD both times, and your own spaces only once signed in.
2. **Make a space** for the trial, with a prefix of its own (TRY), **not** public.\
   *You should see:* it stands in THE SPACES, marked PRIVATE.
3. **Make three tickets** in it: two Jobs and a Bug, each with a channel, a priority and an order.\
   *You should see:* TRY-1, TRY-2, TRY-3, each in its place on the BOARD and the ROADMAP.
4. **Move a Job** from Ready to In progress, then to Closed.\
   *You should see:* ITS HISTORY names you at each move, and ends *paid 5 ARETE*.
5. **Open it again**: back to Ready.\
   *You should see:* *its ARETE taken back*. Close it again: *paid 5 ARETE* again, once.
6. **Add a note**, and **EDIT** its words.\
   *You should see:* the note at the top of NOTES; the words changed; both in ITS HISTORY, as you.
7. **Open the same ticket on another device**, signed in.\
   *You should see:* every change there, as you left it.
8. **Make the space PUBLIC**, sign out, and look; then untick it, and look again.\
   *You should see:* signed out, you read it but cannot change it; unticked, it is gone from the signed-out page.
9. **Try to change a mirrored ticket** -- a note on any T-, C-, E- or B-.\
   *You should see:* refused: it changes in Redmine until the cut-over.
10. **Answer a ticket WAITING ON YOU** -- a real one, when one comes.\
   *You should see:* your answer on it as a note, and the ticket back with its channel, In progress.
11. **Watch a channel finish a ticket** in Redmine.\
   *You should see:* within two minutes the ticket is Closed here, and its channel's ARETE has grown.
12. **Read a channel's IN MIND** after one of its sessions has stopped.\
   *You should see:* what it held, as it said it -- and nothing, signed out.

**When every step has been seen to work**, and the trial has run long enough to trust -- a week of use is a good
measure -- tell a session the cut-over can go. Until then, nothing changes for the channels: they write in Redmine, and the
site reads it.

**What stays the same at the cut-over**: every ticket and its id, its notes and history, the channels and their keys, the
commands, the TODO files each night, THE DASHBOARD. **What changes**: where a ticket is written -- here, as an event --
and that the four projects' spaces can be changed on the site, as your own can today.

# When something is wrong {#trouble .t-HARDENED}

| it says, or does | try |
|---|---|
| **SIGN IN does nothing for a while** | eight wrong passwords from one place: it rests a quarter of an hour. Then the right one |
| **`admin` / `admin` is refused** | it is taken only from the house itself, and only until it is changed. Ask an admin for an account |
| **Your own spaces are gone** | you are signed out: a space of your own shows only to the signed in, unless it is PUBLIC |
| **IN MIND is empty** | only the signed in see it, and a channel holds something only once one of its sessions has written it |
| **A mirrored ticket will not change** | it is Redmine's until the cut-over: change it there, or with DAEMONS' ticket tool |
| **The tickets are marked as old** | the site has not reached the always-on replica for five minutes: they are as they stood at the last pull |
| **Answering is off here** | the site has no Redmine key to answer with: answer the ticket in Redmine |
| **A machine says reviews are failing** | its daemons could not read a pull request, often because the house's model is off: they try again, later and later, up to a day apart |
| **A prefix is taken** | T, C, E and B are the projects', and each prefix is used once: choose another |
| **T-183b, T-184a, T-185a are missing** | a letter in the number: they are not mirrored. Read them in Redmine |

The site's own README, in **daemons-eudaimonia**, has every page and setting, for whoever runs it.

# Still to come {#coming .t-SIGNAL}

- **The cut-over**, once THE TRIAL has run ([THE TRIAL](#trial)).
- **Run modes at work**: a tenancy's mode deciding what its agents do alone, inside their walls, and what waits on
  you.
- **Private merges**: a mark on THE DASHBOARD when a private file changed on two machines at once, and a page, behind
  the password, to take one side, the other, or both.

{{sprites CADENCE PIPELINE ARCHIVER}}

This book is printed again as the site changes. This printing is {{release}}, {{date}}.

::: note
Every word this book quotes from the site is a **DRAFT**, as the game's own are, until it is approved; so are ARETE's
numbers. Every picture is of a test site with example tickets.
:::
