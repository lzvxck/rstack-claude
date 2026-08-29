---
name: principle-one-paper-one-idea
description: Apply when scoping a paper, or when a second contribution starts growing inside the first. A paper defends one claim. Everything else is a future paper, a section, or a cut.
---

# One paper, one idea

A paper is not a report on what you built. It is an argument for one claim. The reader has to be able to say what the paper showed in a sentence, and if they cannot, the paper did not land regardless of how much work went into it.

## The test

Write the claim in one sentence with no conjunctions. If you need "and" to join two things that could each stand alone, you have two papers.

"Evolved behavioural policies improve agent task success over hand-written policies" is one claim. "Evolved behavioural policies improve task success, and we introduce a new trajectory schema, and we release a benchmark" is three, and the reader will remember none of them.

## What to do with the rest

- **A supporting result** stays, as evidence for the one claim.
- **An independent contribution** becomes a future paper. Note it in `BRIEF.md` under scope, so you do not rediscover it later and think it was forgotten.
- **A thing you built because you needed it** goes in an appendix or a repo, not the contribution list. Infrastructure is not a contribution unless the paper is about the infrastructure.

## Why it bites

Multi-contribution papers fail in a specific way. Each contribution gets a third of the space, so none of them gets the ablations and baselines that would make it convincing, and a reviewer rejects the paper for being underevidenced across the board. A single claim with three ablations beats three claims with one apiece, every time.

## The pressure to violate it

The pressure is real and it comes from wanting credit for all the work. Resist it. The work does not disappear. It appears in the next paper with room to breathe.

Related: [[principle-falsifiable-claim]], [[principle-position-against-prior-work]].
