# REPOSYMMAP: every repository of the house, as DAEMONS sees it

**DAEMONS is the only context a session needs** (the user, 2026-12-16). Every other repository of the house sits beside
it in `~/Projects/` and is reached through a symlink here. Each symlink is gitignored and made by `./setup.sh`; no
repository is ever vendored in. DAEMONS is said DAY-mons.

**A new repository of the house** gets, in one commit: a row below, its link's line in `.gitignore`, and its line in
`setup.sh` (step 9, or a step of its own if it is a fork with an upstream).

| Folder | Repository | What it provides |
|---|---|---|
| *(root)* | [DAEMONS](https://github.com/CodeMusic/DAEMONS) | The umbrella: the design bible, lineage, the FRM, every tool, the ticket mirror, the ONE MIND specs and plans |
| `engineGba/` | [pokefirered-daemons](https://github.com/CodeMusic/pokefirered-daemons) | The game, on the GBA (a fork of pret/pokefirered, branch `context-content`): where the game is, and the mind's C port |
| `engine/` | [pokered-daemons](https://github.com/CodeMusic/pokered-daemons) | The Game Boy build: the reference the port tools read from, not updated further |
| `engineAi/` | [gpt-play-pokemon-firered-daemons](https://github.com/CodeMusic/gpt-play-pokemon-firered-daemons) | The harness that lets a model play the build over mGBA's Lua socket (a fork) |
| `companion/` | [daemons-companion](https://github.com/CodeMusic/daemons-companion) | The goal companion: phone app, the hub's server, the handhelds; THE MIND's core (`server/src/psyche/mind/`), THE MESH and THE HOARD on the hub |
| `eudaimonia/` | [daemons-eudaimonia](https://github.com/CodeMusic/daemons-eudaimonia) | The house's site: EUDAIMONIA (MANIFOLD's office, the dashboard, PRAXIS, CEREMONIES, SOCIAL, the d-Suite workspace, the apps' API), FIELDS and D-MAIL's own server (`fields/`, a repository of its own until 2026-12-16) and the playground |
| `praxis/` | [daemons-praxis](https://github.com/CodeMusic/daemons-praxis) | PRAXIS's engine: the event log, the fold, the merge rules, ARETE's ledger; pinned by tag, and holding the tickets since 2026-12-16 |
| `embodied/` | [daemons-embodied](https://github.com/CodeMusic/daemons-embodied) | A daemon in a robot body: one body program, a wrapper for each kind of body, the PiDog first |
| `tiiny/` | [the-tiiny-daemons](https://github.com/CodeMusic/the-tiiny-daemons) | The Tiiny Pocket's iPhone app and its gateway at home; a daemon that talks, feels and sings on the core |
| `site/` | [daemons-site](https://github.com/CodeMusic/daemons-site) | The public front door, daemons.codemusic.ca: the LIBRARY, the daemon of the day, every app explained |
| `kit/` | [daemons-kit](https://github.com/CodeMusic/daemons-kit) | What every daemon app shares: the cast, the eight mood faces, `sayable()`, the components, the one sign-in |
| `daebook/` | [daemons-daebook](https://github.com/CodeMusic/daemons-daebook) | DAEBOOK, the daemons' social app: OFF THE CLOCK (their lives) and ON THE CLOCK (their work) |
| `callow/` | [daemons-callow](https://github.com/CodeMusic/daemons-callow) | CALLOW SCHOOL's app: the house course, generated lessons, quizzes, exams and certificates |
| `comms/` | [daemons-comms](https://github.com/CodeMusic/daemons-comms) | COMMS, the daemons' messenger as a phone app: FIELDS (conversations) and D-MAIL (the lead's letters), whose server is `eudaimonia/fields/` |
| `server/` | [daemons-server](https://github.com/CodeMusic/daemons-server) | DAEMONS Server (DRAFT name): makes any computer a host of THE MESH (lent compute and models) and a node of THE HOARD (storage) |
| `blog/` | [daemons-blog](https://github.com/CodeMusic/daemons-blog) | THE BLOG: entries in two voices, THE ARCHIVE of three earlier blogs, SYNESTHESIA |
| `perspective/` | [perspective-thinking-paradigm](https://github.com/CodeMusic/perspective-thinking-paradigm) | The core idea: one loop, seen from two sides, at every scale: its theory (generalized and specialized forms), instruments, applications and books |
| `daemicom/` | [daemons-DAEMICOM](https://github.com/CodeMusic/daemons-DAEMICOM) | The DAEMICOM: the Raspberry Pi 5 console with its own TV interface (`console/`) and the handhelds that work with it (`daemon-familiars/`), both still to be designed (C-811); its four books (copies of `docs/`), build guide and setup script. Today it borrows the companion's shared Pi program |
| `daevo/` | [daemons-DAEVO](https://github.com/CodeMusic/daemons-DAEVO) | DAEVO (said DAY-vo), the TV experience, at home on Apple TV: the daemons watch with you, its own player with the readout most apps hide, an index of TV shows rated and suggested, the companion, and the DAEMICOM's game side as a door in the same app. Designed first (C-860): nothing is built yet |
| `hermes/` | [daemons-hermes](https://github.com/CodeMusic/daemons-hermes) | Hermes, the texting agent on roverbyteseer: our plugins (who may text it, each chat's memory, email) and its MCP server, for Nous Research's Hermes Agent |
| `hermes-skills/` | [daemons-hermes-skills](https://github.com/CodeMusic/daemons-hermes-skills) | Private: the six creative skills Hermes runs from `~/.hermes/skills/`, kept in git by its `install.sh`; `setup.sh` passes over it where a machine has no access |
| `field-resonance-methodology/` | [field-resonance-methodology](https://github.com/CodeMusic/field-resonance-methodology) | Private: the two general editions of The Book of Field Resonance (People and Daemon), their shared rules and their earlier versions. How this house itself works stays in `FRM/`; `setup.sh` passes over it where a machine has no access |

## Not linked, on purpose

| Repository | Why |
|---|---|
| daemons-redmine, CodeMusic/redmine | Redmine's plugins and fork: retired now that PRAXIS holds the tickets (EUDAIMONIA takes over its front ends) |
| daemons-n8n, CodeMusic/n8n | The n8n fork and its nodes: the house still runs that n8n, but its future is a workflow engine of its own beside EUDAIMONIA and PRAXIS |
| daemons-starr | A private early prototype of THE HOARD |
