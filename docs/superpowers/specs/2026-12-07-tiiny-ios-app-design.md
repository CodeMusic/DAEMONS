# The Tiiny iOS app -- design

*2026-12-07. **Approved by the user, 2026-12-08**, with *When something fails* and *Commands* added at their word. **[call]** marks a decision the
user has not made themselves; every one is open to correction.*

## Intent

The Tiiny Pocket (a box at home that runs AI models) has no iOS app. Make one, for anyone who owns a Tiiny, on TestFlight.
It has two modes. **Regular mode** is a good phone interface to the Tiiny: whatever its API lets us do, the app does.
**DAEMONS mode** lets a player choose a daemon, talk with it as itself, and hear it in its own voice.

## Goals

1. From outside the house, put in an address, see the connection verified, and be chatting within a minute.
2. Regular mode: chat with any model, and manage models (browse the store, download, load, unload, delete).
3. DAEMONS mode: all the daemons to choose from, the sprite large, then an iMessage-style chat, a voice, and songs. Each
   daemon has a personality and moods of its own, which your talks move.
4. Setup instructions a stranger with a Tiiny can follow without help.

**Not now:** Android; daemons from a game save, feeding and care, goals or dreams (the companion's work); App Store release.

**It fails if:** a stranger's Tiiny ends up open to the internet; the Tiiny's own key reaches a phone; a daemon sounds
like a generic assistant; or regular mode feels like an afterthought to someone who has never heard of DAEMONS.

## Approaches

**How the phone gets home.** (a) A small gateway at home behind the owner's https URL. (b) Tailscale only: little to
build, but everyone needs it and the Tiiny's full key is on the phone. (c) Any URL and key: quickest, protects nobody.
**The user picked (a)**, after hearing that the Tiiny documents only plain http and one key that can also delete
models or shut it down.

**How the app is built.** (a) Expo, as the companion is, starting from copies of its persona and voice code. (b) Native
Swift: smaller and smoother, with that code rewritten. (c) A web app in a thin shell: no TestFlight for updates, less
like an app, an App Store risk. **The user picked (a).**

## The pieces

```
iPhone app  --https, this phone's own key-->  GATEWAY (the Mac or PC by the Tiiny)  --the Tiiny's key-->  TIINY
```

One public repository, **`the-tiiny-daemons`** [call: the user used this name; none exists yet]: `app/` (Expo),
`gateway/`, `docs/setup/`, `tools/`. Linked into DAEMONS as `tiiny/`, gitignored, like the other links; `setup.sh` and
`CLAUDE.md` learn of it. Nothing personal and no key goes in it.

## The gateway

Python 3, standard library only, one program, on macOS, Windows or Linux [call]. It grows from the ideas in the
companion's `seer/tiiny-voice/tiiny_voice_stream.py`, whose running service on port 4001 is **left as it is**.

- **setup** asks for the Tiiny's address and key, tests them, and keeps them in a file only that user can read.
- **pair** prints a one-time code, good for ten minutes and one phone. The app trades it for that phone's own key;
  the gateway keeps only a hash. **phones** lists them; **revoke** removes one. Wrong codes and keys are rate-limited.
- **Two kinds of phone** [call]: *owner* (everything below) and *chat only* (no downloading, loading or deleting).
- **Only listed routes pass; everything else is refused.**

| Passes | Never passes |
|---|---|
| chat, speech, music, video, the owner's commands; models: list, store, download, progress, cancel, load, unload, delete; NPU status; agents: list and download status; connectors: status | shutdown, reboot, reset, Wi-Fi, account and password, vault, connector sign-in or tokens, anything unlisted |

- It listens on this computer only and starts at login. **https comes from one of two ways the guide teaches** [call]:
  **no domain name** (the main path): Tailscale Funnel on the home computer, which gives a fixed https address and needs
  nothing on the phone; **a domain of your own**: a Cloudflare Tunnel or your own web server. The first task of the plan
  checks both against their current documentation and on a real phone.
- It streams answers and speech as they come. It logs a line a request, never a key or any words.
- It includes a **stand-in Tiiny** for tests, and for anyone trying the app with no Tiiny.

## When something fails

The user, 2026-12-08: "the computer connection should connect to more than just the tiiny, it connects to the mind network so
we have redundancy (if they have it set up) and your onboard phone ai could even pitch in".

| | first | then, if the owner has it | last |
|---|---|---|---|
| **thinking** (chat, mood, lyrics) | the Tiiny | the home mind network | this iPhone's own AI, where it has one |
| **speaking** | the daemon's voice on the Tiiny | a home mind that speaks | the iPhone's voice, said to be so |
| **full songs** | the Tiiny's ACE-Step | ACE-Step on a home computer, which has the cover mode | the daemon's song from the game |

- **The mind network** is any list of OpenAI-style minds the owner gives the gateway; the app needs nothing more. Setup looks
  for the DAEMONS local cloud on this computer and offers it. A Tiiny alone works as before.
- **At home unless you say otherwise.** The local cloud is used by `seer-home`, which never leaves the house (its
  `seer-talk` can lead to OpenRouter, C-778). A mind marked *leaves home* is used only by a phone that turned it on.
- **Never a silent stand-in**: an answer not from the Tiiny says who gave it. The Tiiny is tried again next message.
- **When it moves on**: refused, unreachable, or nothing said in 20 seconds [call]. Once an answer has begun it is never
  restarted elsewhere: what came is kept, with *Try again*.
- **The gateway itself unreachable**: the iPhone's AI answers with a shorter persona. Choosing a daemon, its song,
  its moods and every kept conversation work with no connection at all.
- Settings can turn each fallback off.

## First launch

1. **Connect**: address, and the pairing code. It says which step failed: the address not found, not a gateway, a wrong
   or old code, or the gateway fine but the Tiiny unreachable. Success shows the models it found. Plain http is accepted
   only for a home address.
2. **"Do you play DAEMONS?"** -- *Yes, turn on DAEMONS mode* / *No*. Settings can change it at any time.

## Regular mode

Three tabs, the system's own look, light or dark:

- **CHAT**: conversations; a model picker; streamed answers with Stop; thinking on or off where the model has it; Copy
  and Speak on each answer.
- **TIINY**: how full the NPU is; models on the device (load, unload, delete after a confirmation); the store (size,
  download, progress, cancel); agents and connectors, each with its status. **Installing an agent is not documented by
  Tiiny**: one bounded test early on, and if there is no supported way, the app says to use TiinyOS.
- **SETTINGS**.

**The second build** [call], same gateway: pictures, dictation, photos in chat, documents. The first build proves
the road and the daemons.

## DAEMONS mode

**Choosing a daemon recolours the whole app in its sprite's colours** (the user's choice): background, bubbles, buttons,
tabs, in light and dark, adjusted only as far as text needs to stay readable. Names wear the game's lettering. Before
one is chosen, a plain dark theme. The palettes are worked out ahead by the copying tool. The tabs become DAEMON, TIINY, SETTINGS.

