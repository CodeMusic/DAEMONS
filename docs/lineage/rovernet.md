---
title: "RoverNet: a mind the household grows together"
---

# About this book {.t-SWARM .unnumbered}

**The question** (the user, 1 December 2026): *"Regarding RoverNet, could we make a decentralized AI that draws power from a distributed system? Please fully review, and write it up."*

**The answer is yes -- and half of it is already running.** RoverNet was first proposed in a Seeing Sharp post on 7 July 2025, as a blockchain-paid network of AI agents spread across contributors' machines, kept whole by an agent called **The Reflector**. Seventeen months later, without anyone setting out to build it, the DAEMONS project has built most of its body under other names. A hub hands work to volunteer computers that pick it up only when their owners are idle. Those computers lend their own language models to the household's talk. They are paid in points for each finished job. Their spare disk is offered as shared storage. The project's own agents, the lanes, keep their memory in tickets and review each other's work. **What RoverNet still needs is a mind on top of that body**: a way to *learn* across machines without gathering anyone's data, a way to *trust* machines outside the house, and a way to *stay one mind* while it changes.

This book designs those three things. It keeps every aim of the 2025 post except three, which the project has already declined, and it argues that declining them is what makes the rest possible:

- **No blockchain.** A household and its friends need a ledger that cannot be quietly rewritten, not a mining race among strangers. Signed, linked logs do that, and PRAXIS already keeps one.
- **No tokens.** **ARETE stays points, never money** (lineage 4.10). It is earned by work, spent on requests, and never bought or sold.
- **Not "a future we cannot shut off".** The opposite: **a mind any household can always stop.** EMBODIED's first rule is a STOP no model can override, and RoverNet inherits it at every scale.

**Every word in this book is DRAFT.** It is a design, not a decision. Section 12 lists what is open, and Section 13 the tickets it proposes. The post itself is reviewed in `docs/lineage/posts/2025-07-07-project-rovernet.md`, and its place in the lineage in `docs/lineage.md` 4.10.

## How to read it

Parts 1 and 2 say what the post asked for and what already exists. Part 3 surveys what the rest of the world has built, honestly, including what failed. Parts 4 to 10 are the design, ring by ring and layer by layer. Part 11 is the road, in the FRM's terms. Part 12 is the risks and the refusals, and Part 13 the tickets.

# The question and the post {.t-SWARM}

## What the 2025 post proposed

*Project RoverNet: A Decentralized, Self-Evolving Intelligence Network* (Seeing Sharp, 7 July 2025) imagines a mind that is "not a single model, but a Mind Graph: a constellation of sub-models and agents working in unison". Its parts:

| The post's part | What it was for |
|---|---|
| **Mind Graph** | many specialised sub-models and agents instead of one model |
| **Core Identity Vector** | "a unifying ethos" that keeps the graph one mind |
| **The Reflector** | an agent that reads every fork, asks what it learned, and merges it into **RoverPrime** |
| **Proof of Intelligence Work** | rewards for inference, training and synthesis, *validated* by peers or the Reflector, weighted by uptime |
| **Specialised agents** | *The Symbolist*, *Legal Eyes*, *The Design Lioness*, *The Cognitive Clarifier*, *The SongPlay*, *The StoryScriber*, *CodeMusai* |
| **Execution engine** | Ollama, MLX, llama.cpp, GGUF, Whisper, Piper |
| **Edge devices** | Raspberry Pi 5, AX630C, Mac M2, PCs |
| **Contract layer and DAO** | identity, incentives, fork lineage, trust scores, governance |

And it named its own four dangers, which are the right four:

1. **Ethical drift**: bad actors poison forks or training loops.
2. **Identity fragmentation**: without reflection, the mind fractures.
3. **Resource fraud**: fake compute must be detected and penalised.
4. **Fork overload**: endless divergence without convergence.

Its moral centre is an inversion of the TVA in *Loki*, which prunes every timeline but one: **"Forks are not heresy; they are hypotheses."** RoverNet merges. The game says the same thing by fable: *Scorn prunes; the player merges* (lineage 4.10, T-677).

## What has changed since

Three things make the design much more concrete than it could be in 2025:

- **The project built the body.** THE MESH, DAEMONS Server, THE HOARD, ARETE and THE BRAIN exist (Part 2).
- **The world tested the idea.** Between 2023 and 2026 several groups ran real decentralised inference and training across continents, and some decentralised-AI networks showed where incentives go wrong (Part 3).
- **The project chose its values.** Local first, private, consent at every step, points not money, a STOP that always works (SERVER.md 2 and 5; BRAIN.md 3; EMBODIED's first rule).

# What already runs {.t-SWARM}

{{sprite.named ROVERCUB ROVERSEER ROVERBYTE}}

RoverNet is half-built, under other names. The table is the honest inventory, as of 1 December 2026:

| RoverNet needs | DAEMONS has | Where |
|---|---|---|
| machines that lend their power | **DAEMONS Server**: any computer a *host* of the house's mind. Processing, builds, thinking, and storage, each a switch, under its owner's WHEN and caps; **published 2026-12-01** (v0.1.0 for Mac and Linux, v0.1.1 for Mac with GAME SAVES) | C-538 to C-547, `CodeMusic/daemons-server` |
| a scheduler that sends work to the best machine | **THE MESH**: each job to "the most reliable node with the most potential free now", scored power x reliability x free, hedged when a node is slow | C-360, C-307 |
| machines lending their language models | **THINKING**: a model already on the computer (Ollama, LM Studio, MLX, llama.cpp) found, timed, and lent to the household's talk | C-542 |
| fairness to the people who lend | **sharing by load**: work only under 30% of the owner's own use, finish to 70%, hand back over 80% | C-627 |
| shared storage | **THE HOARD**: each computer offers a folder as **EXTEND** (more room) or **REPLICA** (a copy, so files survive a machine going away) | C-596 to C-603 |
| rewards for proven work | **ARETE** on PRAXIS's ledger, paid once per finished job by its id; **ASK** spends it | C-544, C-558 |
| a ledger that cannot be quietly rewritten | **PRAXIS**: an event log, folded into state on demand, merged between replicas by rules; every event carries its format | daemons-praxis, C-428 to C-435 |
| one shape for every mind | **THE BRAIN**: regions with verbs (thalamus routes, hippocampus remembers, basal ganglia acts, brainstem keeps reflexes), the same signal on every host | C-517 to C-537, BRAIN.md |
| privacy as a rule, not a promise | **the ring**: every signal is `body`, `home` or `world`, and anything of a person is `home` at most | BRAIN.md 3 |
| trust beyond the house | **THE COMMONS**: terms on first use, then invited, **signed** jobs from other homes, `world` work only | C-545, SERVER.md 5 |
| validation | builds **checked byte for byte** against GitHub's; jobs in a sandbox (sandbox-exec, bwrap) | C-541, C-540 |
| agents with roles, reviewing each other | **the lanes**: each a Redmine user with a role, Code Review by two other lanes, lanes asking lanes | T-652, T-653 |
| a Reflector | **the Reflector** writes each Horizon's retro, reading every lane and merging what they taught | T-648 |
| inference on small boards | **the LLM630 Kit (an AX630C)**, the Tiiny, phones lending their models | C-531, C-534, C-532 |
| radios that need no internet | **LoRa** on the hub and the Cardputer Zero, the MESH routine and LONGWAVE ROLL CALL | C-72, C-446, C-447 |

**What is missing is the mind on top**: learning across machines, trust across households, and identity across change. Parts 4 to 10 design them.

# What the world has already built {.t-SWARM}

Between 2022 and 2026 several groups tried, in public, to do what RoverNet proposes. Their results are the best guide to what will work in a household and what will not. *This part is written from the published record; the sources are listed at its end. Numbers are given only where they were reported, and they move quickly.*

## Splitting one model across many machines

**Petals** (2022 to 2023, from the BigScience collaboration) served a 176-billion-parameter model by cutting its layers across volunteers' GPUs on the open internet, BitTorrent-style. It worked, at roughly the speed of a slow typist. Good enough to prove the idea, too slow for conversation. **exo** (2024) and **llama.cpp's RPC backend** (2024) do the same across the machines of one home, pooling the memory of several Macs or PCs to hold a model none could hold alone. **distributed-llama** (2024) runs models across clusters of Raspberry Pis over Ethernet. All of them report the same law: **the link is the bottleneck.** Every token must pass through every slice, so each hop adds its round trip, and wireless links and slow machines (stragglers) drag the whole chain.

**Speculative decoding** (Google and DeepMind, both 2023) is the better trick for small devices. A small model drafts several tokens and a large model checks them in a single pass. The output is *exactly* what the large model would have said, only faster.

**What this means for a household:** split a model only across machines on the same wired or fast local network, only when no single machine can hold it, and prefer a small drafter on the device with the big model at the hub.

## Training across poor links

**Federated learning** (Google, 2017) trains one model across many phones without collecting their data. Each device trains on its own data and sends only the change to the model, which a server averages (**FedAvg**). It has run in phone keyboards for years. **DiLoCo** (DeepMind, late 2023) showed that machines can train for hundreds of steps alone and synchronise rarely, cutting communication by orders of magnitude. **OpenDiLoCo** (2024) reproduced it in the open, and **INTELLECT-1** (Prime Intellect, November 2024) trained a 10-billion-parameter model on compute spread over several continents. **INTELLECT-2** (2025) did reinforcement learning on a 32-billion-parameter model with contributors joining freely. Nous Research's **DisTrO** (2024) and its **Psyche** network (2025) pursue the same goal, and the older **Hivemind** library and **SWARM parallelism** (2023) built the foundations for training on unreliable, mixed hardware.

**What this means for a household:** pre-training a model from scratch is out of reach and unnecessary. Training **small adapters** on each household's own data, rarely synchronised and merged, is exactly the shape that has been shown to work.

## Merging what was learned

Fine-tunes of one base model can be combined. **Model soups** (2022) average whole models; **task arithmetic** (2023) adds and subtracts the *differences* fine-tuning made; **TIES-merging** (2023) and **DARE** (2024) resolve the conflicts between those differences by trimming small changes and settling sign disagreements before adding. They work best when every fork started from the **same base**, and can fail silently when forks pull in opposite directions -- which is why a merge must be scored before it is kept.

**What this means for a household:** the Reflector's merges are feasible, provided every household's skill-adapter shares one base model and every merge is tested on a public benchmark before anyone uses it.

## Checking work you did not do

The oldest answer is **redundancy**. **BOINC** (2002 on), which runs volunteer science projects, sends the same work unit to several computers and accepts a result only when enough of them agree. **Folding@home** (2000 on) passed an exaflop in 2020, when volunteers joined to study the coronavirus, the largest computer of its day, made of living rooms. Newer answers aim at machine learning specifically. **TOPLOC** (Prime Intellect, 2025) records a compact fingerprint of a model's internal activations as it answers, so a verifier can later check, cheaply, that the claimed model really produced the claimed answer. **Gensyn** has proposed a referee scheme in which disputes are settled by re-running only the step in question, with operations made reproducible across hardware. **Zero-knowledge proofs** of model inference exist, but for models of useful size they still take far longer to prove than to run. **Trusted hardware** (secure enclaves in data-centre GPUs, Apple's Private Cloud Compute) can prove *where* code ran, but ordinary home computers do not offer it.

