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

Between 2022 and 2026 several groups tried, in public, to do parts of what RoverNet proposes. Their results are the best guide to what will work in a household and what will not. *This part rests on a sourced survey made for this book on 1 December 2026; the sources are at its end. Figures marked "reported" are the projects' own and not yet independently confirmed, and every number here moves quickly.*

## Splitting one model across machines

**Petals** cut a 176-billion-parameter model (BLOOM) into slices of layers on volunteers' GPUs across Europe and North America. In its 2023 paper it generated about **0.8 tokens a second**, four times faster than any single machine could manage by swapping the model in and out of memory. The paper also measured what slows it down: going from a 1 Gbit/s to a 100 Mbit/s link barely mattered, but a 100-millisecond round trip cut the speed by a third. **For one conversation, latency and the number of hops matter more than bandwidth.** Petals' last release was in November 2023.

At home the tools are **exo**, **llama.cpp's RPC backend** and **distributed-llama**. exo pools the memory of several machines (it reports about 1.8 times the speed on two devices and 3.2 times on four). On Linux it runs on the CPU only, and Macs and Linux machines cannot join one cluster. In December 2025 four Mac Studios linked by Thunderbolt 5 ran a trillion-parameter model at about 30 tokens a second (reported), the high-water mark for a home cluster, on very expensive machines. **llama.cpp's RPC has no authentication and no encryption**, and its own documentation says never to expose it to an open network. On a ten-board Raspberry Pi cluster (September 2025), a 70-billion-parameter model ran at **under one token a second**, and exo could not run even a small model across the boards. distributed-llama does best with *mixture-of-experts* models, which wake only a few billion of their parameters per token: about 13 tokens a second for a 30-billion-parameter MoE on four Pi 5s (reported). **prima.cpp** (ICLR 2026), built for mixed home devices on Wi-Fi, reports a 70-billion-parameter model at about 1.5 tokens a second on four devices, with bandwidth above about 50 Mbit/s barely mattering and round trips mattering a great deal.

**Speculative decoding** (Google and DeepMind, 2023) suits small devices better. A small model drafts several tokens and a large model checks them all in one pass; the answers keep exactly the large model's distribution, two to three times faster. **Mixture-of-experts offloading** runs very large models on modest GPUs by keeping most experts in ordinary memory.

**The M5Stack LLM630** (the AX630C board the project owns) has a 3.2 TOPS NPU and 4 GB of memory, and ships with half-billion and one-and-a-half-billion parameter models. No independent speed figure was found.

**What this means for a household:** splitting a model buys *capacity*, not speed, and only over wired, low-latency links. Keep RoverNet's default -- one whole job per idle machine. Reserve model-splitting for two or three strong machines on Ethernet or Thunderbolt, prefer MoE models, and use small boards as drafters, classifiers and speech front-ends, not as slices of a big model.

## Training across poor links

**Federated averaging** (2017) trains across devices that each keep their data and send only their changes, in ten to a hundred times fewer rounds than ordinary training. Google has run it in phone keyboards for years. **Adapters need care**: a LoRA adapter is two small matrices, and averaging them separately is not the same as averaging the change they make together. Merge the full change (the product of the two), or freeze one of them (FFA-LoRA, 2024).

**DiLoCo** (DeepMind, November 2023) showed that machines can train for hundreds of steps alone and synchronise rarely: eight workers matched ordinary training with **500 times less communication**. Its descendants put the idea on the open internet. **OpenDiLoCo** (2024) trained a 1.1-billion-parameter model across two continents. **INTELLECT-1** (Prime Intellect, November 2024) trained a 10-billion-parameter model on a trillion tokens, with up to fourteen nodes at a time from about thirty contributors on three continents, at 83 percent utilisation across continents. **INTELLECT-2** (May 2025) ran reinforcement learning on a 32-billion-parameter model with untrusted workers, checked by TOPLOC (below); its gains over its starting model were modest. Nous Research's **DisTrO** (2024) reported cutting one training step's traffic 857-fold at 1.2 billion parameters, and its **Psyche** network coordinates runs on a blockchain. **SWARM parallelism** (2023) and **Hivemind**'s volunteer runs (forty volunteers on ninety-one devices, 2021) laid the foundations for training on unreliable, mixed hardware. In 2026, a preprint from Pluralis reports an 8.6-billion-parameter model trained over forty days on 330 nodes, mostly consumer GPUs, at 63 percent of a data centre's efficiency.

