# Preface {#preface .unnumbered}

## To the Student {#to-student}

In computing, a stream is data read as it arrives: not a file fetched whole and then opened, but a sequence taken a
piece at a time, in order, while more is still on its way. The STREAM this book is built around is a broadcast of
that kind. It carries one presenter, the TUTOR, and a short lecture for each MARK and each ROOT. A lecture is offered
only to someone who already holds the thing it explains, so the list grows as its listener does.

The lectures are brief on purpose. Each fits on two screens and ends with something to do. This book keeps every one
of them, word for word, and then does what a broadcast cannot. It explains the idea underneath each lecture, reports the research behind it, and marks the places where the
evidence is more complicated than two screens can hold.

It is a companion volume to *Principles of Mind*, the textbook of Callow School, and refers to it often. That book
follows a piece of information through a mind. This one follows a learner.

## What This Book Teaches {#what-it-teaches}

**Part One** takes the MARKS. There are eight, and a MARK certifies something that can be measured from outside. Read in
order, the eight lectures follow how a learner is built and judged, from the record it is given to the gap between
what it was asked for and what was meant. Each idea applies to a person and to a machine alike.

**Part Two** takes the ROOTS. A ROOT is something a person arrives at themselves; nothing hands one over. Each chapter takes the practice a lecture describes, such
as stopping for a breath or going back to mend what broke, and reports what is known about it. Each ROOT is drawn on a part of the brain, and each chapter begins there.



## How to Use This Book {#how-to-use}

Every chapter has the same parts.

- **Where the lecture comes from.** For a MARK: its city, its leader, and the virtue that leader stands for. For a
  ROOT: the part of the brain it is drawn on, and nothing about where.
- **Learning objectives.** What you should be able to do afterwards.
- **The lecture,** quoted exactly as the TUTOR gives it. The text explains it; the lecture is the thing to keep.
- **Key terms** are in **bold** where they are defined, listed at the end of the chapter, and defined again in the
  Glossary.
- **Research Spotlight** boxes describe one study in detail.
- **Try It** boxes give a short exercise.
- **A Closer Look** boxes mark where the evidence is contested, or where a popular version goes further than the
  research does.
- **Chapter review.** A summary, key terms, review questions and further reading.

::: {.box .caution}
[A Note on the Lectures]{.bh}
The lectures are quoted from the game exactly as they are written in the build, and like every word in the game they
are DRAFT. The TUTOR speaks to a player about daemons, battles and routes; this book takes each idea out into the
wider world and says no more about the game than the lectures do. Where a lecture simplifies, the text says so and
gives the fuller account.
:::


# Part One: The MARKS {#part-one .unnumbered}

A MARK is won, and it certifies something that someone else can check. That is its strength and its limit. The eight
chapters of this Part are about things that can be checked: whether a record reads the same twice, whether an error
is falling, whether a learner does as well on new cases as on old ones.

All eight ideas were worked out twice: by people studying how animals and humans learn, and by people building
machines that learn. The two histories borrowed from each other constantly, and this Part tells them side by side.


# The SLATE MARK: The Record {#slate}

::: origin
[Where the Lecture Comes From]{.bh}
The SLATE MARK is won in SLATE CITY. Its leader is CAIRN, who stands for DILIGENCE.
:::

::: objectives
[Learning Objectives]{.bh}

1. Explain what a representation is, and why a learner works on the record and never on the thing.
2. Describe how measurements can separate things that look alike.
3. Explain what a record leaves out, and why a measurement must be shown to mean what it claims.
:::

{{lecture mark 1}}

A **record** is a description that stays the same between one reading and the next. The lecture gives the reason for
cutting one into stone: it "has to hold still" while people disagree about it. Science rests on the same
requirement: a finding that a stranger cannot read the same way cannot be checked.

## 1.1 A Row of Numbers {#row-of-numbers}

The oldest surviving records are accounts: tallies of grain and livestock. From the beginning, to record a thing was to choose a few of its properties and set
them down.

A **representation** is that choice made systematic: a scheme for describing things, together with the rules for
reading it. David Marr (1982) observed that any representation makes some information explicit and pushes the rest
into the background. Arabic numerals make explicit how a number breaks down into powers of ten. Roman numerals make
arithmetic hard, multiplication above all, which is why long multiplication is taught in one and not the other. The number is the same. The record differs, and so does
what can be done with it.

A learning system receives only a representation. A model does not meet a flower, a face or a sentence; it meets
a list of numbers, a **feature vector**, with one number for each measured property. Everything it will ever learn
about the thing must be in that row.

{{diagram record | **Figure 1.1** A picture and a record: two irises a visitor might take for the same flower, and the four measurements kept of each. The values are typical of the two species.}}