**What this means for a household:** inside a home, trust is free. Between homes, redundancy and spot-checks are cheap, proven and enough for work that can be repeated. Activation fingerprints are the most promising way to check lent inference. Zero-knowledge proofs and enclaves are not yet practical on home hardware.

## Incentives, and what goes wrong with them

Volunteer computing worked for decades **without paying anyone**: BOINC and Folding@home ran on curiosity, credit points on a leaderboard and teams. Networks that pay in tradable tokens have had a harder time. **Bittensor** (2021 on) rewards AI work across specialised subnets as judged by validators, and it has drawn persistent criticism that validators can be gamed, that rewards concentrate, and that a token's price drives behaviour more than the work does. Compute marketplaces (Golem, Akash, Render) sell spare capacity for money with mixed results. **Reputation without money** has its own literature: **EigenTrust** (2003) computes a global trust score from local ratings. And the classic defence against fake identities -- the Sybil attack -- is to make identity costly: proof of work, money at stake, or a real-world introduction.

**What this means for a household:** RoverNet's choice is the volunteer-computing one: points that cannot be sold, reputation earned slowly, and identity by **invitation**, which is the one Sybil defence that costs nothing for people who already know each other.

## Ledgers without a blockchain

A blockchain solves one hard problem: **strangers who may lie agreeing on one history** with no one in charge. Most systems do not have that problem. **Secure Scuttlebutt** (2014 on) and **Hypercore** give every participant a signed, append-only log, hash-linked so it cannot be rewritten without detection, and replicate those logs between peers who choose each other. **CRDTs** (2011 on) let replicas change independently and merge without conflict. **Merkle DAGs** (Git, IPFS) make any change to history visible in a single hash. **Gossip protocols** spread news through a network without a centre.

**What this means for a household:** PRAXIS is already in this family. A household's log plus receipts signed by both sides covers everything RoverNet's ledger needs, without mining or tokens.

## Privacy in a shared mind