Two cautions sit beside these results. **Most "decentralised" training still runs on data-centre GPUs**: INTELLECT-1's nodes were GPU servers, and Prime Intellect trained its next model, INTELLECT-3 (November 2025), on a 512-GPU cluster. And **the largest decentralised runs are about a thousand times smaller than the frontier**, though growing about twenty-fold a year (Epoch AI, December 2025).

**What this means for a household:** pre-training is out of reach and unnecessary. Fine-tuning small adapters on one shared base -- train locally for a long time, exchange a change rarely -- is exactly the proven shape. At one exchange a night, bandwidth stops mattering. Data, evaluation and the weakest machine become the limits.

## Merging what was learned

Fine-tunes of one base model can be combined. **Model soups** (2022) average several fine-tunes. Their *greedy* form adds each one only if a held-out score rises, and it beats plain averaging. **Task arithmetic** (2023) treats a fine-tune's change as a vector that can be added (to combine skills) or subtracted (to remove a behaviour). **TIES-merging** (2023) trims small changes and settles disagreements of sign before averaging, and **DARE** (2023) drops most of a change at random and rescales the rest, with little loss. **MergeKit** (2024), which implements them, states the precondition plainly: **identical architecture and identical starting weights**. Fine-tunes of different bases cannot be merged; they must be redone on the new base.

**What this means for a household:** the Reflector stands on solid ground if every fork is a change on the same base model and tokenizer. Merge the full changes with TIES or DARE, accept a merge only when it improves a held-out test (the greedy-soup rule), and keep the previous version for rollback.

## Checking work you did not do

**Redundancy is the oldest answer.** BOINC, which runs volunteer science, sends each job to several computers and keeps the majority's result. To avoid halving its capacity, it re-checks hosts with a clean record only now and then (*adaptive replication*), and floating-point differences between machines force it to compare results loosely or to replicate only on like machines. **Known answers** were planted in work units as early as 2001, to catch cheaters.

**Refereed verification** settles a dispute by re-running only the part in question. Gensyn's *Verde* (2025) bisects two disagreeing training runs down to the first operation where they differ. It depends on a library that makes floating-point arithmetic bit-identical across hardware, at a reported cost of about 60 percent. **TOPLOC** (ICML 2025) records a fingerprint of a model's hidden activations -- **258 bytes for every 32 tokens** -- that a verifier can check up to a hundred times faster than generating. In tests it caught swapped models, prompts and precisions with no false alarms, and INTELLECT-2 used it in production. **Proofs of learning** have been spoofed cheaply, and a 2023 paper co-written by one of their inventors argues that no provably robust version exists yet. **Zero-knowledge proofs** of inference work but are slow: about fifteen minutes to prove one 13-billion-parameter inference (2024). **Trusted hardware** is a data-centre feature. NVIDIA's confidential computing costs under 7 percent on its server GPUs, Intel removed SGX from its consumer chips, and an attack reported in October 2025 extracted keys from Intel and AMD server enclaves with a sub-$1,000 memory interposer.

**What this means for a household:** inside one home, checking guards against bugs and flaky machines more than malice. Re-run a small random share of jobs elsewhere, compare hashes, fingerprint model answers as TOPLOC does. Between friends, add BOINC's adaptive replication, driven by each household's record. Zero-knowledge proofs are too slow, and trusted hardware is absent from home machines and cannot defend against the person who owns one.

## Incentives, and what goes wrong with them

