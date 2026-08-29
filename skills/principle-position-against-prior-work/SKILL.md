---
name: principle-position-against-prior-work
description: Apply when writing related work or stating the contribution. Name the specific papers and the specific delta. An honest small delta beats novelty theater.
---

# Position against prior work

Related work is not a list of things that exist. It is the argument that your claim is not already known. A reviewer reads it to find the paper that makes yours unnecessary, so you should find that paper first.

## The form

For each closest work, three sentences. What they did. What they showed. What they did not settle that you do.

> Lu et al. automate the full research loop end to end and produce workshop-accepted papers. They establish that the pipeline runs. They do not measure whether the learning component contributes, because their system has no arm with it disabled. We supply that arm.

Compare to the version that says nothing.

> Prior work has explored automated research pipelines [12, 14, 19]. However, these approaches have limitations.

The second is a reviewer's cue that you did not read them.

## Novelty theater, and the tells

- **"To the best of our knowledge, the first."** Almost never true, easy to disprove, and it converts a reviewer into an adversary hunting for the counterexample. Say what is different instead.
- **Differentiating on the setting rather than the finding.** "Unlike prior work, we study this in the agent setting" is not a delta unless the setting changes the answer. Say how it changes the answer.
- **Citing a whole literature to bury the one paper that overlaps.** Reviewers in the area know which paper you skipped. Cite it early and address it directly.
- **Inflating a delta.** If the delta is "we ran the ablation they did not", say exactly that. It is a real contribution and it is more credible stated small.

## The mandatory search

You do not know the prior work from memory. Your training data has a cutoff and this field moves in weeks. Run **lit-search** across the indexes, and specifically search for the paper that would make yours redundant, using the words a competitor would use rather than your own framing. Then run **contradiction-hunt** on your central claim.

If you find the paper that already did it, that is an escalation to the user, not a rewrite of the framing to route around it.

## The honest ending

The best related-work sections concede something. "The closest work to ours is X, which reports a similar effect at smaller scale. Our contribution is the ablation isolating the mechanism, and a negative result on transfer that X did not test." That is a paper someone trusts.

Related: [[principle-one-paper-one-idea]], [[principle-no-fabricated-citations]], [[principle-falsifiable-claim]].