```
  CHOOSE              FIRST MEETING            CHAT
+---------------+   +---------------+   +---------------+
| search  type v|   |               |   | < LABEL  model|
| [#] [#] [#]   |   |   ########    |   | [#] I know    |
| LABEL PING .. |   |   ########    |   |     what it   |
| [#] [#] [#]   |   |   ########    |   |     is.   (o) |
| [#] [#] [#]   |   |     LABEL     |   |    Do you? [@]|
|               |   | the EXAMPLE.. |   | [#] ...   (o) |
|               |   | [say hello  ] |   | [message    ] |
+---------------+   +---------------+   +---------------+
 [#] daemon's sprite   [@] your picture   (o) speak
```

- **Choose**: all 399 daemons with a sprite and words of their own; the 12 placeholder rows are left out. Search, and
  filter by type. The whole list, whether or not the player has met them, as asked.
- **First meeting**: the sprite big and sharp, its name and category, a place to type under it. On the first message it
  shrinks into the chat. Each daemon keeps its own conversation, so coming back opens the chat.
- **Who it is**: the companion's `personaOf`, from its name, types, category, INDEX entry and what it says of itself;
  then its personality, then its mood (below); then how to speak (short, in character); then the player's profile; then the
  owner's default instructions. It is the
  system message for whichever model is selected. All new words are DRAFT.
- **Long talks**: the newest messages that fit are sent; the rest stay on the phone.

## The voice

Each of the daemon's bubbles has a speech icon. Tapping it:

1. **No voice-design model on the Tiiny**: "Your daemon can speak in its own tongue. Download its voice?" with the size.
   *Not now* goes back. *Download* shows smoothed progress with a rough time left; chatting goes on meanwhile.
2. **Downloaded, not loaded**: it loads. If the Tiiny has no room, the app asks what to unload, never choosing itself.
3. **The first time it is ready**: "Your daemons can speak. Try it: tap the speech button."
4. **Ready**: it speaks; tapping again stops. What was spoken is kept on the phone and replays at once.

A **chat only** phone is told to ask the owner, instead of being offered the download.

**The voice itself** is the companion's recipe for that daemon, shipped in the app, so nothing waits. **Make a new voice**
on the daemon's page asks the large thinking model for a fresh description, saved and editable; *Use the original* undoes
it. Everything spoken goes through `sayable()` first (DAY-mons).