**Volunteer computing ran for decades without paying anyone.** SETI@home (1999 to 2020) drew 5.2 million participants, and Folding@home passed an exaflop in March 2020, when volunteers joined to study the coronavirus. **Points get gamed even without money.** In 2001, fewer than one percent of SETI@home's work units were tampered with, by people chasing leaderboard rank, yet in some months catching them took half the project's resources. Redundancy was the fix. **AI Horde**, a volunteer network for image and text models, pays its GPU workers in *kudos* that buy queue priority. Selling kudos is banned, and its creator refuses to let them carry monetary value, because that would create perverse incentives. It is the closest working model for ARETE.

**Bittensor** pays a token for AI work judged by validators. It documents validators copying each other's scores instead of evaluating, and a study of 64 of its subnets found rewards driven mainly by stake rather than by the quality of the work (reported, 2025). In July 2024 a malicious release of its Python package drained about $8 million from users' wallets, and the network was halted -- a supposedly decentralised network with a central off-switch. **Reputation without money** has its own literature. EigenTrust (2003) computes trust from ratings weighted by the raters' own trust, anchored on peers trusted in advance. And **Sybil attacks** -- one actor running many fake identities -- were shown in 2002 to be always possible without some central authority to vouch for identities.

**What this means for a household:** points motivate, and invite gaming, so checking must exist from the first day even though ARETE is never money. AI Horde's rule -- unsellable credit that buys priority -- belongs in RoverNet's charter. Among friends the "central authority" can simply be **the invitation**: each household vouches for a few others, with a cap, and trust is earned by checked work, never bought or staked.

## Ledgers without a blockchain

**Secure Scuttlebutt** gives each identity a signed, append-only feed, each message pointing at the one before, gossiped only to those who follow it. **Hypercore** verifies a single writer's log block by block with signed Merkle trees, and peers fetch only what they need. **CRDTs** (2011) let copies change independently and still converge, and the *local-first* movement (2019) builds on them. **Certificate Transparency** (the web's own certificate logs, since 2013) keeps append-only Merkle logs with proofs that a log only ever grew, so a log that shows different histories to different people is caught by comparing roots. And a well-known 2017 decision rule asks *do you need a blockchain?* The answer is no if every writer is known and trusted, or if a trusted party is always online. A permissionless chain is for unknown, untrusted writers.

**What this means for a household:** every writer in a household or a circle of friends is known, so a blockchain adds cost and no trust. Give each household its own signed, append-only log (PRAXIS already is one). Record work as receipts countersigned by both sides, and fold balances deterministically. **Gossip each log's Merkle root** -- over the network, and over LoRa -- so a rewritten history is caught.

## Privacy in a shared mind

**Secure aggregation** (2017) lets a server learn only the *sum* of many updates. But in a tiny group the sum leaks: with two members, each can subtract its own update and read the other's. **Differential privacy** protects people well in large populations (Google trains more than twenty keyboard models with it) and poorly in small ones. **Shared updates and activations leak.** Training examples can be reconstructed from shared gradients (2019). A malicious slice in a split-model pipeline recovered users' prompts from the activations it received with about **88 percent accuracy** on a 65-billion-parameter model (2025). Petals itself warns that a public swarm processes your data on other people's machines. **Cryptographic private inference** still takes minutes per token on a 7-billion-parameter model.

**What this means for a household:** no practical method lets a friend's machine run your prompt without being able to read it. So private prompts and personal data stay on the household's own machines, and **a model is never split across households**. Work that crosses households must be safe to reveal: public media, open-source builds, encrypted replicas. Shared learning travels as merged adapters trained on public data, and even those are treated as possibly leaky.

## LoRa and mesh radio

LoRa trades speed for range. **Meshtastic**, the open mesh built on it, offers presets from about 22 kbit/s (short range, not allowed in Europe) through its default of about **1 kbit/s** down to a third of a kilobit, with messages of about 200 bytes, three hops by default and seven at most. In the European band most sub-bands allow a device to transmit **one percent of the time** (ten percent in one), and Meshtastic's firmware enforces ten percent there over a rolling hour. The arithmetic is decisive. At 1 kbit/s, a 32-byte hash takes about a quarter of a second of airtime, and a 200-byte message about a second and a half. A 17 MB adapter would take about **35 hours** of continuous airtime, and a 4 GB model about **346 days**.