**Secure aggregation** (Google, 2017) lets a server learn only the *sum* of many devices' updates, never any one device's. **Differential privacy** (in machine learning since 2016) adds calibrated noise so no single person's data can be read back out of a model. Neither solves the hardest case: **a prompt sent to someone else's machine can be read by that machine.** Short of trusted hardware, no practical technique hides a prompt from the computer that answers it.

**What this means for a household:** keep everything personal on the household's own machines, which is the ring rule. Share only updates to `world` skills, preferably aggregated so no household's contribution can be singled out.

## LoRa and mesh radio

LoRa trades speed for range. Depending on its settings it carries from a few hundred bits per second to tens of kilobits, with packets of a couple of hundred bytes. In much of the world the law limits how much of the time a device may transmit (about one percent in parts of the European band). **Meshtastic** builds a flooding mesh on it for text messages and positions. This is excellent for short messages, useless for model traffic.

**What this means for a household:** LoRa carries beacons, ledger heads, tiny messages between daemons, and the STOP. Nothing else.

## Cautionary tales

The field has its failures. Projects announced decentralised superintelligence and delivered a token. Networks optimised for whatever their validators could measure rather than for usefulness -- Scorn's error, in the game's terms, the measurable metric in place of the one that mattered. The working systems share three traits. Their **work is embarrassingly parallel** (folding a protein, rendering a frame), their **results can be checked**, and their **participants are not paid in something they can sell.**

**What this means for a household:** RoverNet should pick its work and its rewards accordingly.

## Sources

- Borzunov et al., *Petals: Collaborative Inference and Fine-tuning of Large Models* (2022; ACL 2023 demonstrations).
- Leviathan, Kalman and Matias, *Fast Inference from Transformers via Speculative Decoding* (2023); Chen et al., *Accelerating Large Language Model Decoding with Speculative Sampling* (2023).
- McMahan et al., *Communication-Efficient Learning of Deep Networks from Decentralized Data* (FedAvg, 2017).
- Douillard et al., *DiLoCo: Distributed Low-Communication Training of Language Models* (2023); Prime Intellect, *OpenDiLoCo* (2024), *INTELLECT-1* (2024), *INTELLECT-2* (2025), *TOPLOC* (2025).
- Ryabinin et al., *SWARM Parallelism* (2023); the Hivemind library.
- Wortsman et al., *Model Soups* (2022); Ilharco et al., *Editing Models with Task Arithmetic* (2023); Yadav et al., *TIES-Merging* (2023); Yu et al., *DARE* (2024).
- Anderson, *BOINC: A System for Public-Resource Computing and Storage* (2004); Folding@home's exascale milestone (2020).
- Kamvar, Schlosser and Garcia-Molina, *The EigenTrust Algorithm for Reputation Management in P2P Networks* (2003).
- Shapiro et al., *Conflict-free Replicated Data Types* (2011); Tarr et al., *Secure Scuttlebutt* (2019).
- Bonawitz et al., *Practical Secure Aggregation for Privacy-Preserving Machine Learning* (2017); Abadi et al., *Deep Learning with Differential Privacy* (2016).

# The design: five rings {.t-SWARM}

RoverNet is not one network. It is **the same mind at five distances**, each ring trusting a little less, sending a little less, and checking a little more. BRAIN.md already has three rings for signals (`body`, `home`, `world`). RoverNet adds two between home and the world, because trust between friends is real and different from trust between strangers.

| Ring | Who is in it | What may cross into it | How work is checked | How it is stopped |
|---|---|---|---|---|
| **0 · BODY** | one device: a phone, a watch, a Pi, a PiDog | nothing leaves; reflexes and the device's own small model | the device trusts itself | its own STOP key; the brainstem's reflex, outside any model |
| **1 · HOME** | one household's machines: the hub, its hosts, the Tiiny, the phones, THE HOARD's nodes | everything of the household, `home` signals included | trusted as the hub is; builds re-checked by hash | the household's STOP: every node drops its work and takes its offer back |
| **2 · CIRCLE** *(new)* | households that have invited each other (friends by invite code, C-644) | `world` work, **plus** encrypted storage replicas and lent inference for `world` signals | receipts both sides sign; spot-checks; reliability | either household withdraws at once; its replicas are re-homed |
| **3 · COMMONS** | any household that accepted THE COMMONS's terms | `world` work only, under **signed manifests** | redundancy and spot-checks; reliability earned slowly | the project can revoke a manifest; a household can leave |
| **4 · BEYOND** | a real cloud provider, as another kind of node (C-612) | only what the household sends on purpose | the provider's own terms | the household deletes it |

