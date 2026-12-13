# How personality and mood shape a daemon's song (design)

**Status:** approved by the user (all four calls decided on cards, 2026-12-12; "all designs approved", 2026-12-13).
The working copy, with its comments, is the Claude Doc "How personality and mood shape a daemon's song"
(https://claude.ai/artifact/5bA2yAXZMR1JRZoxSnskSb). This file is git's copy of it. Part of T-831 (ONE MIND).

## The rule

**Personality writes the song once; mood performs it every time it is played.** A daemon's song is set when its
OCEAN is set, the same on every platform. Mood is read at the moment it sings, so the same song sounds different
today than yesterday.

Four things stay fixed, whatever either one says:

- **The key.** It stays its first type's (the key table, approved 2026-11-23). C-490 holds every made song to it.
- **The hook.** A part's first seven notes are its summon, the notes PLAY listens for (T-598). Personality may add
  notes around them, never change them.
- **The family.** An evolution's song still holds its earlier forms' parts (T-594). A later form's personality
  colours its own part only.
- **The learning.** A note not yet learned is still static closing on it (T-611). Mood plays the static too; it
  never reveals a note early.

Personality also sets **how far mood can bend the song**. High N lets a feeling move the tempo and loudness further;
high C holds them closer to the written ones.

## Personality: who the song is

| Dimension | Driven by | Low end | High end |
|---|---|---|---|
| Genre and style | the two strongest traits (below) | | |
| Instrumentation and voicing | E (how many voices), A (blend or solo); type keeps the instrument colour | one instrument alone, a soloist over sparse backing | a full band or choir in unison and harmony |
| Time signature and form | C (regular or free), O (repeated or developing) | free meter, through-composed | strict 4/4 or 3/4, strophic, exact repeats |
| Composer, artist and era | O for the era; the first form of its line for the lineage | an older era: plainchant, folk, baroque | a newer one: synth, electronic, music not yet named |
| Skill and complexity | O and C together | plain: the written notes | virtuosic: passing notes, grace notes, cross-rhythms |
| Key and mode | type (unchanged) | | |

**Genre comes from the two strongest traits.** A daemon takes the family of its strongest trait's end, coloured by
its second. The ten families (decided 2026-12-12):

| Trait | Low family | High family |
|---|---|---|
| O | folk, hymn, traditional | jazz, experimental, ambient electronic |
| C | lo-fi, free jazz, jam | baroque, classical, counterpoint |
| E | chamber, solo piano, ambient | pop, funk, dance |
| A | punk, industrial, minimal techno | lullaby, gospel, folk ballad |
| N | bossa nova, reggae, easy listening | blues, post-rock, darkwave |

The era follows its line: only the first form's O picks it, and later forms keep it.

## Mood: how the song feels now

| Dimension | Driven by | What changes |
|---|---|---|
| Emotion and valence | the strongest mood | its tag: glad euphoric, sad melancholic, mad furioso, afraid anxious, excitement triumphant, companionship and belonging warm. In a made song, glad brightens the harmony and sad darkens it, always resolved home (C-490) |
| Tempo | excitement, mad, afraid up; sad and low excitement down; RESTLESS unsteady | up to 25% either side of the written tempo, scaled by N and held in by C (decided 2026-12-12) |
| Dynamics and expression | mad and excitement louder; sad and afraid softer; companionship sweeter | a marking per mood: furioso, pianissimo, dolce |
| Articulation and timbre | afraid choppy, glad and companionship smooth, mad gritty, sad airy | staccato or legato on the same notes; warm, gritty or breathy in a made song |
| Danceability and energy | engagement and excitement | groove in the bass: swing when high, free rubato when low. The tune's notes stay where they are |
| Use and setting | what the daemon is doing, the hour, the mood | sleeping, walking, training, battle, late at night |

**RESTLESS** has no tag of its own. It makes the tempo drift and the phrasing push ahead of the beat.

## Where it lands

One recipe, made by the mind, is played by each platform as far as its hardware allows. The mind writes it and never
plays it (C-387).

| Platform | The song it plays | Personality reaches | Mood reaches |
|---|---|---|---|
| The game (GBA) | its own song, `daemon_song.c`, from `gensongs.py` | the written notes stay; one voice or two, and how the backing is played | at play time: tempo, volume, note length |
| The app, hub and Tiiny | the same own song, `ownSong.ts` | the same approved notes; the backing pattern and how full the accompaniment is | tempo, volume, note length, groove in the bass |
| Songs made at the music door | SING (`sing.ts`), sleep sounds (`sleepsound.ts`), REVERIE | every dimension, as style words | every dimension, as style words |
| The body (later) | none of its own yet | nothing | tempo and energy could pace its movement |

## Decided by the user, 2026-12-12

1. **The written songs.** The approved notes stay. Personality shapes how a daemon's own song is performed and every
   song made at the music door. Added notes (complexity) reach made songs only.
2. **The genre families.** The ten as drafted.
3. **How far mood bends the tempo.** Up to 25% either side, scaled by N and held in by C.
4. **Dreams.** Yes, designed next in their own doc.
