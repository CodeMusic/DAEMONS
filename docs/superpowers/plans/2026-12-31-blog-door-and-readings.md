# The door and the readings: implementation plan

**Goal:** a daemon can leave a draft on the blog that only the user can publish, and a published post can be heard in its
author's voice. Steps 2 and 3 of [THE EDITORIAL BAND](../specs/2026-12-31-blog-band-design.md), section 11.
**The door's rules:** [the writer's design](../specs/2026-12-30-blog-writer-design.md), section 5. *Approved by the user, 2026-12-31,
with voice A ("sibling").* **Carried out in one session; a fresh reader checks the whole.**

## Constraints

- A key never publishes. The voice comes from the key. Missing secret patterns refuse every draft.
- A hidden archive post is never returned by the API, key or no key.
- No new dependency. Node 22.13, `node:sqlite`. Python tools: standard library, plus Kokoro and ffmpeg to record.
- Every word a reader sees is DRAFT. DAY-mons is respelled before it reaches a voice.

## Tasks

1. **Keys** (daemons-blog, `src/keys.mjs`): `makeKeys(db)` with `make({kind, voice, label})`, `of(req)`, `list()`, `revoke(id)`.
   Kinds `writer` and `reader`. Only a SHA-256 is kept; the key is shown once. *A key works from home only.* Made on `/names/`.
2. **Reading as JSON** (`src/api.mjs`): `GET /api/posts?find=&blog=&page=` and `GET /api/posts/<where>/<slug>`.
3. **The door** (`src/api.mjs`, a `pieces` table): `POST /api/drafts`, `GET|PUT|DELETE /api/drafts/<id>`, `GET /api/drafts`.
4. **The desk**: sources, ticket and reading beside the entry; the first save makes the draft the user's; the secrets check on
   publishing, with *Publish anyway*.
5. **Readings** (`src/readings.mjs`, a `readings` table): `PUT /api/readings/<entry>?mark=`. The mark is a hash of voice, title and text.
   Heard publicly only when approved, published, and the mark still matches. Files answer byte ranges, which iPhones need.
6. **The voice** (DAEMONS, `tools/readpost.py`): LANGMUSAI's "sibling", exactly as the user heard it; paragraphs cached.
7. **The tool** (DAEMONS, `tools/blog.py`): `ours`, `read`, `draft`, `change`, `mine`, `withdraw`, `reading`.
8. **The whole way, on a scratch blog**: draft, save, record, publish, listen, change a word, silence. Screenshots.

## Most likely to bite

- The user edits after the recording: the player must go, not read old words.
- The writer changes a draft while the user has it open: the user's save wins, and the writer is locked out after it.
- A recording arrives for a post already public: it waits for the user.
- An entry is deleted and SQLite gives its number to the next: nothing of the old one may attach.
- A post opens with a heading, a list, a link, code, or an emoji: the voice says words, never marks.