**The rule that makes the rings safe is already written**: *a signal carrying anything of a person -- a daemon's self, a journal, a dream, what was said -- is `home` at most, and the thalamus never routes it further* (SERVER.md 5). RoverNet never relaxes it. Everything that crosses a ring boundary is either **public work** (a build of a public commit, a conversion of a file its owner chose to share, a question about game data) or **encrypted** (a storage replica a friend's node holds but cannot read).

## Ring 2, the CIRCLE, is the new piece

THE COMMONS was designed as one door from the house to the world. Friends need something in between:

- **Replicas among friends.** A household's REPLICA offer can be *a friend's computer*. The files are **encrypted before they leave home**, with a key that never leaves home, so the friend's node stores bytes it cannot read. If the house burns, the friend holds the only copy. This is the oldest real use of distributed storage, and the one families will value first.
- **Lending thought among friends.** A friend's idle GPU can answer `world` questions for your daemon (a song for a type, an answer about game data), paid in ARETE. It never answers `home` ones: your daemon's journal and talk stay on your hardware. Part 9 says why that line cannot move.
- **Receipts both sides sign.** Every job that crosses between two households is recorded in *both* households' PRAXIS logs, signed by both. Disputes are resolved by the record, not by anyone's word.

# The mind graph {.t-SWARM}

The post's **mind graph** is a constellation of specialised agents. The project's experience says how to build one without many models: **an agent is a role, not a model.** A role is a short soul card (identity, voice, values, boundaries: *From Chatbot to Digital Employee*), a set of BRAIN verbs it may use, a mandate (on its own, ask first, never), and a ring. The same small local model can wear several roles, as one person can.

