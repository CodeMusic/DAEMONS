# CHAT in the companion: write to the daemons you have brought out of the game

*C-795. The user, 2026-12-08: "Can we add this to the daemons companions app. You can chat with the daemons you have
brought out of the game." Design approved the same day. "This" is the Tiiny app's DAEMONS chat (C-794).*

## Intent
The Tiiny app's chat feels good, and its daemons are anyone in the INDEX. The companion's daemons are the player's own: they
are fed, they dream, they remember. Writing to one should be writing to *that* daemon.

## Goals
1. **Who.** DAEMON › CHAT lists every daemon out of the game (AWAY). One that goes home keeps its conversation, readable
   and not writable, until it is out again. An egg is never listed.
2. **One self.** The hub thinks, with that daemon's own care, feelings, dreams, day and memory, whichever device carries
   it, or none. What is said reaches its memory at night, and so its dreams.
3. **The look.** Its sprite big before the first words, shrinking to its place beside its first line; then message bubbles
   in colours taken from its sprite, light and dark; the player's picture beside the player's. Copy, hear, sing.
4. **One conversation.** What is said aloud in the app (TALK, the wave, the lock screen) to a daemon and what is typed to it are
   the same conversation.
5. **Its own voice and songs**: the ones the companion already gives it. Nothing new is made for this.
6. **Away from home** the iPhone's own AI answers, and the hub has those turns when it is reached again, once each.

## Not goals
Mood or personality sliders (feelings come from care); the Tiiny app's gateway, mind, commands, models page or full songs;
group chats; the boards' own spoken talk in the conversation (later); Android.

## What would make it a failure
Two ROVERBYTEs who don't know each other. Anyone else's texts (iMessage, TEXTING.md) showing in the app. A chat leaving the
house when the player's ring says home.

## Constraints
The companion is public: nothing personal, no key. MIND never imports MACHINE (its `LAYOUT.md`). DAEMONS is said
DAY-mons: every spoken line through `sayable()`. New words DRAFT. An older app with a newer hub, and the reverse, must not break.

## Approaches
- **The hub thinks; the Tiiny app's chat screens are brought over (picked).** One daemon, one memory. Needs a hub update.
- Copy the whole Tiiny app in, mind and all. Quick, but two minds for one daemon.
- Open the Tiiny app from the companion. Cheapest, but it knows nothing of the daemon's life.

## Decided by the builder's side (correct any of these)
- The conversation is kept in the hub's `texts` table under the sender and chat `app`, so the night already reads it. The app only
  ever reads that sender's rows.
- The hub answers a chat with the Tiiny, else the house's boards, and **never n8n or a cloud**. From the phone, the player's own
  endpoint only as THE MIND's talk ring allows.
- One conversation per daemon for the household: every phone paired to the hub sees it.
- The player's picture stays on that phone.
- Deleting a conversation deletes the app's only; what the daemon already remembers stays, and the confirmation says so.

## Left to the builder
Component boundaries, names, spacing, and how the list is ordered (newest said first is expected).
