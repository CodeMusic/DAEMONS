# 2. The three brains -- black and white, colour, and many dimensions

*DRAFT, 2026-12-05 (C-742). A context file for THE MIND'S MAP project: the code's layers by age, and how an older layer
can take over from a newer one. Like file 1, a shape to build with and never a citation. Paul MacLean's "triune brain"
(1960s-90) is the source of the three layers; neuroscience no longer reads it literally -- the layers did not stack one
on another through evolution, and reptiles have their own versions of the "newer" parts. **What survives, and what this
project uses, is the ordering of response: fast, coarse and old beneath slow, rich and new, with the fast able to
pre-empt the slow.***

## The three layers

| Layer | Parts (as the model names them) | How it perceives | The project's metaphor |
|---|---|---|---|
| **1. The reptilian brain** (oldest) | brain stem, cerebellum, basal ganglia; the threat reflex the user places here with the **amygdala** (in MacLean's own scheme the amygdala is limbic -- grouping it here by what it does, fast threat detection, is a fair reading for code) | **proto-emotions**: approach or avoid, pain or pleasure, safe or unsafe, freeze, fight, flee. Two values. | **black and white** |
| **2. The mammalian brain** (limbic system) | amygdala, hippocampus, hypothalamus, cingulate | **the classic emotions**: joy, fear, anger, sadness, disgust, surprise, attachment, play, grief -- richer, social, remembered | **colour** |
| **3. The human brain** (neocortex) | the cerebral cortex, the prefrontal cortex above all | **reasoning, abstraction, representation**: a feeling *about* a feeling, a plan, a story, a self that can be held at a distance | **many dimensions** -- the same colours placed in a space of context |

Each layer re-represents what the one beneath it gives it, in more dimensions: a two-valued signal, then a palette,
then a palette placed in time, meaning and self.

## Override: the old layer can take the wheel

The layers are not a chain of command. **A strong enough signal from below narrows or switches off the layer above.**
The user's example is the clearest one:

| How strong / how threatened | Which layer is reading the body | The same arousal is felt as |
|---|---|---|
| Safe, with room to think | cortex (3) | **excitement** -- a complex, chosen reading: *this matters and I want it* |
| A strong emotion compromises the cortex | limbic (2) | **anticipation** / **agitation** -- *something is coming*, felt as colour without the story |
| Threatened | reptilian (1) | **anxiety**, then **raw fear** -- *unsafe*, black and white |

**A word for the middle rung**: the user asked for one. **AROUSAL** is the field's own word for the shared bodily
state underneath all three (heart, breath, alertness), which the higher layers then *label*. This is the two-factor
theory of emotion (Schachter and Singer, 1962), and the basis of "anxiety reappraisal" (Brooks, 2014: telling yourself
"I am excited" before a stressful task measurably helps). So a cleaner ladder might be: **excitement** (cortex labels it)
-> **agitation** or **alarm** (limbic, coloured but unlabelled) -> **fear** (reptilian, black and white), with
**arousal** as the one signal all three are reading.

What this gives the code:

1. **One body signal, read three ways.** A daemon's raw state (the CFM's *feedback*, bible 0.3) is one number or a few;
   each layer reads it at its own resolution.
2. **A gate on the top layer.** Above a threshold, the cortex's reading is suspended and the lower layer's coarser one
   wins -- the daemon goes from "excited" to "uneasy" to "afraid" with no new information, only more intensity.
3. **Recovery runs the other way, slowly.** The fast layer switches on in a moment; the cortex's reading comes back only
   once the signal falls -- which is what makes a daemon's mood believable rather than a dial.
4. **The safety layer is the oldest one.** DAEMONS EMBODIED already does this: STOP is a reflex outside any model, and
   the reflexes and the "low road" act with no model by design (`embodied/CLAUDE.md`; B-15, B-17). That is layer 1, and it
   pre-empts every layer above it -- exactly as the model says it should.

## How the three brains and the two hemispheres fit together

They are two different axes, and both can hold at once:

- **The hemispheres are sideways** (file 1): two ways of processing the same material, REASON and INSTINCT, joined by
  the corpus callosum.
- **The three brains are vertical**: three ages of response, each able to pre-empt the one above.
- **Only the newest layer is clearly two-sided.** The reptilian layer is mostly one shared core (the brain stem, the
  reflexes); the limbic layer has two sides that differ less; the cortex is where the two hemispheres differ most. So in
  code: **a shared stem at the bottom, two halves above it, widening as they rise.**

## Open, for the project to settle

1. Which of today's modules is layer 1 (reflex, no model), layer 2 (feeling, a small fast model or a rule), layer 3
   (reasoning, the larger models)? THE BRAIN's rings and modes (`signal.ts`) may already be half of this.
2. Where does the daemon's feeling live today, and is it one signal read three ways or three separate numbers?
   (Feelings decay to neutral, C-120, built; a feeling as the gap from the expected, C-653 / C-713, waiting for review.)
3. Is override a rule in code (a threshold) or a behaviour of the models (a prompt that narrows)? The first is testable.