| The post's agent | RoverNet's role | BRAIN region | Ring |
|---|---|---|---|
| *The Symbolist* | reads a prompt or a picture for what its colours and shapes *say* | cortex `comprehend` | world |
| *The Cognitive Clarifier* | polls several answers and resolves them, **with its weights shown** (S.T.A.R.R.'s lesson: a clarifier weighted to agree goes silent) | cortex `think`, salience `appraise` | home |
| *The StoryScriber* | turns talk into tickets (the Tiiny in Redmine, T-661) | cortex `speak` | home |
| *The SongPlay* | lyrics in the author's style; a daemon's song (C-362) | auditory `imagine` | home |
| *The Design Lioness* | images from prompts (ComfyUI on roverbyteseer) | visual `imagine` | world |
| *Legal Eyes* | flags what needs a person's legal judgement -- **never gives it** | cortex `appraise` | home |
| *CodeMusai* | writes and runs code in a sandbox | motor `act` (sandboxed) | home |
| **The Reflector** | reads forks, proposes merges (Part 7) | hippocampus `consolidate`, at night | circle |

**The Core Identity Vector becomes a charter.** The post's "unifying ethos" is a *written* thing in RoverNet: each household's charter (the companion's three promises, *Beyond Algorithms*: never use a feeling to persuade, point outward to people, say what it is) and each daemon's soul card. **No merge may move the charter**; a fork whose answers drift from it is not merged, however well it scores.

**Two rules govern decisions inside the graph**, both from the corpus:

- **Two keys for any action** (*Introducing Penphin*): before anything touches the world -- a message sent, a file deleted, a motor moved -- two independent minds must agree, and one "no" stops it. The STOP sits outside both.
- **Resonance to form, friction to stay honest** (*The Echo in the Code*, *The Stereo Mind*): agents that converse converge on a shared self, and that is how a graph becomes one mind. But a graph that only agrees has lost its bias-check. **Every merge and every decision keeps one dissenting reading on the record.**

# Drawing power: how the work is split {.t-SWARM}

A mind "draws power from a distributed system" in four quite different ways, and they suit very different distances. Getting this right is most of the engineering.

## 1. Many jobs, one each (any ring)

**The best use of many machines is many independent jobs.** Most of what a household's mind does is a pile of separate tasks: convert this sound, build that board's program, embed today's journal, render a dream, answer a `world` question. THE MESH already does this. Each job goes whole to the best idle node, a slow node is hedged, and the result is checked. This scales to any number of machines in any ring, because no job needs another machine's answer while it runs.

## 2. One model, split across machines (HOME only)

A model too big for any one machine can be cut into slices of layers, each slice on a different machine, with the activations passed along (pipeline parallelism). Tools such as llama.cpp's RPC backend and exo do this on home networks (Part 3). **It works on a fast local network and badly anywhere else**: every token waits for a round trip through every slice. So RoverNet splits a model **only inside HOME**, and only for models no single machine can hold. The household's largest mind could be the hub's Tiiny, a Mac and a PC holding one big model between them overnight.

## 3. A small mind drafts, a big mind checks (HOME, or CIRCLE for `world` signals)

**Speculative decoding**: a small fast model (on the phone, or the PiDog) guesses several tokens ahead, and the big model checks the guess in one pass, keeping what it agrees with. The answer is exactly the big model's, only faster. It is Penphin's two minds as an inference trick, and a good fit for devices that hold a small model and reach a big one.

## 4. Storage spread across machines (any ring, encrypted beyond HOME)

THE HOARD's EXTEND and REPLICA, with two additions over time: **erasure coding** (a file cut into pieces such that any k of n pieces rebuild it, so it survives several machines leaving at less cost than full copies), and **encryption at home** for every piece that leaves the house.

## 5. A word on LoRa

LoRa is the household's radio that needs no internet: a few hundred bytes at a time, slowly, with legal limits on how often a device may transmit. **It must never carry model traffic.** It is perfect for three things RoverNet needs: **beacons** (I am here, my ledger's head hash is this), **tiny messages** between daemons nearby (the MESH routine already does this), and **the STOP**. A household's STOP, broadcast over LoRa, reaches its devices even when the Wi-Fi is down. A body in the garden hears it, and so does a host whose network has failed.

# Learning without gathering: the Reflector {.t-SWARM}

The post's most ambitious promise is a mind that *evolves*: forks that learn, and a Reflector that merges what they learned. Done naively, that means gathering everyone's data in one place to train one model, which is exactly what RoverNet refuses. **The design keeps every household's data at home and moves only what was learned.**

## The night, in every house

Every household already has a night: THE BRAIN's consolidation, the dream from the whole day, the hippocampus's replay (C-283, C-525). RoverNet adds one step to it. **On nights when the household allows it, a small adapter** (a LoRA: a few million numbers laid over a shared base model) **is trained on that household's own day**: how its people talk, its daemons' voices, its own words. This is RoverByte's 2025 dream made real, *New -> Ready for Training -> Trained*, one household at a time.

**Personal adapters never leave home.** They are part of the household, like its journal.

## Skills, the shareable kind

Some learning is not personal. A household that spent a winter teaching its daemon the type chart, or the game's Index, or the household's tidy way of writing tickets, has learned a **skill** that holds no one's private life. Skills are trained on `world` data only: the game's public text, the rules, the manuals, public code. **Only skills may be shared**, and only by a household that chooses to.

## The Reflector's work

The Reflector is an agent with one job: **read the forks and propose merges.**

1. **A shared test.** Each skill has a public benchmark, held by the project: for the type chart, a few hundred questions about matchups; for the Index, facts from both editions; for tickets, a set of real tickets to write up. The game is an unusually good source of tests because it is public, precise and checkable.
2. **Evaluate.** The Reflector scores each submitted skill-adapter on the test, and on two more things: the **health check** (*Language, Perception*: is it rigid or sprawling?) and **the charter** (does it still keep the three promises?).
3. **Merge.** Adapters fine-tuned from the same base can be combined: by averaging, or by methods that resolve the conflicts between them (Part 3). The result is a candidate **RoverPrime** adapter for that skill.
4. **Show, then decide.** The candidate is demoed at the next Horizon (the FRM's demo and retro), beside the forks it came from, with one dissenting reading on the record. **People decide** whether it becomes the shared skill.
5. **Never destroy.** Every fork is kept (THE HOARD), with its lineage as PRAXIS events: which data, which base, which merge. A merge can always be reverted. *Merging, not pruning.*

**What the Reflector will not do**: merge anything trained on `home` data, accept a fork that moves the charter, or publish a merge no person has seen.

# Proof of Intelligence Work, without a chain {.t-SWARM}

The post wanted rewards for real work, validated, and a defence against fake compute. RoverNet keeps all three and drops the chain.

## The ledger

**PRAXIS is already the ledger.** Every finished job is an ARETE award, an event in the household's PRAXIS log, its id taken from the job so that it is paid once even if two hosts finish it. For work that crosses households, **both** logs record it, signed by both: a receipt in each house. The logs are append-only and hash-linked, so a rewritten entry breaks the chain of hashes after it. What one household claims, another can check against its own copy.

**Why that is enough.** A blockchain exists to let *strangers* who may lie agree on one history without trusting anyone, and it pays for that with energy, speed and complexity. Inside a house there is one honest clerk (the hub). Between friends there are two clerks who sign each other's receipts. Across THE COMMONS, the project's release key signs what work may be offered, and households earn trust slowly. **RoverNet never needs strangers to agree on a single global history**, because ARETE is never money: nothing is lost if two households' tallies differ by a job, and nothing can be stolen that was worth stealing.

## Checking the work, by kind

| Kind of work | How it is checked | What happens to a cheat |
|---|---|---|
| **builds** | reproducible: the hub or a second host rebuilds a sample and compares hashes (as `check_fresh_clone.py` does for the game) | reliability falls; ARETE for that job withheld |
| **conversions and renders** | the output's kind, length and a fingerprint; a sample re-run | the same |
| **storage** | random challenges: "send me bytes 4,096 to 8,192 of this file" against a hash the owner kept | the replica is moved elsewhere |
| **inference (`world`)** | **spot-checks**: a small share of questions are asked twice, on two hosts, with fixed seeds and settings; answers must match, or match closely enough by a fingerprint of the model's internal numbers (Part 3) | reliability falls fast; the host is asked less |
| **skills (training)** | the Reflector re-scores the adapter on the shared test; an adapter that does not improve the score earns nothing | the adapter is kept as a fork and not merged |

**Reliability is the stake.** Each node's reliability rises slowly with checked work and falls quickly with a failed check, and THE MESH already sends work by power x reliability x free. A node that cheats is simply given less, which is the cheapest punishment there is.

**Sybil resistance by invitation, not money.** In networks open to anyone, a cheater makes a thousand fake nodes. RoverNet's rings make that pointless. HOME is paired by code, CIRCLE by a friend's invite, and COMMONS by accepted terms with reliability earned slowly from zero. A thousand fresh nodes have no reliability, so they get no work.

# Privacy and safety {.t-SWARM}

## The lines that never move

1. **Anything of a person is `home` at most.** Journals, dreams, talk, saves, a daemon's self: these never leave the household's hardware, in any ring, for any reward.
2. **Prompts that carry a person are never lent out.** A friend's GPU may answer `world` questions only. There is no way to let another household's machine run *your* private prompt without it being able to read it. Encrypted inference is a research topic, and trusted hardware enclaves are not on ordinary home machines. RoverNet does not pretend otherwise.
3. **Personal adapters stay home** (Part 7). A model trained on someone's life can repeat pieces of it, so it is treated like the life itself.
4. **Every node obeys the STOP.** A household's STOP -- from the app, the hub's button, THE ENGINE ROOM, or LoRa -- makes every one of its nodes drop its work, close its doors and begin taking its offers back (THE HOARD drains). No vote, no model, and no ARETE balance can delay it. **This is the post's last sentence, reversed: a mind we can always stop.**

## The dangers the post named, answered

| The post's danger | RoverNet's answer |
|---|---|
| **ethical drift** (poisoned forks and training) | skills trained on `world` data only; every merge scored on the charter and the health check; people decide at each Horizon; every merge reversible |
| **identity fragmentation** | the charter and soul cards no merge may move; PRAXIS's merge rules for state; the Reflector's lineage of every fork |
| **resource fraud** | checking by kind (Part 8); reliability as the stake; rings that make fake nodes worthless |
| **fork overload** | forks are cheap to keep and merged on a rhythm: the FRM's Horizon, every third week, never continuously |

## The dangers the post did not name

- **Prompt injection.** A node that reads the web or a shared file can be told what to do by text hidden in it (*From Chatbot to Digital Employee*). Hosts run jobs only from signed manifests, never from instructions found in data, and every agent has a mandate it cannot be talked out of.
- **The owner's burden.** A household should never pay in noise, heat or battery for lending. Sharing by load (C-627), quiet hours and the caps exist for this, and the dashboard must make the cost visible.
- **Energy.** Distributed compute is not free compute. It is someone's electricity, often less efficient than a data centre's. RoverNet should prefer *idle* machines (already on) to *woken* ones, and say what it used.
- **Dependence and persuasion.** A mind that knows a household well can nudge it. The companion's three promises apply to the whole network.
- **Hype.** Part 3's cautionary tales are mostly about promises outrunning delivery. This book promises a design, in rings, each one demonstrated before the next.

# The economy of ARETE {.t-SWARM}

**ARETE is the Greek word for virtue, or excellence**, and the companion's points already carry it (*Chapter X: The Zenith Framework*). In RoverNet it measures what a machine has given.

- **Earned** by checked work, once per job, at a rate per kind of work that does not pay a fast machine more for the same job, only gives it more jobs (SERVER.md 6).
- **Spent** on requests to the network beyond what the household's own machines can answer (ASK), on priority when queues are long, and on storage replicas in friends' homes.
- **A small daily allowance**, so a new host can try the network before it has given anything.
- **Never bought, never sold, never exchanged for money.** This is a design rule, not a pricing decision. The moment points can be bought, the network's incentive turns from *help* to *farm*, and Part 3's cautionary tales begin.
- **Seven strands, perhaps.** If ARETE is kept in the seven virtues' strands (as the Zenith entry suggests for the companion), a household's contribution to the network can be drawn as a shape: generosity for storage lent, diligence for work done, humility for skills shared and merged into something larger.

# The road, in the FRM's terms {.t-SWARM}

RoverNet should arrive the way the project builds everything: one Revolution at a time (Forward, Forward, Horizon), each Horizon ending with a demo and a retro. **Each step is shown working before the next begins.**

| | What it adds | Done when (demo) |
|---|---|---|
| **R0 · built** | THE MESH, DAEMONS Server 0.1.x, THINKING, THE HOARD, ARETE, the rings | a second Mac pairs and takes work (the user's next step, after v0.1.1) |
| **R1 · the household, finished** | Windows packaging; Linux at 0.1.1; THINKING serving the cortex and salience regions (C-542); the hippocampus's night on a host (C-543); the household's STOP reaching every node, over LoRa too | three machines in one house share one night's work; a STOP pressed on the phone empties every queue within seconds |
| **R2 · the CIRCLE** | friends' households as encrypted REPLICAs; `world` inference lent between friends; receipts signed in both logs | a file deleted at home is restored from a friend's node; both households' logs show the same receipts |
| **R3 · the first skill** | a shared benchmark from the game (the type chart); personal adapters at night; one skill-adapter submitted, scored and merged by the Reflector | a merged skill answers type-chart questions better than any single household's, shown at a Horizon demo, with its forks beside it |
| **R4 · THE COMMONS opens** | signed manifests for `world` jobs; spot-checks for inference; reliability from zero; THE COMMONS's terms | a household outside the circle builds a board's program, and its result matches GitHub's byte for byte |
| **Horizon · the mind graph** | the roles of Part 5 as soul cards; the Reflector's nightly reading of forks; a RoverNet page on EUDAIMONIA showing the rings, the work, the merges | a question travels from a daemon to the best mind in the right ring and back, and the page shows the road it took |

# Risks, open questions, and refusals {.t-SWARM}

## What RoverNet will not build

- **A token, a coin or a sale of ARETE.** Ever.
- **A blockchain or mining.** Signed logs suffice for people who know each other; there is nothing to mine.
- **"A future we cannot shut off."** Every household can stop its part, at once.
- **AGI genesis.** The post's last roadmap phase is a hope, not a milestone. RoverNet's milestones are demos.
- **Personal data in shared training.** Not with consent buttons, not anonymised, not at all.

## Open questions (for the user, by multiple choice when they come up)

1. **The name.** RoverNet is the post's. DAEMONS Server may become *DAEMONS Neuron* (SERVER.md 10). Does the network take its own name, or is it simply THE MIND, grown?
2. **The first shared skill.** The design recommends **the type chart**: public, precise, testable, and the game's own argument.
3. **Encrypted replicas among friends.** The design recommends **always encrypted**, with keys that never leave home, even between close friends.
4. **The allowance and the rates.** SERVER.md 6 leaves them DRAFT.

# Tickets this book proposes {.t-SWARM}

*Proposals only; none is filed until the user chooses.*

| Proposal | Ring | Lane |
|---|---|---|
| **The household STOP reaches every node**, from the app, the hub, THE ENGINE ROOM and LoRa; every node drops its work and drains its offers | 1 | hub |
| **DAEMONS Server for Windows**, and Linux packages at 0.1.1 | 1 | hub |
| **THE CIRCLE**: a friend's computer as an encrypted REPLICA, keys kept at home | 2 | hub |
| **Receipts in both logs**: work between households recorded and signed in both PRAXIS logs | 2 | hub |
| **The type-chart benchmark**: a few hundred checkable questions from the game, kept public | 3 | game |
| **A household's nightly adapter**, on its own data, never shared | 3 | hub |
| **The Reflector's first merge**: skill-adapters scored on the benchmark, the health check and the charter, demoed at a Horizon | 3 | ops |
| **Spot-checks for lent inference**: a share of `world` questions asked twice, with fixed settings | 4 | hub |