**What this means for a household:** LoRa is a control channel, never a data channel. Signed heartbeats, idle and busy beacons, each ledger's daily Merkle root and **the STOP** fit. Weights, adapters, activations and prompts never will.

## Cautionary tales

The field's failures fall into five kinds. **Points become speculation**, and behaviour follows the price. **Reward farming by fake identities**: in April 2024, about 1.8 million fake GPUs tried to join one network, which later reported about 12,000 verified (reported by its own chief executive). **Stolen keys and poisoned packages**: the July 2024 package attack above. **Decentralisation that rests on data-centre hardware.** And **maintainers who run out before the compute does**: Petals has had no release since 2023, and SETI@home stopped partly because running distribution competed with analysing results. The systems that work share three traits. **Their work is embarrassingly parallel** (folding a protein, rendering a frame), **their results can be checked**, and **their participants are not paid in anything they can sell.**

**What this means for a household:** RoverNet avoids the first two by design: no money, and members who know each other. It must still guard the third with signed releases, pinned dependencies and no keys left on always-online machines. It answers the last two by staying small and plain enough for one household to run, on hardware the household already owns.

## Sources

The survey's ten most useful, then the rest it cites:

1. Epoch AI, *How far can decentralized training over the internet scale?* (December 2025). <https://epoch.ai/gradient-updates/how-far-can-decentralized-training-over-the-internet-scale>
2. Borzunov et al., *Distributed Inference and Fine-tuning of Large Language Models Over The Internet* (Petals, NeurIPS 2023). <https://arxiv.org/abs/2312.08361>
3. *prima.cpp* (ICLR 2026), home clusters of everyday devices. <https://arxiv.org/abs/2504.08791>
4. Douillard et al., *DiLoCo* (2023). <https://arxiv.org/abs/2311.08105>
5. Goddard et al., *MergeKit* (2024). <https://arxiv.org/abs/2403.13257>
6. Ong et al., *TOPLOC* (ICML 2025). <https://arxiv.org/abs/2501.16007>
7. Anderson, *BOINC: A Platform for Volunteer Computing* (2020). <https://arxiv.org/abs/1903.01699>
8. Qu et al., *Prompt Inversion Attack against Collaborative Inference* (IEEE S&P 2025). <https://arxiv.org/abs/2503.09022>
9. Wüst and Gervais, *Do you need a Blockchain?* (2017). <https://eprint.iacr.org/2017/375>
10. Meshtastic, radio settings and LoRa configuration. <https://meshtastic.org/docs/overview/radio-settings>, <https://meshtastic.org/docs/configuration/radio/lora>

Also: McMahan et al., FedAvg (2017) <https://arxiv.org/abs/1602.05629>; FFA-LoRA (ICLR 2024) <https://arxiv.org/abs/2403.12313>; OpenDiLoCo (2024) <https://arxiv.org/abs/2407.07852>; INTELLECT-1 <https://arxiv.org/abs/2412.01152>; INTELLECT-2 <https://arxiv.org/abs/2505.07291>; SWARM parallelism <https://arxiv.org/abs/2301.11913>; DeDLOC <https://arxiv.org/abs/2106.10207>; Pluralis, Agora (2026 preprint) <https://arxiv.org/abs/2607.13332>; Leviathan et al., speculative decoding <https://arxiv.org/abs/2211.17192>; Chen et al., speculative sampling <https://arxiv.org/abs/2302.01318>; model soups <https://arxiv.org/abs/2203.05482>; task arithmetic <https://arxiv.org/abs/2212.04089>; TIES-merging <https://arxiv.org/abs/2306.01708>; DARE <https://arxiv.org/abs/2311.03099>; Gensyn, Verde <https://arxiv.org/abs/2502.19405>; zkLLM <https://arxiv.org/abs/2404.16109>; NVIDIA confidential computing overheads <https://arxiv.org/abs/2409.03992>; proof-of-learning spoofing <https://arxiv.org/abs/2208.03567>; AI Horde's kudos <https://dbzer0.com/blog/what-about-paid-services-on-top-of-the-ai-horde/>; Bittensor on weight copying <https://docs.learnbittensor.org/concepts/weight-copying-in-bittensor>; a study of Bittensor's subnets <https://arxiv.org/abs/2507.02951>; Douceur, *The Sybil Attack* (2002) <https://www.microsoft.com/en-us/research/publication/the-sybil-attack/>; EigenTrust (2003) <https://zoo.cs.yale.edu/classes/cs457/fall13/Eigentrust.pdf>; the Scuttlebutt protocol guide <https://ssbc.github.io/scuttlebutt-protocol-guide/>; Hypercore <https://github.com/holepunchto/hypercore>; local-first software (2019) <https://inkandswitch.com/local-first/>; Certificate Transparency, RFC 9162 <https://datatracker.ietf.org/doc/html/rfc9162>; secure aggregation (2017) <https://arxiv.org/abs/1611.04482>; Gboard's differential privacy <https://arxiv.org/abs/2305.18465>; gradient inversion (2019) <https://arxiv.org/abs/1906.08935>; Apple's Private Cloud Compute <https://security.apple.com/blog/private-cloud-compute/>; the July 2024 package attack <https://www.theblock.co/post/303547/bittensor-exploit>; the April 2024 fake-GPU attack <https://www.theblock.co/post/291315/solana-based-depin-io-net-ceo-claims-network-was-attacked-in-detailed-postmortem>.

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