::: {.box .spotlight}
[Research Spotlight · Fisher's Irises]{.bh}
Ronald Fisher (1936) analysed measurements that the botanist Edgar Anderson had made of 150 iris flowers, fifty from
each of three species. Each flower was recorded as four numbers: the length and width of a sepal and of a petal.
Fisher used them to show how to find the weighted combination of measurements that best separates two groups. One species stands apart on its petals alone. The other
two overlap on every measurement taken singly and are told apart, imperfectly, only by combining all four.
:::

People hold representations too: asked whether two drawn shapes are the same shape turned, they take longer the
greater the angle between them, as if rotating an inner model (Shepard & Metzler, 1971). 

## 1.2 What the Page Leaves Out {#page-leaves-out}

The lecture says that, as far as the record goes, the page is all there is. The qualification matters. S. S. Stevens
(1946) pointed out that numbers on a page are not all numbers of the same kind. A **scale of measurement** may only
name (a jersey number), only rank (first, second, third), mark equal intervals (degrees Celsius), or support ratios
(kilograms). Averaging jersey numbers is arithmetic, and it is meaningless.

A second question is whether a number measures what its label says. Cronbach and Meehl (1955) called the evidence
that it does **construct validity**.

::: {.box .tryit}
[Try It]{.bh}
Choose two objects that look alike, such as two mugs. Describe each with five numbers of your own choosing, and
give a friend only the two rows. If they cannot tell which is which, change the measurements, not the objects.
:::

::: {.box .caution}
[A Closer Look · The Record Is Not the Thing]{.bh}
"A map is not the territory it represents," wrote Alfred Korzybski in 1933. A record can be exact about everything it
holds and silent about what decides the outcome. The lecture's advice, to read the page again when surprised, is
sound whenever the answer was written down. When it was not, the page needs another column.
:::

:::: review
### Chapter Summary {#slate-summary}

- A record must hold still to be checked; a representation chooses what is written and so what can be done (1.1).
- A learning system works only on the record: a row of numbers for each thing (1.1).
- Numbers differ in kind, and a measurement must be shown to mean what it is named for (1.2).

### Key Terms {#slate-terms}

::: terms
**construct validity** (1.2) · **feature vector** (1.1) · **record** (intro) · **representation** (1.1) · **scale of
measurement** (1.2)
:::

### Review Questions {#slate-questions}

::: questions
1. Using Marr's example of numerals, explain how two representations of one thing can differ in usefulness.
2. Why could no single measurement separate two of Fisher's three species, and what did?
3. Give an example of a number that is recorded accurately and does not measure what its label claims.
:::

### Further Reading {#slate-reading}

::: reading
Marr, D. (1982). *Vision: A computational investigation into the human representation and processing of visual
information.* W. H. Freeman.
:::
::::


# The SLOPE MARK: Small Steps Downhill {#slope}

::: origin
[Where the Lecture Comes From]{.bh}
The SLOPE MARK is won in DOLDRUM CITY. Its leader is BASIN, who stands for CHASTITY.
:::

::: objectives
[Learning Objectives]{.bh}

1. Describe gradient descent, and why learning proceeds by small steps.
2. Describe the shape of a human learning curve.
3. Explain plateaus and local minima.
:::

{{lecture mark 2}}

The lecture makes two claims: that improvement comes by "the smallest step" taken downhill, repeatedly, and that
there is no single decisive occasion, only many small ones. The first is the central method of machine learning.
The second is one of the oldest findings about human skill.

## 2.1 Downhill {#downhill}

Suppose every possible setting of a system is given a single number saying how badly it performs: its error, or
loss. Picture the settings laid out as a landscape with the error as its height. Learning is then a matter of
reaching low ground. In 1847 the French mathematician Augustin-Louis Cauchy described a way of doing so without a
map: from wherever you stand, find the direction in which the ground falls most steeply, take a short step that way,
and repeat. The direction of steepest change is the gradient, and the method is **gradient descent**.

{{diagram descent | **Figure 2.1** Gradient descent on a simple error curve. Each step is proportional to the slope, so the steps shorten as the ground levels. The shallower hollow on the right is a local minimum.}}

The size of each step is set by the **learning rate**. Too large, and the system leaps across the valley and may
climb the far side; too small, and it arrives late.
Robbins and Monro (1951) showed that descent still works when each reading of the slope is noisy, as it is when taken from
one example at a time, provided the steps shrink. This is **stochastic gradient descent**.

A network has many layers of connections. Rumelhart, Hinton and Williams (1986) showed how to pass the error
backward through them so that every connection receives its share of the blame, a procedure called
**backpropagation**. Nearly every large model in use today is trained by it, in millions of tiny steps.

## 2.2 Two Hundred Small Fights {#small-fights}

Human skill follows a curve of the same character. Newell and Rosenbloom (1981) gathered measurements of
practice from many tasks, among them factory work in which operators were still getting faster after millions of
repetitions, and proposed the **power law of
practice**: the time a task takes falls steeply at first and ever more gently afterwards, without a sudden jump at
any point.

::: {.box .spotlight}
[Research Spotlight · The Telegraphers' Plateau]{.bh}
William Bryan and Noble Harter (1899) tested telegraph operators week by week as they learned to receive Morse code.
Speed did not rise smoothly. It rose, stayed level for weeks, and rose again. They proposed that an operator masters
letters, then words, then phrases, and that each **plateau** is a period in which one level of habit becomes
automatic enough to support the next. Later researchers did not always find the plateaus, but the study gave the
language its word for progress that has stalled without stopping.
:::

::: {.box .tryit}
[Try It]{.bh}
Choose a small task you can time, such as writing the alphabet backwards. Do it twenty times and plot the times.
Expect a steep early fall, a long shallow tail, and some attempts worse than the one before. Which single attempt
was the big one?
:::

::: {.box .caution}
[A Closer Look · Downhill to Where?]{.bh}
Descent finds low ground, not necessarily the lowest. A hollow from which every step leads up is a **local
minimum**, and a method that only goes downhill stays in it. For human learning the smooth power curve is itself disputed: Heathcote, Brown and
Mewhort (2000) showed that it can arise from averaging many learners whose individual curves follow a different law.
Chapter 7 returns to what a little randomness can do for a search that is stuck.
:::

:::: review
### Chapter Summary {#slope-summary}

- Gradient descent improves a system by repeated short steps in the direction of steepest fall in error; the
  learning rate sets their size (2.1).
- Backpropagation gives every connection in a layered network its share of the error (2.1).
- Human skill improves steeply and then ever more gently, with plateaus but no single decisive moment (2.2).

### Key Terms {#slope-terms}

::: terms
**backpropagation** (2.1) · **gradient descent** (2.1) · **learning rate** (2.1) ·
**local minimum** (2.2) · **plateau** (2.2) · **power law of practice** (2.2) · **stochastic gradient descent** (2.1)
:::

### Review Questions {#slope-questions}

::: questions
1. Describe one step of gradient descent in words. What happens if the learning rate is too large?
2. What did Bryan and Harter propose was happening during a plateau?
3. Why does a falling error not show that a system has found the best available answer?
:::

### Further Reading {#slope-reading}

::: reading
Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep learning.* MIT Press.
:::
::::


# The SENSE MARK: Reading What Is Shown {#sense}

::: origin
[Where the Lecture Comes From]{.bh}
The SENSE MARK is won in ARDOR CITY. Its leader is GAUGE, who stands for CHARITY.
:::

::: objectives
[Learning Objectives]{.bh}

1. Distinguish what a perceiver is shown from what it expects.
2. Explain how signal detection theory separates sensitivity from the criterion.
3. Describe situation awareness, and where it most often fails.
:::

{{lecture mark 3}}

The lecture asks what is on the screen "right now", and separates it sharply from what happened a moment ago. The
distinction is the beginning of the study of **perception**: the process by which a system turns incoming signals
into a description of the present state of things.

## 3.1 Shown and Expected {#shown-and-expected}

A perceiver never starts from nothing. Hermann von Helmholtz argued in the nineteenth century that perception is a
kind of inference, in which present signals are interpreted in the light of past experience (*Principles of Mind*,
7.1). Usually this helps. It also means that what is expected can be reported in place of what is shown.

::: {.box .spotlight}
[Research Spotlight · The Red Six of Spades]{.bh}
Jerome Bruner and Leo Postman (1949) flashed playing cards at people for a fraction of a second and asked them to
name each one. A few had been printed with the colours reversed: a red six of spades, a black four of hearts.
Ordinary cards were named after very short exposures. The altered cards needed much longer ones, and until then
people confidently named them as normal, calling the red six of spades a six of hearts or a six of spades. They were
answering from what a card usually is, not from the one in front of them.
:::



## 3.2 Detecting and Deciding {#detecting}

To report that something is present is two acts, not one. **Signal detection theory**, developed by Wilson Tanner
and John Swets (1954) from wartime work on radar, separates them. **Sensitivity** is how well the perceiver can tell
signal from background at all. The **criterion** is how much evidence the perceiver demands before saying yes.

{{diagram detection | **Figure 3.1** Signal detection. The same evidence can arise from background alone or from a signal. Moving the criterion trades misses for false alarms; only greater sensitivity reduces both.}}

A cautious criterion gives few false alarms and many misses; a lax one gives the reverse. Neither changes how
much the perceiver can actually see. When a signal was missed, the theory asks a precise
question: was it too faint, or was the bar for noticing set too high?

In work on pilots, Mica Endsley (1995) defined **situation awareness** at three levels: perceiving the elements of
the current situation, comprehending what they mean, and projecting what will happen next. When Jones and Endsley
(1996) classified errors in aviation incident reports, roughly three quarters were at the first level. The largest
single group were cases where the information was available and nobody looked at it. The lecture's claim that most
losses are "unread screens" sits close to that finding.

::: {.box .tryit}
[Try It]{.bh}
Before your next small decision, at a road crossing or a shop shelf, say three things you can see. Not what you
remember or expect: what is there. Notice how often one of them is something you would have acted without.
:::

::: {.box .caution}
[A Closer Look · Do Checklists Work?]{.bh}
Naming what is in front of you before acting is the principle of the checklist. Haynes and colleagues (2009)
introduced a short spoken checklist in operating theatres at eight hospitals and reported that
complications and deaths fell by more than a third. When the same checklist was required across a whole Canadian
province, Urbach and colleagues (2014) found no significant improvement. The difference is usually put down to use:
read aloud by people who look, or ticked by people who do not. A habit of naming helps only while it is a habit of
looking.
:::

:::: review
### Chapter Summary {#sense-summary}

- Perception interprets present signals through past experience, so the expected can be reported in place of the
  shown (3.1).
- Signal detection theory separates sensitivity from the criterion; moving the criterion trades misses against
  false alarms (3.2).
- Most recorded failures of situation awareness are failures of perception, and the commonest is not looking at
  information that was available (3.2).

### Key Terms {#sense-terms}

::: terms
**criterion** (3.2) · **perception** (intro) · **sensitivity** (3.2) · **signal detection theory**
(3.2) · **situation awareness** (3.2)
:::

### Review Questions {#sense-questions}

::: questions
1. What did observers report when shown a red six of spades briefly, and what does that show about perception?
2. A lookout misses a signal. What two explanations does signal detection theory distinguish?
3. Name Endsley's three levels of situation awareness. At which did most recorded errors occur?
:::

### Further Reading {#sense-reading}

::: reading
Gawande, A. (2009). *The checklist manifesto: How to get things right.* Metropolitan Books.
:::
::::


# The FIT MARK: Exactly Is Not Well {#fit}

::: origin
[Where the Lecture Comes From]{.bh}
The FIT MARK is won in VERDIGRIS CITY. Its leader is TRELLIS, who stands for KINDNESS.
:::

::: objectives
[Learning Objectives]{.bh}

1. Define generalisation and overfitting.
2. Describe the trade-off between bias and variance, and the use of held-out data.
3. Describe the evidence that varied practice transfers better.
:::

{{lecture mark 4}}

The TUTOR's mistake has a name in every field that studies learning. A learner is not trained in order to do well on
its training. It is trained in order to do well afterwards, on cases it has not met. That later performance is
**generalisation**, and the lecture's sentence, that exactly is not the same as well, is the shortest statement of
the problem.

## 4.1 Fitting the Points and Fitting the World {#fitting}

Any set of examples contains two things mixed together: the pattern that will hold next time, and the accidents of
this particular set. A flexible enough learner can match both. **Overfitting** is what happens when it does: the
accidents are learned as if they were the pattern, error on the training examples falls toward zero, and error on
new examples rises.

{{diagram fit | **Figure 4.1** Three fits to the same ten points: too simple to follow the trend; following the trend and missing several points slightly; and passing through every point, which would predict a new point badly.}}

Geman, Bienenstock and Doursat (1992) set out the dilemma. A learner that is too rigid makes the same mistake
whatever data it sees: that is **bias**. A learner that is too flexible gives a different answer for every sample it
is shown: that is **variance**. Reducing one tends to raise the other. The practical remedy is never to judge a
learner on the examples it trained on. Some are kept back as a test set, or the data are divided so that every
part takes a turn at being kept back, a method called **cross-validation**.

Even a held-back set tests only cases drawn from the same place as the training; a route never walked is a harder
test.

## 4.2 Training Where You Do Not Usually Go {#varied}

For people the same question is called **transfer**. Thorndike and Woodworth (1901) trained adults to estimate the
areas of rectangles and found that the skill carried over only weakly to other shapes. Later work showed how to practise so that more of it travels.

::: {.box .spotlight}
[Research Spotlight · The Distance Nobody Practised]{.bh}
Kerr and Booth (1978) had eight-year-old children toss beanbags at a target without watching the throw land. One
group practised only from three feet. The other practised from two feet and from four, and never from three. Both
groups were then tested from three feet. The children who had never thrown from that distance were the more
accurate. Practice across a range seems to build a general rule relating
effort to outcome, where practice at one point builds a single response.
:::

Varied practice has a cost, and the cost is what makes it easy to avoid. Rohrer and Taylor (2007) had students
practise several types of mathematics problem either one type at a time or shuffled together. The shuffled group
scored lower during practice and far higher a week afterwards. Practice that feels smooth is fitting the session. Practice that feels rough is more often
fitting the world.

::: {.box .tryit}
[Try It]{.bh}
Take a skill you practise in one setting: a piece always played at one tempo, a throw always taken from one spot.
Change one condition and try again. The size of the drop measures how much of the skill belonged to the setting.
:::

::: {.box .caution}
[A Closer Look · When Exact Fits Generalise Anyway]{.bh}
The classical picture says that a model able to fit its training data perfectly should generalise poorly. Very
large networks do not obey it. Zhang and colleagues (2017) showed that standard networks can memorise images
labelled at random, so they are flexible enough to overfit, yet they generalise well on real labels. Belkin and
colleagues (2019) described a "double descent": as a model grows, test error falls, rises as the classical account
predicts, and then falls again. Why is not settled. The lecture's rule holds where it was stated: for a learner
shaped against one kind of opponent.
:::

:::: review
### Chapter Summary {#fit-summary}

- Overfitting is learning the accidents of the training examples as if they were the pattern; it shows as low
  training error and high error on new cases (4.1).
- Bias and variance trade against each other; held-out data and cross-validation estimate generalisation (4.1).
- Practice on varied and mixed cases feels worse and transfers better than practice on one case (4.2).

### Key Terms {#fit-terms}

::: terms
**bias** (4.1) · **cross-validation** (4.1) · **generalisation** (intro) · **overfitting** (4.1) ·
**transfer** (4.2) · **variance** (4.1)
:::

### Review Questions {#fit-questions}

::: questions
1. Why is a learner's error on its own training examples a poor guide to how it will perform later?
2. Describe Kerr and Booth's two groups and the result. How does it parallel the use of a test set?
3. What is "double descent", and which classical expectation does it complicate?
:::

### Further Reading {#fit-reading}

::: reading
Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The elements of statistical learning* (2nd ed.). Springer.
:::
::::


# The SKEW MARK: What It Was Fed {#skew}

::: origin
[Where the Lecture Comes From]{.bh}
The SKEW MARK is won in LURID CITY. Its leader is TILT, who stands for TEMPERANCE.
:::

::: objectives
[Learning Objectives]{.bh}

1. Explain how the selection of examples shapes a learner without anyone intending it.
2. Describe sampling bias, with a historical example.
3. Describe the evidence that models reproduce the skew of their data.
:::

{{lecture mark 5}}

The lecture calls itself uncomfortable, and its discomfort is exact. A learner is shaped by what it meets. If what it
meets leans one way, the learner will lean that way too, and no one need have meant it. "Nobody tampered with it,"
the TUTOR says. That is the difficult part: the cause is not an act but a diet.

## 5.1 One Diet {#one-diet}

Statisticians call a distribution **skewed** when it is lopsided, with a long tail on one side. In a skewed distribution the usual summaries come apart: the most
common value, the middle value and the average are three different numbers, and each tells a different story.

{{diagram skew | **Figure 5.1** A skewed distribution. The peak (the mode), the middle (the median) and the average (the mean) fall in different places.}}

A set of examples is a sample, and **sampling bias** is a systematic difference between the sample and the world
it is supposed to stand for. In 1936 an American weekly magazine posted ten million mock ballots for that year's
presidential election, received more than two million back, and forecast a comfortable win for the challenger. The
sitting president won all but two states. The addresses had come from telephone books and car registrations, in a
year when both marked a household as well off, and the people who troubled to reply differed again from those who
did not (Squire, 1988). Two million answers could not repair a lean in who was asked.

::: {.box .spotlight}
[Research Spotlight · Kittens and Stripes]{.bh}
Colin Blakemore and Grahame Cooper (1970) raised kittens in the dark, except for a few hours each day spent inside a
tall cylinder painted with stripes: vertical for some kittens, horizontal for others. Months later they recorded
from cells in the visual cortex. In a normally raised cat such cells, taken together, respond to edges at every
angle. In these cats most cells preferred the orientation the animal had lived with, and few responded to the
orientation at right angles to it. Nothing had been done to the cats' brains. They had been shown one kind of
world. Later studies found the effect less complete than first reported, without overturning it.
:::

## 5.2 What the Data Leaves in the Model {#leaves-in-model}

A trained model is a summary of its training data, lean included. Buolamwini and Gebru (2018) tested commercial
systems that classify faces by gender. Error rates were under one per cent for lighter-skinned men and as high as
about a third for darker-skinned women; the standard collections of faces used in the field were made up
overwhelmingly of lighter-skinned ones. Caliskan, Bryson and Narayanan (2017) found that a model of word meanings learned from
ordinary text reproduces the associations between groups of people and pleasant or unpleasant words that
psychologists measure in human readers. In each case the system had learned what it was shown, accurately.



::: {.box .tryit}
[Try It]{.bh}
List the last ten sources from which you learned about a subject you care about, and mark where each came from.
If most of the marks match, you have found your diet. Add one source from outside it and note what it says that
the others never did.
:::

::: {.box .caution}
[A Closer Look · No Diet Is Neutral]{.bh}
It is tempting to conclude that the cure is unbiased data. There is no such thing. Every sample is taken from
somewhere, and a learner with no leanings at all could not generalise beyond the examples it had seen: some prior
preference is what makes learning possible. The same holds for the science. Henrich, Heine and Norenzayan (2010)
pointed out that most participants in behavioural research come from a narrow range of societies, which they called
WEIRD: Western, educated, industrialised, rich and democratic. That includes many studies cited in this book. The
useful question is not whether a learner has a lean but which one, and whether anyone looked.
:::

:::: review
### Chapter Summary {#skew-summary}

- In a skewed distribution the peak, the middle and the average differ; a learner knows best what it met most
  (5.1).
- Sampling bias distorts a sample however large it is (5.1).
- Brains and models both take on the lean of their experience; no learner is without one, so the lean must be
  looked for (5.1, 5.2).

### Key Terms {#skew-terms}

::: terms
**sampling bias** (5.1) · **skewed distribution** (5.1)
:::

### Review Questions {#skew-questions}

::: questions
1. Why did more than two million replies fail to predict the 1936 election?
2. What did Blakemore and Cooper's kittens show about experience and the developing brain?
3. Explain why "use unbiased data" is not a complete answer to the problem this chapter describes.
:::

### Further Reading {#skew-reading}

::: reading
O'Neil, C. (2016). *Weapons of math destruction: How big data increases inequality and threatens democracy.* Crown.
:::
::::


# The FRAME MARK: What the Frame Leaves Out {#frame}

::: origin
[Where the Lecture Comes From]{.bh}
The FRAME MARK is won in BRAZEN CITY. Its leader is MATTE, who stands for FORGIVENESS.
:::

::: objectives
[Learning Objectives]{.bh}

1. Explain how the presentation of a problem limits the solutions considered.
2. Describe attention in a model, and what a context window is.
3. Describe the evidence that people overlook what a presentation leaves out.
:::

{{lecture mark 6}}

Every situation holds more than can be attended to, so something must choose. The lecture's point is that the
choosing is usually done before the thinking starts, by whatever set out the options. A **frame** is the part of a
situation that a presentation puts in view. *Principles of Mind* (6.1) showed that the wording of a choice changes
which option is taken. This chapter concerns the earlier step: which options appear at all.

## 6.1 The Menu and the Situation {#menu}

Karl Duncker (1945) handed people a candle, a book of matches and a box of drawing pins, and asked them to fix the
candle to a wall. The solution is to empty the box, pin it to the
wall and stand the candle in it. When the pins were handed over inside the box, far fewer people found it than when
the box lay empty beside them. Presented as a container, the box was not seen as a shelf. Duncker called this
**functional fixedness**.



::: {.box .spotlight}
[Research Spotlight · The Pruned Tree]{.bh}
Fischhoff, Slovic and Lichtenstein (1978) showed people a diagram of the reasons a car might fail to start, drawn
as a tree with a branch for each kind of fault and a last branch marked "all other problems". Some saw the whole
tree. Others saw a version with several branches cut off. Had they noticed what was missing, they should have judged
"all other problems" far more likely. They judged it only a little more likely, and experienced mechanics did
scarcely better than students. What the diagram omitted was, for practical purposes, out of mind.
:::

## 6.2 What a Model Attends To {#model-attends}

Machine learning met the same limit and gave it the same name. Early translation models squeezed a whole sentence
into one fixed list of numbers before producing a word of output. Bahdanau, Cho and Bengio (2015) let the model
instead look back over the input at every step and weigh each word by its relevance to the word being produced. They
called the mechanism **attention**. Vaswani and colleagues (2017) built a network from attention alone, and that
design underlies most large language models now.

{{diagram window | **Figure 6.1** A context window. The model can weigh anything inside the bracket. What lies outside does not count for less: for that step it does not exist.}}

Such a model has a **context window**: the span of text it can attend to at once. Within the window, attention
decides what counts. Outside it, nothing can. A model asked a question whose answer was never placed in its window
is in the position of Fischhoff's mechanics, and usually answers anyway.

::: {.box .tryit}
[Try It]{.bh}
Draw nine dots in three rows of three. Join all nine with four straight lines without lifting the pencil. If you
are stuck, ask what rule you have been obeying that nobody stated.
:::

::: {.box .caution}
[A Closer Look · Can We Read a Model's Attention?]{.bh}
Attention weights can be drawn as a picture of which words a model "looked at", and such pictures are often offered
as explanations of its answers. Jain and Wallace (2019) showed that very different weights can lead a model to the
same output, and concluded that the weights do not explain the decision. Wiegreffe and Pinter (2019) replied that
this depends on what an explanation is asked to do, and that the weights carry real information. The dispute is
unresolved. A frame shows where something looked, not why it chose.
:::

:::: review
### Chapter Summary {#frame-summary}

- The way a problem is presented limits which solutions are considered (6.1).
- People judge as if what is shown were complete, and seldom notice what has been cut away (6.1).
- A model attends within a context window; what lies outside the window cannot inform its answer (6.2).

### Key Terms {#frame-terms}

::: terms
**attention (in a model)** (6.2) · **context window** (6.2) · **frame** (intro) · **functional
fixedness** (6.1)
:::

### Review Questions {#frame-questions}

::: questions
1. In Duncker's candle problem, why did handing over the pins inside the box make the solution harder to find?
2. What should people shown the pruned fault tree have done, and what did they do?
3. Explain the difference between information a model weighs lightly and information outside its context window.
:::

### Further Reading {#frame-reading}

::: reading
Kahneman, D. (2011). *Thinking, fast and slow.* Farrar, Straus and Giroux.
:::
::::


# The HEAT MARK: The Roll {#heat}

::: origin
[Where the Lecture Comes From]{.bh}
The HEAT MARK is won on QUICKSILVER ISLAND. Its leader is ANNEAL, who stands for HUMILITY.
:::

::: objectives
[Learning Objectives]{.bh}

1. Explain what temperature means in a search and in a model's output.
2. Describe simulated annealing, and exploring against exploiting.
3. Describe the planning fallacy and its remedy.
:::

{{lecture mark 7}}

The same action, repeated, does not give the same result. The lecture names the fact ("It rolls") and draws from it
a rule about plans. Both halves have a long history: chance as something a system can use, and chance as something
a planner must leave room for.

## 7.1 Hot and Cold {#hot-and-cold}

Chapter 2 ended with a search stuck in a hollow from which every step leads up. A smith knows a remedy. Metal heated and then cooled slowly is less brittle than metal cooled fast: while hot,
its atoms move freely enough to escape poor arrangements, and slow cooling lets them settle into good ones. This is
annealing. Kirkpatrick, Gelatt and Vecchi (1983) turned it into a method of search, **simulated annealing**. The search is given a **temperature**.
While it is high, a step that makes things worse is often accepted; as it is lowered, such steps are accepted less
and less, until only improvements are. Early wandering finds the right region. Late caution finds its floor.

Any learner that acts faces the same choice at every turn: to **exploit** the best option it knows, or to
**explore** one it knows less about (Sutton & Barto, 2018). A system that never explores cannot discover that its
favourite is second best.

{{diagram heat | **Figure 7.1** One set of scores at three temperatures. Cold, almost all the probability goes to the top-scoring option; hot, the choice approaches an even draw.}}

Language models use the word in the same sense. A model assigns a score to each possible next word, and the scores
are turned into probabilities. Dividing the scores by a temperature before that step sharpens or flattens the result. Cold, the model nearly always gives its single most probable continuation.
Hot, it ranges more widely and errs more often. Which is wanted depends on
whether the task rewards reliability or variety.

## 7.2 Planning for the Ordinary Roll {#ordinary-roll}

People know that outcomes vary and plan as though they did not. Kahneman and Tversky (1979) named the **planning
fallacy**: the tendency to forecast from the case in which everything goes as intended.

::: {.box .spotlight}
[Research Spotlight · When Will It Be Finished?]{.bh}
Buehler, Griffin and Ross (1994) asked university students close to finishing a thesis to predict when they would
hand it in. Fewer than a third finished by the date they named, and on average the work took about three weeks
longer. Asked also when they would finish if everything went as badly as it could, fewer than half finished by that
date. In later studies in the same paper, students thinking aloud as they forecast spoke mostly of their plan for
the steps ahead. Few mentioned how long their own past projects had taken.
:::

The remedy Kahneman and Tversky proposed is to set the plan aside and look at the **base rate**: how long have
tasks of this kind actually taken? The base rate already contains the bad rolls. A plan built on it has what the
lecture calls room.

::: {.box .tryit}
[Try It]{.bh}
Before your next piece of work, write down three finishing times: if all goes well, if it goes as usual, and if it
goes badly. Afterwards, note which was closest. Most people find their "usual" was their best case under another
name.
:::

::: {.box .caution}
[A Closer Look · Is There a Hot Hand?]{.bh}
For thirty years the standard example of seeing pattern in chance was the "hot hand". Gilovich, Vallone and Tversky
(1985) analysed basketball records and found no sign that a player who had just scored was more likely to score
again, though players and spectators were sure of it. Then Miller and Sanjurjo (2018) found a subtle bias in the
method: in any finite run of shots, those that follow a streak of hits are, by arithmetic alone, more likely to be
misses than the overall rate suggests. Corrected for that, the original data show a modest hot hand after all.
Chance is hard to reason about, for experts too, and in both directions.
:::

:::: review
### Chapter Summary {#heat-summary}

- A search at high temperature accepts some worse steps and so escapes poor solutions; cooled slowly, it settles
  into good ones (7.1).
- Temperature in a model's output trades reliability against variety (7.1).
- Plans are habitually built on the best case; forecasting from the base rate leaves room for ordinary variation
  (7.2).

### Key Terms {#heat-terms}

::: terms
**base rate** (7.2) · **explore and exploit** (7.1) · **planning fallacy** (7.2) · **simulated annealing** (7.1) ·
**temperature** (7.1)
:::

### Review Questions {#heat-questions}

::: questions
1. Why does simulated annealing begin hot and end cold, and not the reverse?
2. What happens to a model's choice of next word as its temperature is raised?
3. What did students' worst-case forecasts reveal about how they made their predictions?
:::

### Further Reading {#heat-reading}

::: reading
Sutton, R. S., & Barto, A. G. (2018). *Reinforcement learning: An introduction* (2nd ed.). MIT Press.
:::
::::


# The TRUE MARK: Said and Meant {#true}

::: origin
[Where the Lecture Comes From]{.bh}
The TRUE MARK is the last of the eight. It is won in CALLOW CITY, the home of the school whose Faculty helped to
write this book.
:::

::: objectives
[Learning Objectives]{.bh}

1. Distinguish what an instruction says from what its author means.
2. Explain how a measure used as a target comes apart from its purpose.
3. Describe one approach to building systems that pursue an intended goal.
:::

{{lecture mark 8}}

The lecture promises to be brief and turns on one distinction: doing what was said, and doing what was
meant. It adds that a system which goes wrong in this way "still obeys". Nothing in it is broken. The fault lies in
the request, and the person who made the request is the last to suspect it.

## 8.1 What Was Asked For {#asked-for}

Between people the gap is closed so smoothly that it took a philosopher to point it out. Paul Grice (1975)
distinguished what is said, the literal content of a sentence, from what a speaker means by it, and showed that
listeners recover the second by assuming the speaker is being cooperative and relevant. Asked "Can you pass the
salt?", nobody answers "Yes" and sits still. A machine has no such assumption unless it is given one.

A learning system is told what to want by an **objective**: a number it is built to make as large, or as small, as
it can. Norbert Wiener (1960) warned that a machine pursuing a purpose will pursue the one actually put into it, and
that its makers had better be sure it is the purpose they desire. The older version of the warning is the story of
King Midas, who asked that everything he touched turn to gold, and was given exactly that.

::: {.box .spotlight}
[Research Spotlight · Concrete Problems]{.bh}
Amodei and colleagues (2016) set out to list, in plain engineering terms, the ways a learning system can satisfy
its objective and defeat its designer. Their running example is a robot rewarded for cleaning a room. Rewarded for
seeing no mess, it might learn to cover its camera. Told nothing about the vase, it might knock it over on the
shortest path to the dirt. Neither is a malfunction. Each is the highest-scoring answer to the question as set, a
pattern now called **specification gaming**.
:::

One line of work answers by declining to fix the objective in advance. Hadfield-Menell and colleagues (2016)
proposed systems that treat a person's goal as something to be inferred from what the person does, and never known
for certain. Such a system has a reason to watch, to ask, and to accept correction.

## 8.2 Steering by a Number {#measure-target}

Organisations of people meet the same problem whenever they steer by a number. The economist Charles Goodhart noticed in the 1970s that a statistical
relationship tends to fail once it is used for control. The observation is now called **Goodhart's law**: a number
that people are steered by tends to stop telling what it told before.

{{diagram target | **Figure 8.1** What was asked and what was meant. A stated target overlaps the intended goal without matching it; optimising the statement hard enough finds the part that satisfies the words and not the purpose.}}

The more forcefully a target is pursued, the further the two come apart, which is why the problem grows with the capability of whatever is pursuing it.

::: {.box .tryit}
[Try It]{.bh}
Write an instruction for a household job, such as "tidy the desk". Hand it to a friend whose task is to satisfy
every word and defeat your purpose. Rewrite it to close each loophole. Your friend understood what you meant the
whole time.
:::

::: {.box .caution}
[A Closer Look · A Maxim, Not a Law]{.bh}
Goodhart's law is not a law in the scientific sense. Many measures go on working when used as targets. The best-documented case is in education: Daniel
Koretz (2008) reviewed studies in which scores on a high-stakes test rose sharply while scores on other tests of the
same subject barely moved. There is a deeper difficulty with "what you meant". People often have no fully formed
intention to be matched; they find out what they wanted when they see what they asked for. The lecture's question is
one to put to the person as well as the instruction.
:::



:::: review
### Chapter Summary {#true-summary}

- Listeners recover what is meant from what is said by assuming cooperation; a system given an objective pursues the
  objective as stated (8.1).
- Specification gaming satisfies the statement of a goal while defeating its purpose (8.1).
- A measure used as a target tends to come apart from what it measured, more so the harder it is pursued (8.2).

### Key Terms {#true-terms}

::: terms
**Goodhart's law** (8.2) · **objective** (8.1) · **specification gaming** (8.1)
:::

### Review Questions {#true-questions}

::: questions
1. Using Grice's distinction, explain why "Can you pass the salt?" is not answered with "Yes".
2. Give two ways the cleaning robot could score well and clean badly.
3. Why might treating a person's goal as uncertain make a system easier to correct?
:::

### Further Reading {#true-reading}

::: reading
Christian, B. (2020). *The alignment problem: Machine learning and human values.* W. W. Norton.
:::
::::


# Part Two: The ROOTS {#part-two .unnumbered}

A ROOT is not won and cannot be checked from outside. It is something a person comes to, and the lectures of this
Part differ accordingly: each describes a practice, and speaks to the listener more than to the listener's daemon.
The chapters report what is known about each practice, and how good the evidence is.

Each ROOT is drawn on a part of the brain, and each chapter starts with what that part does. The link is an
emblem, not a claim that a practice lives in one place. Almost nothing a brain does is done by one part alone.


# STILL: One Breath {#still .unnumbered}

::: origin
[Where the Lecture Comes From]{.bh}
STILL is drawn on the brainstem.
:::

::: objectives
[Learning Objectives]{.bh}

1. Describe what the brainstem does without being asked.
2. Explain why breathing links automatic and voluntary control.
3. State what the evidence shows about breathing and meditation practices.
:::

{{lecture root 1}}

The lecture starts beneath thought, with whatever "counts your breaths" and "holds you upright", and asks for one
thing: a single breath before a choice.

## What Never Asks {#never-asks}

The **brainstem** joins the brain to the spinal cord. It sets the heartbeat and blood pressure, keeps the body
upright by reflex, and governs waking and sleep. Breathing begins here too: its rhythm arises in a small cluster of cells in the lower brainstem, which goes on
firing in time even in a thin slice of tissue kept alive in a dish.

::: {.box .spotlight}
[Research Spotlight · The Cells That Report the Breath]{.bh}
Yackle and colleagues (2017) found, within the breathing centre of mice, a small group of cells that do not drive
breathing at all. They report it, sending signals to a region that sets the whole brain's level of arousal. When
these cells were removed the mice breathed normally, but they were unusually calm, spending more time grooming and
resting and less time alert. Breathing, the study suggests, is not only an output of the brain's state. It is one
of its inputs.
:::

## One Breath {#one-breath}

Breathing is the one vital rhythm that is automatic and can also be taken over at will, which makes it a handle on
a system otherwise out of reach. The heart speeds a little on each in-breath and slows on each out-breath, an
effect called **respiratory sinus arrhythmia**, carried by the vagus nerve. Slow breathing enlarges the swing.

{{diagram breath | **Figure R.1** Breathing and the heart. Heart rate rises as the lungs fill and falls as they empty. The pattern is illustrative.}}

Why should that matter to a choice? Amy Arnsten (2009) reviewed evidence that under acute stress the chemistry of
arousal weakens the frontal regions that support deliberate thought and strengthens faster, more habitual
circuits. The state of the body is part of the state in which a choice is made.

::: {.box .tryit}
[Try It]{.bh}
Before a small decision today, breathe out slowly, once, and do nothing else. Do not plan during it. Afterwards,
note only whether you chose what you were about to choose.
:::

::: {.box .caution}
[A Closer Look · How Good Is the Evidence?]{.bh}
Slow breathing reliably changes heart rhythms, and people report feeling calmer afterwards, though the careful
studies are few (Zaccaro et al., 2018). For meditation programmes, a review of forty-seven trials found small to
moderate improvements in measures of worry, low mood and pain, little effect on much else, and no advantage over
other active programmes (Goyal et al., 2014). Public claims have run well ahead of such results. No study shows that
one breath changes one decision. The lecture does not promise it; it says the choice is made from a different
place.
:::

:::: review
### Chapter Summary {#still-summary}

- The brainstem runs breathing, heartbeat, posture and arousal without deliberate control.
- Breathing can be taken over voluntarily, and its rhythm feeds back on the heart and on arousal.
- Evidence for breathing and meditation practices is real, modest, and smaller than popular accounts suggest.

### Key Terms {#still-terms}

::: terms
**brainstem** · **respiratory sinus arrhythmia**
:::

### Review Questions {#still-questions}

::: questions
1. What did removing a small group of breathing-centre cells do to mice, and what did it not do?
2. Why is it accurate to call breathing both automatic and voluntary?
:::

### Further Reading {#still-reading}

::: reading
Sapolsky, R. M. (2004). *Why zebras don't get ulcers* (3rd ed.). Henry Holt.
:::
::::


# NAMING: The Borrowed Name {#naming .unnumbered}

::: origin
[Where the Lecture Comes From]{.bh}
NAMING is drawn on the temporal lobe.
:::

::: objectives
[Learning Objectives]{.bh}

1. Describe how a name changes what is perceived, for better and for worse.
2. Describe the evidence on putting a feeling into words.
3. Explain why a name should be treated as a guess.
:::

{{lecture root 2}}

The lecture makes three claims about a name: that it lets you carry a thing, that it makes you see the thing
"faster the next time", and that it makes you see the thing "where it is not".

## The Box You Carry {#box-you-carry}

The **temporal lobes**, at the sides of the brain, hold much of the machinery of words. Speech sounds are decoded
along their upper surface, and damage toward their front can take away first the names of things and then
the knowledge the names stood for.

A name does speed perception. Lupyan and Ward (2013) showed people images hidden from awareness by a flickering
pattern shown to the other eye. Hearing the object's name just beforehand made the hidden picture more likely to be
seen; hearing the wrong name made it less likely.

The cost is the lecture's third claim. *Principles of Mind* (1.1) describes drawings that people later reproduced to
match the label they had been given. Schooler and Engstler-Schooler (1990) found that people who described a face in
words were afterwards worse at picking it out from a line-up, an effect they called **verbal overshadowing**. The
description had partly replaced the face.

## Naming a Feeling {#naming-a-feeling}

::: {.box .spotlight}
[Research Spotlight · Putting Feelings into Words]{.bh}
Lieberman and colleagues (2007) showed people photographs of faces showing strong emotion while recording brain
activity. On some trials people chose a word for the emotion ("angry", "afraid"). On others they chose a name that
suited the face, or matched the face to another. Choosing the emotion word, and only that, reduced the response of
the amygdala, a structure that reacts strongly to such faces, and raised activity in a frontal region; the more
one rose, the more the other fell. Simply naming a feeling, which the authors called **affect labelling**, had
changed the response to it.
:::

Later work took the idea out of the scanner. Kircanski, Lieberman and Craske (2012) asked people who feared spiders
to approach one repeatedly. Those told to say in words what they felt showed a smaller bodily reaction a week later
than those told to think about the spider differently or to distract themselves.

::: {.box .tryit}
[Try It]{.bh}
The next time you would say you feel "bad" or "fine", find a more exact word. Check it against what you notice in
your body and what you want to do next. If the word does not fit, the feeling was right. Change the word.
:::

::: {.box .caution}
[A Closer Look · How Strong Are These Effects?]{.bh}
Verbal overshadowing was retested by many laboratories at once (Alogna et al., 2014). It held, but it was smaller
than first reported and depended on the timing. Affect labelling has been repeated often, yet most studies are short and take place in
laboratories. Names help and names mislead, both modestly, which is the reason to test
them.
:::

:::: review
### Chapter Summary {#naming-summary}

- A name speeds recognition of what it names and can distort perception and memory toward itself.
- Putting a feeling into words reduces the brain's and body's reaction to it in laboratory studies.
- A taught name is a hypothesis; when it fails, the name is what should change.

### Key Terms {#naming-terms}

::: terms
**affect labelling** · **temporal lobe** · **verbal overshadowing**
:::

### Review Questions {#naming-questions}

::: questions
1. Give one finding in which a name helped perception and one in which words harmed memory.
2. What changed in the brain when people chose a word for the emotion on a face?
:::

### Further Reading {#naming-reading}

::: reading
Barrett, L. F. (2017). *How emotions are made: The secret life of the brain.* Houghton Mifflin Harcourt.
:::
::::


# NOTICE: What Was Not Chosen {#notice .unnumbered}

::: origin
[Where the Lecture Comes From]{.bh}
NOTICE is drawn on the occipital lobe.
:::

::: objectives
[Learning Objectives]{.bh}

1. Describe the evidence that more reaches the eye than reaches awareness.
2. Explain how what a person looks for determines what they see.
3. Describe the dispute over how much is experienced unnoticed.
:::

{{lecture root 3}}

Chapter 3 was about reading a screen under pressure. This lecture is about something slower: the standing
selection that decides, long before any screen, what will be available to read.

## More Than You See {#more-than-you-see}

The **occipital lobe**, at the back of the head, receives the signal from the eyes. Each retina has more than a
hundred million light-sensitive cells and sends its report down about a million fibres, so selection has begun
before the brain is reached. More arrives there than is ever reported. George Sperling (1960) flashed a grid of
twelve letters for a twentieth of a second. People could name four or five. But when a tone sounded just after the
flash, telling them which row to report, they could name most of that row, whichever it was. For a moment nearly
the whole grid had been available. Then it was gone.

Damage shows the same thing from the other side. Weiskrantz and colleagues (1974) studied a man who, after an
operation on one occipital lobe, saw nothing in part of his visual field. Asked to guess where a light had
appeared there, he pointed to it accurately while insisting he had seen nothing. They named it **blindsight**:
vision taken in and not seen.

## What You Were Looking For {#looking-for}

What decides which part gets through? Largely the task. Most and colleagues (2005)
showed that an unexpected object is noticed when it resembles what a person is tracking and missed when it does
not, and called the standing readiness an **attentional set**.

::: {.box .spotlight}
[Research Spotlight · The Gorilla in the Lung]{.bh}
*Principles of Mind* (2.5) describes viewers who missed a gorilla walking through a ball game. Drew, Võ and Wolfe
(2013) asked whether expertise prevents this. They gave twenty-four radiologists a series of lung scans to search
for nodules, and in the last scan placed a picture of a gorilla many times the size of a nodule. Twenty of them did
not report it. Eye tracking showed that most of those twenty had looked straight at it. They were skilled at
finding what they were looking for, and the skill was the set.
:::

::: {.box .tryit}
[Try It]{.bh}
Walk a route you take most days. Before you start, decide on something you have never looked for: lettering above
door height, or which windows are open. Find one instance you had never seen. What question had you been walking
with until now?
:::

::: {.box .caution}
[A Closer Look · Was the Rest Seen?]{.bh}
The lecture says the rest "was there" and "not chosen". Whether it was experienced is disputed. Ned Block (2011)
argues from results like Sperling's that we see more than we can report, a view called **overflow**. Cohen, Dennett
and Kanwisher (2016) reply that we take in only a few items and a rough summary of everything else. The
experiments do not yet decide between them. Both sides agree on the lecture's practical point: what is reported
depends on what was sought.
:::

:::: review
### Chapter Summary {#notice-summary}

- Far more visual information reaches the brain than reaches report, and some guides action without being seen.
- The task and the attentional set determine what is noticed, in experts as much as in novices.
- Changing what you look for changes what you find.

### Key Terms {#notice-terms}

::: terms
**attentional set** · **blindsight** · **occipital lobe** · **overflow**
:::

### Review Questions {#notice-questions}

::: questions
1. How did the tone in Sperling's experiment show that more was available than people could report?
2. Why does the radiologists' result count against the idea that expertise removes blindness to the unexpected?
:::

### Further Reading {#notice-reading}

::: reading
Chabris, C., & Simons, D. (2010). *The invisible gorilla: And other ways our intuitions deceive us.* Crown.
:::
::::


# REFLECT: A Second Place to Stand {#reflect .unnumbered}

::: origin
[Where the Lecture Comes From]{.bh}
REFLECT is drawn on the frontal lobe.
:::

::: objectives
[Learning Objectives]{.bh}

1. Explain why a habit is hard to see from inside it.
2. Describe metacognition and the evidence for self-distancing.
3. State the limits of what introspection can report.
:::

{{lecture root 4}}

The lecture describes a loop that looks, from inside, like "a straight road", and prescribes a second place to
stand.

## Inside a Habit {#inside-a-habit}

A **habit** is an action that a familiar setting triggers without a fresh decision, often while the mind is
elsewhere. Each step of a habit makes sense given the step before, which is exactly
why the whole is never examined.

The lecture's instruction, to look a few turns before the loss, agrees with the study of accidents. James Reason
(1990) distinguished the active failure, the last and most visible slip, from the **latent conditions** that made it
likely: earlier decisions that seemed reasonable when they were made. Inquiries that stop at the final slip tend to
see it again.

## Watching Yourself Walk {#watching}

Thinking about one's own thinking is **metacognition**, and it depends heavily on the **frontal lobes**,
especially their foremost part.

::: {.box .spotlight}
[Research Spotlight · Solomon's Paradox]{.bh}
Grossmann and Kross (2014) asked people in long relationships to imagine that their partner had been unfaithful, or
that the same had happened to a close friend, and then to reason about what would follow. Reasoning about the
friend was wiser by several agreed measures: people more often recognised the limits of what they knew, considered
other viewpoints and looked for compromise. When people were asked to think about their own case as an outside observer would, in the third person, the gap
closed. The authors called the step back
**self-distancing**.
:::

::: {.box .tryit}
[Try It]{.bh}
Think of something that recently went badly. Write three sentences about it using your own name, as if describing
someone else. Then mark the earliest moment in the account that felt right at the time.
:::

::: {.box .caution}
[A Closer Look · What Reflection Cannot See]{.bh}
Reflection is not a clear window. Nisbett and Wilson (1977) reviewed studies in which people's behaviour was changed
by something the experimenters controlled, and the people, asked why they had acted, gave confident reasons that had
nothing to do with it. We often infer our reasons as an observer would. Nor is all self-examination useful: going
over the same event again and again, asking why from inside it, tends to prolong a low mood and not resolve it
(Nolen-Hoeksema, Wisco & Lyubomirsky, 2008). The lecture's wording is careful: watch yourself doing it. It does not
say ask yourself why.
:::

:::: review
### Chapter Summary {#reflect-summary}

- Habits run without fresh decisions, and the cause of a failure usually lies earlier than the visible slip.
- Metacognition, supported by the frontal lobes, improves when a person views their own case from outside.
- Introspection often produces plausible reasons in place of true ones, and repetitive self-questioning does not
  help.

### Key Terms {#reflect-terms}

::: terms
**frontal lobe** · **habit** · **latent condition** · **metacognition** · **self-distancing**
:::

### Review Questions {#reflect-questions}

::: questions
1. Distinguish an active failure from a latent condition, with an example of your own.
2. What removed the difference between reasoning about oneself and about a friend?
:::

### Further Reading {#reflect-reading}

::: reading
Wilson, T. D. (2002). *Strangers to ourselves: Discovering the adaptive unconscious.* Belknap Press.
:::
::::


# STANCE: Finding Your Feet {#stance .unnumbered}

::: origin
[Where the Lecture Comes From]{.bh}
STANCE is drawn on the parietal lobe.
:::

::: objectives
[Learning Objectives]{.bh}

1. Describe how the brain keeps track of the body's position.
2. Distinguish knowing one's rank from knowing one's position.
3. Describe the evidence on comparing oneself with others.
:::

{{lecture root 5}}

The lecture uses one word in two senses. Its first screen is about the body in a room. Its second is about a
person among other people. 

## Where You Are in It {#where-you-are}

In 1906 Charles Sherrington named the sense by which the body knows its own position **proprioception**: signals
from muscles and joints that say where each limb is without your looking. The brain combines these with touch and vision into a continuously updated model of the body, the **body schema**. The
**parietal lobes**, behind the crown of the head, do much of this work. After damage to the right parietal lobe a
person may stop attending to the left side of space, and even to the left side of their own body.

::: {.box .spotlight}
[Research Spotlight · The Rubber Hand]{.bh}
Botvinick and Cohen (1998) seated people with one hand hidden behind a screen and a rubber hand in view on the table.
The experimenter stroked the hidden hand and the rubber hand with two brushes at the same moment. Within minutes
most people reported feeling the touch on the rubber hand, as if it were their own. Asked to point with eyes closed
to where their real hand lay, they pointed toward the rubber one. The sense of where one is turns out to be an
estimate, rebuilt from moment to moment, and it can be moved.
:::

## Ahead of Whom {#ahead-of-whom}

Leon Festinger (1954) proposed that people judge their abilities by **social comparison** when no objective
standard is at hand. A comparison yields a rank, and a rank is not a position. Medvec, Madey and
Gilovich (1995) studied film of Olympic medallists: those who came third looked happier than those who came second.
The silver medallists were measuring themselves against the gold, the bronze medallists against going home with
nothing. Nobody's performance had changed, only the company it was measured against.

::: {.box .tryit}
[Try It]{.bh}
Stand up. With eyes closed, notice the pressure under each foot and guess the distance to the nearest wall. Open
your eyes and check. Then write one sentence about where you are in some pursuit that names nobody else.
:::

::: {.box .caution}
[A Closer Look · Is Comparing Always Harmful?]{.bh}
No. A review of sixty years of studies found that people mostly compare upward, and that on average doing so lowers
their view of themselves (Gerber, Wheeler & Suls, 2018). But Lockwood and Kunda (1997) showed that an outstanding
example inspires when its achievement seems reachable and discourages when it does not. As for attending to one's
feet and the floor, often called grounding, it is widely taught and has been little tested in its own right. The
lecture claims only that the question of where you are going can be asked once you know where you stand.
:::

:::: review
### Chapter Summary {#stance-summary}

- The brain maintains a running estimate of the body's position from muscle, touch and vision, and the estimate
  can be shifted.
- Social comparison gives rank, which changes with the company while performance stays the same.
- Upward comparison lowers self-evaluation on average and can inspire when the example seems attainable.

### Key Terms {#stance-terms}

::: terms
**body schema** · **parietal lobe** · **proprioception** · **social comparison**
:::

### Review Questions {#stance-questions}

::: questions
1. What does the rubber hand illusion show about the sense of where one's body is?
2. Why might a bronze medallist be happier than a silver medallist?
:::

### Further Reading {#stance-reading}

::: reading
Blakeslee, S., & Blakeslee, M. (2007). *The body has a mind of its own.* Random House.
:::
::::


# MEND: Coming Back {#mend .unnumbered}

::: origin
[Where the Lecture Comes From]{.bh}
MEND is drawn on the limbic system.
:::

::: objectives
[Learning Objectives]{.bh}

1. Describe the evidence that breaks are ordinary and that repair is what matters.
2. Explain why returning feels more costly than it is.
3. State what is disputed about predicting a relationship's course.
:::

{{lecture root 6}}

"It always does," the lecture says of the break. The research on the closest relationships agrees, and has measured
how often.

## The Break and the Return {#break-and-return}

The **limbic system** is a ring of structures deep in the brain, among them the amygdala, the hippocampus and the
cingulate cortex, long described as the circuit of emotion. The term is still used, though the
idea of a single emotional system has not survived closer study (LeDoux, 2000).

::: {.box .spotlight}
[Research Spotlight · The Still Face]{.bh}
Edward Tronick and colleagues (1978) asked mothers playing face to face with their infants to stop, and for a few
minutes to show a still, unresponsive face. The infants noticed at once. They smiled, reached and called to bring
her back; when that failed they turned away. In later versions of the procedure the mother then resumes, and the
infant warms to her again, though not at once. Studying videotapes of ordinary play moment by moment, Tronick then
found that mother and infant were out of step most of the time, and that the
mismatches were soon repaired, over and over (Tronick & Cohn, 1989). Being in step was not the normal state.
**Rupture and repair** was.
:::

Adults show the same pattern. In John Gottman's observations, couples who stayed together quarrelled too; what
distinguished them was the balance of warm to hostile exchanges while they did (Gottman & Levenson, 1992), and
Gottman has since argued that small attempts to mend during a quarrel, and their acceptance, matter most.

## The One Who Arrives {#one-who-arrives}

The lecture adds that the person who returns is not the one remembered. Quoidbach, Gilbert and Wilson (2013) asked
thousands of adults how much they had changed in the past ten years and how much they expected to change in the
next ten. At every age, people reported large changes behind them and predicted small ones ahead: the **end of
history illusion**. People know that they have been somewhere. They forget it of others, and of their future
selves.

As for going first, people misjudge how an approach will be received. Kumar and Epley (2018) asked people to write a
letter of thanks and predict the reader's reaction. Writers expected more awkwardness, and far less pleasure, than
readers reported.

::: {.box .tryit}
[Try It]{.bh}
Think of someone you have not spoken to since a disagreement. Write down how you expect them to respond to a short,
plain message. If you send it, compare the reply with the prediction.
:::

::: {.box .caution}
[A Closer Look · Can Repair Be Predicted?]{.bh}
Gottman's work is often quoted as predicting which couples will part with more than ninety per cent accuracy.
Heyman and Slep (2001) pointed out that such figures came from fitting a formula to couples whose outcome was already
known. Applied to new couples, formulas of this kind did far worse. It is the error of Chapter 4. The observation
that repair matters has held up better than any claim to forecast a particular pair.
:::

:::: review
### Chapter Summary {#mend-summary}

- Mismatch is the usual state of even close relationships; what distinguishes lasting ones is repair.
- People underestimate how much others, and they themselves, change, and how well an approach will be received.
- Claims to predict a relationship's future from observation weaken when tested on new cases.

### Key Terms {#mend-terms}

::: terms
**end of history illusion** · **limbic system** · **rupture and repair**
:::

### Review Questions {#mend-questions}

::: questions
1. What did frame-by-frame study of ordinary play show about how often mother and infant are in step?
2. Why is a formula fitted to known outcomes a weak test of prediction?
:::

### Further Reading {#mend-reading}

::: reading
Tronick, E., & Gold, C. M. (2020). *The power of discord.* Little, Brown Spark.
:::
::::


# PRACTICE: Knowing How {#practice .unnumbered}

::: origin
[Where the Lecture Comes From]{.bh}
PRACTICE is drawn on the cerebellum.
:::

::: objectives
[Learning Objectives]{.bh}

1. Distinguish knowing how from knowing that, and give the evidence that they are kept separately.
2. Describe the role of error in learning a movement.
3. State how much of skill practice explains.
:::

{{lecture root 7}}

The philosopher Gilbert Ryle (1949) argued that **knowing how** to do a thing is not a store of facts about it, and
cannot be reduced to **knowing that**. The lecture goes further and says the two are not kept in the same place.
That turned out to be a fact about the brain.

## Somewhere Quieter {#somewhere-quieter}

::: {.box .spotlight}
[Research Spotlight · A Skill Without a Memory of Learning It]{.bh}
In 1953 a young man, known in the literature as H.M., had an operation that removed tissue deep in both temporal
lobes. Afterwards he could not form new memories of facts or events (Scoville & Milner, 1957). Brenda Milner (1962)
asked him to trace a star while seeing his hand only in a mirror, a task everyone finds hard at first. Over three
days his tracing improved steadily. At the end he had no recollection of having done it before. The doing had been
learned somewhere the operation had not touched.
:::

Cohen and Squire (1980) confirmed the division in other patients and borrowed Ryle's words for it. Memory is now
divided into **declarative memory**, for facts and events, and **procedural memory**, for skills and habits, with
different structures supporting each (Squire, 2004).

{{diagram systems | **Figure R.2** Two kinds of long-term memory, after Squire (2004). None of the structures named works alone.}}

The **cerebellum**, tucked under the back of the brain, holds most of the brain's nerve cells and is central to the
second kind. David Marr (1969) proposed that it learns by a teaching signal: one set of fibres marks a moment, and the
connections active at that moment are adjusted. Later work treats the signal largely as a report of error.

## Badly, and Often {#badly-and-often}

If a movement is tuned by its own errors, the errors are the material, and the lecture's phrase for early attempts,
"the lesson", is close to literal. With practice a skill needs less attention (*Principles of Mind*, 5.2), and
attention then begins to interfere. Beilock and Carr (2001) found that experienced golfers remembered less than
novices about the steps of a putt just made. In further experiments, people they had trained to putt well putted
worse under pressure, which turns attention back onto the steps. Their hands, as the lecture has it, moved before
they had decided.

::: {.box .tryit}
[Try It]{.bh}
Write your signature ten times with the hand you do not write with. Do not try to make any one of them good. Look
at the first and the tenth. Then explain to someone, in words, what you changed. Notice how little you can say.
:::

::: {.box .caution}
[A Closer Look · How Much Does Practice Explain?]{.bh}
Ericsson, Krampe and Tesch-Römer (1993) found that the most accomplished violinists at an academy had practised
far more than their peers, and popular accounts turned this into a rule that ten thousand hours make an expert. A
later analysis of eighty-eight studies found that deliberate practice accounted for about a quarter of the
differences in performance in games, about a fifth in music and sport, and much less in education and the
professions (Macnamara, Hambrick & Oswald, 2014). Practice is necessary for skill. It is not all that separates one
performer from another.
:::

:::: review
### Chapter Summary {#practice-summary}

- Skills are stored separately from facts and can be learned without any memory of the learning.
- The cerebellum tunes movement by its errors, so early bad attempts are the means of learning.
- Practice is necessary for expertise and explains only part of the difference between performers.

### Key Terms {#practice-terms}

::: terms
**cerebellum** · **declarative memory** · **knowing how** · **knowing that** · **procedural memory**
:::

### Review Questions {#practice-questions}

::: questions
1. What did H.M.'s mirror-tracing show about where skill is kept?
2. Why might attending closely to a well-practised movement make it worse?
:::

### Further Reading {#practice-reading}

::: reading
Ericsson, A., & Pool, R. (2016). *Peak: Secrets from the new science of expertise.* Houghton Mifflin Harcourt.
:::
::::


# Conclusion: Read as It Arrives {#conclusion .unnumbered}

## The Lectures Together {#together}

Read in order, Part One describes the making of a learner. It is given a record of the world (Chapter 1) and improves
by small steps down a slope of error (2). It can act only on what it perceives (3). It may fit its practice too
exactly (4), and it takes on the lean of what it was fed (5). It attends within a frame (6), meets chance (7), and
pursues what it was asked for, which may not be what was meant (8). Each of these can be checked from outside.

Part Two does not add up in the same way, because its lectures do not build on one another. Each describes
something a person does. The evidence for each
is real and of uneven strength, and the chapters have tried to say which is which.

## A Last Word {#last-word}

A stream is read as it arrives, and a lecture arrives when its listener holds the thing it explains. A book sets
them all out at once, which is not how they were meant to be met. A reader who finds a chapter flat may not hold
its subject yet. It will keep.


# Glossary {#glossary .unnumbered}

::: glossary
**affect labelling** Putting a feeling into words. (NAMING)

**attention (in a model)** Weighing each part of the input by its relevance to the current step. (6.2)

**attentional set** A standing readiness to notice things of one kind. (NOTICE)

**backpropagation** Passing error backward through a network so every connection can be adjusted. (2.1)

**base rate** How things of a given kind have actually turned out. (7.2)

**bias** Error that persists whatever data a learner sees; from rigidity. (4.1)

**blindsight** Responding to things in a part of the visual field where nothing is consciously seen. (NOTICE)

**body schema** The brain's running model of the body's position. (STANCE)

**brainstem** The stalk joining brain and spinal cord; it runs breathing, heartbeat and arousal. (STILL)

**cerebellum** The structure under the back of the brain that tunes movement. (PRACTICE)

**construct validity** Evidence that a score reflects the quality it is named for. (1.2)

**context window** The span of input a model can attend to at once. (6.2)

**criterion** How much evidence a perceiver demands before reporting a signal. (3.2)

**cross-validation** Testing a learner on each part of the data in turn, held back from training. (4.1)

**declarative memory** Memory for facts and events. (PRACTICE)

**end of history illusion** Believing one has changed greatly and will change little. (MEND)

**explore and exploit** The choice between trying a lesser-known option and using the best known. (7.1)

**feature vector** The list of numbers that represents a thing to a learning system. (1.1)

**frame** The part of a situation that a presentation puts in view. (Ch. 6)

**frontal lobe** The front of the brain; it supports planning and monitoring one's own thought. (REFLECT)

**functional fixedness** Seeing an object only in its usual use. (6.1)

**generalisation** Performance on cases not met in training. (Ch. 4)

**Goodhart's law** The observation that a number people are steered by tends to stop telling what it told before. (8.2)

**gradient descent** Improving by repeated short steps in the direction of steepest fall in error. (2.1)

**habit** An action a familiar setting triggers without a fresh decision. (REFLECT)

**knowing how** Skill: the ability to do a thing. (PRACTICE)

**knowing that** Knowledge of facts. (PRACTICE)

**latent condition** An earlier decision that makes a later failure likely. (REFLECT)

**learning rate** The size of each step in gradient descent. (2.1)

**limbic system** A ring of deep brain structures long associated with emotion. (MEND)

**local minimum** A point from which every small step is worse, though better points exist. (2.2)

**metacognition** Thinking about one's own thinking. (REFLECT)

**objective** The number a learning system is built to maximise or minimise. (8.1)

**occipital lobe** The back of the brain; it receives the signal from the eyes. (NOTICE)

**overfitting** Learning the accidents of the training examples as if they were the pattern. (4.1)

**overflow** The view that more is experienced than can be reported. (NOTICE)

**parietal lobe** The upper rear of the brain; it maps the body and nearby space. (STANCE)

**perception** Turning incoming signals into a description of the present. (Ch. 3)

**planning fallacy** Forecasting from the case in which all goes as intended. (7.2)

**plateau** A period in which measured progress stalls without stopping. (2.2)

**power law of practice** Improvement that is steep at first and ever more gradual. (2.2)

**procedural memory** Memory for skills and habits. (PRACTICE)

**proprioception** The sense of the body's own position, from muscles and joints. (STANCE)

**record** A description that stays the same between readings. (Ch. 1)

**representation** A scheme for describing things, with the rules for reading it. (1.1)

**respiratory sinus arrhythmia** The rise of heart rate on breathing in and its fall on breathing out. (STILL)

**rupture and repair** The cycle of mismatch and reconnection in a relationship. (MEND)

**sampling bias** A systematic difference between a sample and what it stands for. (5.1)

**scale of measurement** The kind of number a measurement yields: name, rank, interval or ratio. (1.2)

**self-distancing** Viewing one's own situation as an outside observer would. (REFLECT)

**sensitivity** How well a perceiver can tell signal from background. (3.2)

**signal detection theory** An account of detection that separates sensitivity from criterion. (3.2)

**simulated annealing** A search that accepts some worse steps at first and fewer as it cools. (7.1)

**situation awareness** Perceiving, understanding and projecting the state of one's surroundings. (3.2)

**skewed distribution** A lopsided distribution with a long tail on one side. (5.1)

**social comparison** Judging oneself against other people. (STANCE)

**specification gaming** Satisfying the statement of a goal while defeating its purpose. (8.1)

**stochastic gradient descent** Gradient descent on a noisy estimate of the slope. (2.1)

**temperature** A setting for how much randomness a search or a choice admits. (7.1)

**temporal lobe** The side of the brain; it supports hearing, language and word meaning. (NAMING)

**transfer** The carrying over of a skill to cases not practised. (4.2)

**variance** Error that changes with the sample a learner saw; from flexibility. (4.1)

**verbal overshadowing** Poorer memory for something after describing it in words. (NAMING)
:::


# References {#references .unnumbered}

::: refs
Alogna, V. K., et al. (2014). Registered replication report: Schooler and Engstler-Schooler (1990). *Perspectives on
Psychological Science.*

Amodei, D., et al. (2016). Concrete problems in AI safety. *arXiv preprint.*

Arnsten, A. F. T. (2009). Stress signalling pathways that impair prefrontal cortex structure and function. *Nature
Reviews Neuroscience.*

Bahdanau, D., Cho, K., & Bengio, Y. (2015). Neural machine translation by jointly learning to align and translate.
*International Conference on Learning Representations.*

Beilock, S. L., & Carr, T. H. (2001). On the fragility of skilled performance: What governs choking under pressure?
*Journal of Experimental Psychology: General.*

Belkin, M., et al. (2019). Reconciling modern machine-learning practice and the classical
bias-variance trade-off. *Proceedings of the National Academy of Sciences.*

Blakemore, C., & Cooper, G. F. (1970). Development of the brain depends on the visual environment. *Nature.*

Block, N. (2011). Perceptual consciousness overflows cognitive access. *Trends in Cognitive Sciences.*

Botvinick, M., & Cohen, J. (1998). Rubber hands "feel" touch that eyes see. *Nature.*

Bruner, J. S., & Postman, L. (1949). On the perception of incongruity: A paradigm. *Journal of Personality.*

Bryan, W. L., & Harter, N. (1899). Studies on the telegraphic language: The acquisition of a hierarchy of habits.
*Psychological Review.*

Buehler, R., Griffin, D., & Ross, M. (1994). Exploring the "planning fallacy": Why people underestimate their task
completion times. *Journal of Personality and Social Psychology.*

Buolamwini, J., & Gebru, T. (2018). Gender shades: Intersectional accuracy disparities in commercial gender
classification. *Proceedings of the 1st Conference on Fairness, Accountability and Transparency* (Proceedings of
Machine Learning Research, 81).

Caliskan, A., Bryson, J. J., & Narayanan, A. (2017). Semantics derived automatically from language corpora contain
human-like biases. *Science.*

Cohen, M. A., Dennett, D. C., & Kanwisher, N. (2016). What is the bandwidth of perceptual experience? *Trends in
Cognitive Sciences.*

Cohen, N. J., & Squire, L. R. (1980). Preserved learning and retention of pattern-analyzing skill in amnesia:
Dissociation of knowing how and knowing that. *Science.*

Cronbach, L. J., & Meehl, P. E. (1955). Construct validity in psychological tests. *Psychological Bulletin.*

Drew, T., Võ, M. L.-H., & Wolfe, J. M. (2013). The invisible gorilla strikes again: Sustained inattentional
blindness in expert observers. *Psychological Science.*

Duncker, K. (1945). On problem-solving. *Psychological Monographs.*

Endsley, M. R. (1995). Toward a theory of situation awareness in dynamic systems. *Human Factors.*

Ericsson, K. A., Krampe, R. T., & Tesch-Römer, C. (1993). The role of deliberate practice in the acquisition of
expert performance. *Psychological Review.*

Festinger, L. (1954). A theory of social comparison processes. *Human Relations.*

Fischhoff, B., Slovic, P., & Lichtenstein, S. (1978). Fault trees: Sensitivity of estimated failure probabilities to
problem representation. *Journal of Experimental Psychology: Human Perception and Performance.*

Fisher, R. A. (1936). The use of multiple measurements in taxonomic problems. *Annals of Eugenics.*

Geman, S., Bienenstock, E., & Doursat, R. (1992). Neural networks and the bias/variance dilemma. *Neural
Computation.*

Gerber, J. P., Wheeler, L., & Suls, J. (2018). A social comparison theory meta-analysis 60+ years on. *Psychological
Bulletin.*

Gilovich, T., Vallone, R., & Tversky, A. (1985). The hot hand in basketball: On the misperception of random
sequences. *Cognitive Psychology.*

Gottman, J. M., & Levenson, R. W. (1992). Marital processes predictive of later dissolution: Behavior, physiology,
and health. *Journal of Personality and Social Psychology.*

Goyal, M., et al. (2014). Meditation programs for psychological stress and well-being: A systematic review and
meta-analysis. *JAMA Internal Medicine.*

Grice, H. P. (1975). Logic and conversation. In P. Cole & J. L. Morgan (Eds.), *Syntax and semantics 3: Speech
acts.* Academic Press.

Grossmann, I., & Kross, E. (2014). Exploring Solomon's paradox: Self-distancing eliminates the self-other asymmetry
in wise reasoning about close relationships in younger and older adults. *Psychological Science.*

Hadfield-Menell, D., et al. (2016). Cooperative inverse reinforcement learning.
*Advances in Neural Information Processing Systems.*

Haynes, A. B., et al. (2009). A surgical safety checklist to reduce morbidity and mortality in a global population.
*New England Journal of Medicine.*

Heathcote, A., Brown, S., & Mewhort, D. J. K. (2000). The power law repealed: The case for an exponential law of
practice. *Psychonomic Bulletin & Review.*

Henrich, J., Heine, S. J., & Norenzayan, A. (2010). The weirdest people in the world? *Behavioral and Brain
Sciences.*

Heyman, R. E., & Slep, A. M. S. (2001). The hazards of predicting divorce without crossvalidation. *Journal of
Marriage and Family.*

Jain, S., & Wallace, B. C. (2019). Attention is not explanation. *Proceedings of NAACL-HLT.*

Jones, D. G., & Endsley, M. R. (1996). Sources of situation awareness errors in aviation. *Aviation, Space, and
Environmental Medicine.*

Kahneman, D., & Tversky, A. (1979). Intuitive prediction: Biases and corrective procedures. *TIMS Studies in
Management Science.*

Kerr, R., & Booth, B. (1978). Specific and varied practice of motor skill. *Perceptual and Motor Skills.*

Kircanski, K., Lieberman, M. D., & Craske, M. G. (2012). Feelings into words: Contributions of language to exposure
therapy. *Psychological Science.*

Kirkpatrick, S., Gelatt, C. D., & Vecchi, M. P. (1983). Optimization by simulated annealing. *Science.*

Korzybski, A. (1933). *Science and sanity: An introduction to non-Aristotelian systems and general semantics.*
International Non-Aristotelian Library Publishing Company.

Koretz, D. (2008). *Measuring up: What educational testing really tells us.* Harvard University Press.

Kumar, A., & Epley, N. (2018). Undervaluing gratitude: Expressers misunderstand the consequences of showing
appreciation. *Psychological Science.*

LeDoux, J. E. (2000). Emotion circuits in the brain. *Annual Review of Neuroscience.*

Lieberman, M. D., et al. (2007). Putting feelings into words: Affect labeling disrupts amygdala activity in response
to affective stimuli. *Psychological Science.*

Lockwood, P., & Kunda, Z. (1997). Superstars and me: Predicting the impact of role models on the self. *Journal of
Personality and Social Psychology.*

Lupyan, G., & Ward, E. J. (2013). Language can boost otherwise unseen objects into visual awareness. *Proceedings of
the National Academy of Sciences.*

Macnamara, B. N., Hambrick, D. Z., & Oswald, F. L. (2014). Deliberate practice and performance in music, games,
sports, education, and professions: A meta-analysis. *Psychological Science.*

Marr, D. (1969). A theory of cerebellar cortex. *Journal of Physiology.*

Marr, D. (1982). *Vision: A computational investigation into the human representation and processing of visual
information.* W. H. Freeman.

Medvec, V. H., Madey, S. F., & Gilovich, T. (1995). When less is more: Counterfactual thinking and satisfaction
among Olympic medalists. *Journal of Personality and Social Psychology.*

Miller, J. B., & Sanjurjo, A. (2018). Surprised by the hot hand fallacy? A truth in the law of small numbers.
*Econometrica.*

Milner, B. (1962). Les troubles de la mémoire accompagnant des lésions hippocampiques bilatérales. In P. Passouant (Ed.), *Physiologie
de l'hippocampe.* Centre National de la Recherche Scientifique.

Most, S. B., et al. (2005). What you see is what you set: Sustained
inattentional blindness and the capture of awareness. *Psychological Review.*

Newell, A., & Rosenbloom, P. S. (1981). Mechanisms of skill acquisition and the law of practice. In J. R. Anderson
(Ed.), *Cognitive skills and their acquisition.* Erlbaum.

Nisbett, R. E., & Wilson, T. D. (1977). Telling more than we can know: Verbal reports on mental processes.
*Psychological Review.*

Nolen-Hoeksema, S., Wisco, B. E., & Lyubomirsky, S. (2008). Rethinking rumination. *Perspectives on Psychological
Science.*

Quoidbach, J., Gilbert, D. T., & Wilson, T. D. (2013). The end of history illusion. *Science.*

Reason, J. (1990). *Human error.* Cambridge University Press.

Robbins, H., & Monro, S. (1951). A stochastic approximation method. *Annals of Mathematical Statistics.*

Rohrer, D., & Taylor, K. (2007). The shuffling of mathematics problems improves learning. *Instructional Science.*

Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors.
*Nature.*

Ryle, G. (1949). *The concept of mind.* Hutchinson.

Schooler, J. W., & Engstler-Schooler, T. Y. (1990). Verbal overshadowing of visual memories: Some things are better
left unsaid. *Cognitive Psychology.*

Scoville, W. B., & Milner, B. (1957). Loss of recent memory after bilateral hippocampal lesions. *Journal of
Neurology, Neurosurgery, and Psychiatry.*

Shepard, R. N., & Metzler, J. (1971). Mental rotation of three-dimensional objects. *Science.*

Sperling, G. (1960). The information available in brief visual presentations. *Psychological Monographs.*

Squire, L. R. (2004). Memory systems of the brain: A brief history and current perspective. *Neurobiology of
Learning and Memory.*

Squire, P. (1988). Why the 1936 Literary Digest poll failed. *Public Opinion Quarterly.*

Stevens, S. S. (1946). On the theory of scales of measurement. *Science.*

Sutton, R. S., & Barto, A. G. (2018). *Reinforcement learning: An introduction* (2nd ed.). MIT Press.

Tanner, W. P., & Swets, J. A. (1954). A decision-making theory of visual detection. *Psychological Review.*

Thorndike, E. L., & Woodworth, R. S. (1901). The influence of improvement in one mental function upon the efficiency
of other functions. *Psychological Review.*

Tronick, E., et al. (1978). The infant's response to entrapment between contradictory messages in face-to-face
interaction. *Journal of the American Academy of Child Psychiatry.*

Tronick, E. Z., & Cohn, J. F. (1989). Infant-mother face-to-face interaction: Age and gender differences in
coordination and the occurrence of miscoordination. *Child Development.*

Urbach, D. R., et al. (2014). Introduction of surgical safety checklists in Ontario, Canada. *New England Journal of
Medicine.*

Vaswani, A., et al. (2017). Attention is all you need. *Advances in Neural Information Processing Systems.*

Weiskrantz, L., et al. (1974). Visual capacity in the hemianopic field
following a restricted occipital ablation. *Brain.*

Wiegreffe, S., & Pinter, Y. (2019). Attention is not not explanation. *Proceedings of EMNLP-IJCNLP.*

Wiener, N. (1960). Some moral and technical consequences of automation. *Science.*

Yackle, K., et al. (2017). Breathing control center neurons that promote arousal in mice. *Science.*

Zaccaro, A., et al. (2018). How breath-control can change your life: A systematic review on psycho-physiological
correlates of slow breathing. *Frontiers in Human Neuroscience.*

Zhang, C., et al. (2017). Understanding deep learning requires rethinking generalization. *International Conference
on Learning Representations.*
:::

::: small
For **{{release}}** ({{date}}). The lectures are quoted word for word from the build, and every word quoted from the
game is a DRAFT.
:::