## Personality and mood

Every value runs **-10 to 10** (the user, 2026-12-07; tickets T-821 and C-790 say -9 to 9 and are told).

**Personality** is OCEAN. The A is **agreeableness**; avoidance is not one of the five, and an avoidant daemon is one low in
extraversion and high in neuroticism.

| | -10 | 10 |
|---|---|---|
| **O**penness | keeps to what it knows | curious, imaginative |
| **C**onscientiousness | loose, impulsive | careful, dependable |
| **E**xtraversion | quiet, inward | outgoing, talkative |
| **A**greeableness | blunt, critical | warm, trusting |
| **N**euroticism | steady | easily upset, worries |

**Mood** is eight values:

| | -10 | 10 |
|---|---|---|
| **glad** | joyless | delighted |
| **mad** | at peace with you | furious |
| **sad** | light-hearted | heartbroken |
| **afraid** | calm, brave | terrified |
| **companionship** | lonely | close to you |
| **belonging** (the care one, as the user's answer was read) | uncared for | cared for, at home |
| **engagement** | bored | absorbed |
| **excitement** | flat | thrilled |

- **Where it starts.** Each daemon has a base personality from its types and INDEX entry, and a base mood from that. T-821
  will write the real ones; until then the copying tool writes DRAFT ones, replaced when it lands.
- **How talk moves it.** After each reply the quick thinking model reads the exchange and gives small shifts and a few words
  of why [call: the model, since fixed word rules miss tone]. It never delays the reply. Personality bends the shifts:
  a high-neuroticism daemon takes a scare harder.
- **Coming back.** A mood returns to its base over **four hours**, worked out from the clock, so closing the app changes
  nothing.
- **Rumination.** A strong mood with a cause can stick: the daemon keeps thinking of it and the four hours start again, more
  often the higher its neuroticism. It ends when you talk it through, or after three rounds (12 hours) [call], so no
  daemon is stuck. While it lasts, the thought is in its context.
- **Personality drift.** Time spent at an extreme (8 or beyond, either way) adds up. Six hours of it within three days moves
  a trait one point, at most one a day, never more than 4 from its base [call]. Long fear: neuroticism up, extraversion
  down (avoidant). Long excitement: extraversion up. Anger: agreeableness down. Closeness and belonging: agreeableness up.
  Sadness: neuroticism up. Gladness: neuroticism down. Engagement: openness up. The far ends do the reverse.
- **Kept.** Personality and mood are saved for each daemon after every talk.

**How a reply is made:** personality first, then mood changes that. Numbers become words ("rather shy", "very afraid")
before the model sees them.

- **Asked about itself:** its personality, seen through its mood, centred on its first-person INDEX entry.
- **Asked how it feels:** personality sets the manner, then mood is the answer. One mood away from its base: it says
  that ("I'm sad"). Several: it finds the one feeling they make together, such as sad with companionship low, *homesick*;
  afraid with engagement high, *in awe*; mad with sad, *hurt*. Otherwise a mood shows and is not announced, the game's rule.

**In Settings > Mind:** sliders for a daemon's moods and personality, its base values, how strongly talk moves it, the four
hours, rumination and drift each on or off with their limits, and *Back to its nature*.

## Singing

- **Every song has words, sung; the melody is the backing** (the user, 2026-12-08). The daemon's own tune plays behind the
  singing, in every song the app makes. A full song that comes back without singing has failed, and says so.
- **Hear it sing**: a button on the first meeting and in the chat. It plays that daemon's own song from the game, its words
  shown in time. The companion has the notes and words for all 399. The singing voice is rendered ahead on roverbyteseer
  with the companion's method and shipped; a daemon not rendered yet plays its melody alone [call].
- **A full song**: ask in chat ("sing me a song about the rain") or long-press the button. Your lyrics are used as
  given; with none, the daemon writes them from its personality, mood and what you asked for. The app shows the words
  and asks before making it, since it takes minutes. The finished song is a bubble you can play, keep and share.
- **In its own voice, on its own melody** (the user, 2026-12-08): a daemon *likes* its own tune. Where the home computer has the
  DAEMONS singing door, new lyrics are set to its melody and sung in its own voice; this works today, a verse at a time.
  It is the first choice for a daemon's song. ACE-Step, whose singer is its own, makes the longer, produced ones.
- **ACE-Step missing**: asked and downloaded exactly as the voice is, and the same for room on the Tiiny (it needed about
  40% of ours).
- **Its melody behind the lyrics** is the goal, and the one part not known to work. ACE-Step itself has a *cover* mode that
  follows a source tune; the Tiiny's documents offer only a ten-second **style** reference. An early test on the real
  Tiiny, judged by the user's ear, in this order: cover mode if the Tiiny accepts it; the melody as style reference, in its
  own key and tempo; ACE-Step on a home computer, in cover mode; else the
  song opens and closes on the melody, joined on the phone.

## Commands

The user, 2026-12-08: commands that are easy for developers to add to, and that the owner can make on the home computer:
"you can specify a word ... starts with, contains, ends with ... and link it to something, maybe it's a script, maybe it's
an application".

**A command is WHEN and DO.**

```
  Name   Movie night                                        [on]
  WHEN   ( any / all ) of these:
           message  [starts with v]  [movie night    ]   x
           message  [contains    v]  [dim the lights ]   x
           + add
  DO     [Run a script v]   movie.sh
  Ask first [yes]    Who  [owner v]
  Try it:  "movie night please"  ->  this runs. The rest: "please"
```

- **WHEN**: *starts with*, *contains*, *ends with* or *is exactly*, with **any** (or) / **all** (and) over several. Whole
  words, capitals and punctuation ignored, so *cat* never fires on *concatenate*. The first command in the list that fits
  wins, the owner's own before the built-in ones. No brackets within brackets in the first version.
- **DO**, a list that grows: run a script; open an application or page; call a web address (n8n, webhooks); run a home
  computer skill (below); sing; make a song; make a video. *Home Assistant* is the next: the list is made for it.
- **What comes back**, words, a picture, a song or a video, arrives in the chat, and the daemon says it in its own way.
- **For developers**, one small file is one new DO: its name, the boxes it needs, and what it does. The settings page draws
  those boxes by itself and the app needs no new build.

**Kept safe.** A script run from a phone is the riskiest thing here, so [call]: commands are made and changed **only on a page
on the home computer**, never from a phone or through the public address; the app lists them and can ask for one. Scripts
come from one folder, and what you typed is handed to them as data, never as part of a command line. Only words a person
typed can set one off, **never anything a model wrote**. New commands ask first and are for the owner until changed.

## Experiments

Off until turned on in Settings, and said to be experimental.

- **Rock opera, music video, song**: roverbyteseer's `rock-opera`, `music-video` and `rover-song` skills, each a *start* and a
  *check*. The gateway can run any skill of that shape, so other owners can add theirs.
- **Video on the Tiiny itself**: it documents one (`Wan2.2`, a few seconds, from words or a picture), so a daemon can be
  moved from its own sprite. The model is asked for and downloaded as the voice is.

## Settings and profile

- **The Tiiny**: address, test, pair again.
- **Models**: large thinking (new voices, lyrics), quick thinking (chat's default, mood), voice, music. Each starts with a sensible pick
  from what is loaded.
- **Default instructions**: added to every chat, in both modes.
- **Profile**: name, picture, about you. The picture stays on the phone; name and about you go into every chat [call:
  both modes].
- **Mind**: everything under *Personality and mood*, for all daemons or one.
- **If the Tiiny is away**: home minds, minds that leave home, this iPhone: each on or off.
- **Commands**: the list, each on or off for this phone. **Experiments**: on or off.
- **DAEMONS mode**: on or off; the conversations of the other mode are kept.

Conversations, the profile, moods, voices and songs live on the phone; its key in the iPhone's keychain. No analytics.

## Where the daemons come from

A tool in the repository copies the species data, sprites, songs and the few persona, voice and song files from `daemons-companion`,
and a check fails when the copies are out of date. They are never edited in the copy.

## Constraints

- The new repository is public: nothing personal, no secret of the game's, nothing of Nintendo's. `check_secrets.py`'s
  patterns are run over the copied words before the first push.
- Tiiny's name is theirs: no Tiiny logo, and "unofficial" in the app and README. App name **Tiiny Daemons** [call].
- roverbyteseer has about 14 GB free: check before each iOS build. The laptop is under a no-clone hold, so its copy
  of the new repository waits.
- The user's Tiiny must be unplugged before the storage move's step 4.75. Tests on it never delete a model, and never
  unload one Hermes or the hub is using.

## TestFlight

The user's own devices first (internal testing). The app's record in App Store Connect and the first upload wait for the
user's yes. Strangers come after: Apple reviews external builds, and its reviewer can use the stand-in Tiiny.

## How we know it works

Automatic tests for the gateway (every refused route, pairing, expiry, revoking) and for the app's logic (mood's return, rumination's end, drift's limits and readable palettes
among it); the app in the
simulator against the stand-in, then the real Tiiny; a phone off the home Wi-Fi; and the guide followed from a
clean start.

## Left to the builder

Code layout, libraries, exact wording (DRAFT), animation, file formats, and the pictures in the guide.