A model too big for any one machine can be cut into slices of layers, each slice on a different machine, with the activations passed along (pipeline parallelism). Tools such as llama.cpp's RPC backend and exo do this on home networks (Part 3). **It buys capacity, not speed, and only on a fast wired network**: every token waits for a round trip through every slice, and round trips matter more than bandwidth. So RoverNet splits a model **only inside HOME**, only between two or three strong machines on Ethernet or Thunderbolt, only for models no single machine can hold, and preferably a mixture-of-experts model. **It never splits a model across households**, for two reasons from Part 3. llama.cpp's RPC has no authentication or encryption, so it runs only inside the household's own network, never exposed. And a slice of a model can reconstruct the prompts that pass through it. The household's largest mind could be a Mac and a PC holding one big model between them overnight.

## 3. A small mind drafts, a big mind checks (HOME, or CIRCLE for `world` signals)

**Speculative decoding**: a small fast model (on the phone, or the PiDog) guesses several tokens ahead, and the big model checks the guess in one pass, keeping what it agrees with. The answers keep exactly the big model's distribution, two to three times faster. It is Penphin's two minds as an inference trick, and the right job for small boards: the LLM630 or a phone drafts, the hub's bigger model checks.

## 4. Storage spread across machines (any ring, encrypted beyond HOME)

THE HOARD's EXTEND and REPLICA, with two additions over time: **erasure coding** (a file cut into pieces such that any k of n pieces rebuild it, so it survives several machines leaving at less cost than full copies), and **encryption at home** for every piece that leaves the house.

## 5. A word on LoRa

LoRa is the household's radio that needs no internet: a few hundred bytes at a time, slowly, with legal limits on how often a device may transmit. **It must never carry model traffic.** It is perfect for three things RoverNet needs: **beacons** (I am here; I am idle; my ledger's root hash is this), **tiny messages** between daemons nearby (the MESH routine already does this), and **the STOP**. The arithmetic in Part 3 settles everything else: a single small adapter would take a day and a half of continuous airtime. A household's STOP, broadcast over LoRa, reaches its devices even when the Wi-Fi is down. A body in the garden hears it, and so does a host whose network has failed. Beacons are rate-limited to stay far below the legal duty cycle, so the STOP always has room.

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
3. **Merge.** Adapters fine-tuned from **the same base model and tokenizer** can be combined. Merge each adapter's *full change* (the product of its two small matrices, never the two averaged separately), with a method that resolves conflicts between changes (TIES or DARE, Part 3). Then apply the **greedy rule**: a fork joins the merge only if the merged adapter scores better on the held-out test with it than without. A fork made on another base is not merged; it is redone on the shared base. The result is a candidate **RoverPrime** adapter for that skill.
4. **Show, then decide.** The candidate is demoed at the next Horizon (the FRM's demo and retro), beside the forks it came from, with one dissenting reading on the record. **People decide** whether it becomes the shared skill.
5. **Never destroy.** Every fork is kept (THE HOARD), with its lineage as PRAXIS events: which data, which base, which merge. A merge can always be reverted. *Merging, not pruning.*

**What the Reflector will not do**: merge anything trained on `home` data, accept a fork that moves the charter, or publish a merge no person has seen.

# Proof of Intelligence Work, without a chain {.t-SWARM}

The post wanted rewards for real work, validated, and a defence against fake compute. RoverNet keeps all three and drops the chain.

## The ledger

**PRAXIS is already the ledger.** Every finished job is an ARETE award, an event in the household's PRAXIS log, its id taken from the job so that it is paid once even if two hosts finish it. For work that crosses households, **both** logs record it, signed by both: a receipt in each house. The logs are append-only and hash-linked, so a rewritten entry breaks the chain of hashes after it. **Each household gossips its log's root hash** -- to its circle over the network, and in its LoRa beacons -- as the web's Certificate Transparency logs do. A household that showed one history to one friend and another to a second is caught the moment the two compare roots.

**Why that is enough.** A blockchain exists to let *strangers* who may lie agree on one history without trusting anyone, and it pays for that with energy, speed and complexity. Inside a house there is one honest clerk (the hub). Between friends there are two clerks who sign each other's receipts. Across THE COMMONS, the project's release key signs what work may be offered, and households earn trust slowly. **RoverNet never needs strangers to agree on a single global history**, because ARETE is never money: nothing is lost if two households' tallies differ by a job, and nothing can be stolen that was worth stealing.

## Checking the work, by kind

| Kind of work | How it is checked | What happens to a cheat |
|---|---|---|
| **builds** | reproducible: the hub or a second host rebuilds a sample and compares hashes (as `check_fresh_clone.py` does for the game) | reliability falls; ARETE for that job withheld |
| **conversions and renders** | the output's kind, length and a fingerprint; a sample re-run | the same |
| **storage** | random challenges: "send me bytes 4,096 to 8,192 of this file" against a hash the owner kept | the replica is moved elsewhere |
| **inference (`world`)** | **spot-checks**: a small share of questions are asked twice, on two hosts, with fixed seeds and settings, and each answer carries a TOPLOC-style fingerprint of the model's hidden activations (about 258 bytes per 32 tokens, Part 3), checked far faster than it was generated | reliability falls fast; the host is asked less |
| **any kind** | **known answers**: now and then a job whose answer the hub already knows is sent out, as SETI@home planted them in 2001 | the same |
| **skills (training)** | the Reflector re-scores the adapter on the shared test; an adapter that does not improve the score earns nothing | the adapter is kept as a fork and not merged |

**Reliability is the stake.** Each node's reliability rises slowly with checked work and falls quickly with a failed check, and THE MESH already sends work by power x reliability x free. A node that cheats is simply given less, which is the cheapest punishment there is. **Checking follows the record**, as BOINC's adaptive replication does: a new or doubtful node has a large share of its work re-run, a node with a long clean record only a small one, so checking costs little once trust is earned.

**Sybil resistance by invitation, not money.** In networks open to anyone, a cheater makes a thousand fake nodes, and without some authority to vouch for identities that is always possible (Douceur, 2002). RoverNet's authority is **the invitation**. HOME is paired by code, CIRCLE by a friend's invite (**each household may vouch for only a few others**), and COMMONS by accepted terms with reliability earned slowly from zero. A thousand fresh nodes have no reliability, so they get no work.

# Privacy and safety {.t-SWARM}

## The lines that never move

1. **Anything of a person is `home` at most.** Journals, dreams, talk, saves, a daemon's self: these never leave the household's hardware, in any ring, for any reward.
2. **Prompts that carry a person are never lent out, and a model is never split across households.** A friend's GPU may answer `world` questions only. There is no way to let another household's machine run *your* private prompt without it being able to read it. Even a single slice of a split model recovered users' prompts with about 88 percent accuracy in a 2025 study. Cryptographic private inference takes minutes per token, and trusted hardware enclaves are not on ordinary home machines. RoverNet does not pretend otherwise.
3. **Personal adapters stay home** (Part 7). A model trained on someone's life can repeat pieces of it, and shared updates can be inverted back into their training examples, so a personal adapter is treated like the life itself. Even shared skill-adapters, trained on public data, are treated as possibly leaky.
4. **Every node obeys the STOP.** A household's STOP -- from the app, the hub's button, THE ENGINE ROOM, or LoRa -- makes every one of its nodes drop its work, close its doors and begin taking its offers back (THE HOARD drains). It is **fail-safe**: a node honours any STOP signed by its household at once, and resumes only on a fresh signed command over the network, never on a radio beacon alone. No vote, no model, and no ARETE balance can delay it. **This is the post's last sentence, reversed: a mind we can always stop.**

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
- **Poisoned packages and stolen keys.** The most damaging attack on a decentralised AI network so far was a malicious software release, not broken mathematics (Part 3). DAEMONS Server and every node update only from signed releases, pin their dependencies, and keep no spending keys on always-online machines -- and since ARETE cannot be sold, there is little worth stealing.
- **The maintainers' burden.** Volunteer networks die when the people running them tire. RoverNet stays small and plain enough for one household to run, on hardware it already owns.
- **Hype.** Part 3's cautionary tales are mostly about promises outrunning delivery. This book promises a design, in rings, each one demonstrated before the next.

# The economy of ARETE {.t-SWARM}

**ARETE is the Greek word for virtue, or excellence**, and the companion's points already carry it (*Chapter X: The Zenith Framework*). In RoverNet it measures what a machine has given.

- **Earned** by checked work, once per job, at a rate per kind of work that does not pay a fast machine more for the same job, only gives it more jobs (SERVER.md 6).
- **Spent** on requests to the network beyond what the household's own machines can answer (ASK), on priority when queues are long, and on storage replicas in friends' homes.
- **A small daily allowance**, so a new host can try the network before it has given anything.
- **Never bought, never sold, never exchanged for money.** This is a design rule, not a pricing decision. The moment points can be bought, the network's incentive turns from *help* to *farm*, and Part 3's cautionary tales begin. The closest working precedent is **AI Horde**, whose kudos buy priority and may never be sold.
- **Checked from the first day.** SETI@home's leaderboard was gamed by people who were never paid a cent, and catching them cost half the project's resources in some months. Points need checking even when they are worth nothing outside the network (Part 8).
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

*Filed on 1 December 2026 by the user's choice: the household ring only, marked* ***review first***, *with RoverNet's name to be confirmed before any of it starts. The STOP is **C-724**; Windows and the Linux packages at 0.1.1 are a note on **C-547**. The rest stay proposals.*

| Proposal | Ring | Lane |
|---|---|---|
| **The household STOP reaches every node**, from the app, the hub, THE ENGINE ROOM and LoRa; every node drops its work and drains its offers | 1 | hub |
| **DAEMONS Server for Windows**, and Linux packages at 0.1.1 | 1 | hub |
| **THE CIRCLE**: a friend's computer as an encrypted REPLICA, keys kept at home | 2 | hub |
| **Receipts in both logs**: work between households recorded and signed in both PRAXIS logs | 2 | hub |
| **The type-chart benchmark**: a few hundred checkable questions from the game, kept public | 3 | game |
| **A household's nightly adapter**, on its own data, never shared | 3 | hub |
| **The Reflector's first merge**: skill-adapters scored on the benchmark, the health check and the charter, demoed at a Horizon | 3 | ops |
| **Spot-checks for lent inference**: a share of `world` questions asked twice, with fixed settings and an activation fingerprint | 4 | hub |
| **Each household's ledger root gossiped**, to its circle and in its LoRa beacons, so a split history is caught | 2 | hub |
| **Checking that follows the record**: adaptive replication and planted known answers for every kind of work | 2 | hub |
