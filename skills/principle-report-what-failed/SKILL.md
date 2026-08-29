---
name: principle-report-what-failed
description: Apply when results come back mixed, negative, or weaker than the brief predicted. The failure goes in the paper. Suppressing it is the thing that gets papers retracted and reputations spent.
---

# Report what failed

The instinct is to present the runs that worked. It is the single most corrosive instinct in empirical research, and in an automated pipeline it is worse, because nobody watched the runs that were discarded.

## What must appear

- **Every configuration you ran with the intent of reporting it.** Deciding after the fact that a run "was not really the final setup" is exactly the move this principle exists to block. If you would have reported it had it worked, report it.
- **The seeds or splits that disagreed with the headline.** See [[principle-variance-discipline]].
- **The ablation that did not move.** A mechanism claim with a flat ablation is a dead mechanism claim. Say so.
- **The baseline you could not beat.** Naming it costs you a sentence. Having a reviewer find it costs you the paper.

## Where it goes

Negative and mixed results are not an appendix dumping ground. Put them where a reader forms their belief.

- A result that contradicts the central claim goes in the results section, in the main table.
- A result that bounds the claim goes in a **Limitations** section that names the boundary concretely. "We evaluate on a single codebase and a single model family, so we cannot separate policy quality from model-specific idiosyncrasy" is a real limitation. "Future work could explore more settings" is not.
- A result that is genuinely orthogonal goes in an appendix, with a pointer from the main text.

## The reframing trap

When results falsify the claim, there is a legitimate move and an illegitimate one that look identical from inside.

**Legitimate.** The data supports a different, narrower, still-interesting claim. You go back to `BRIEF.md`, you rewrite the claim, you say in the paper what you originally expected and what you found instead, and the falsified prediction becomes part of the contribution.

**Illegitimate.** You keep the original framing and soften the language until the result fits. Nothing in the paper records that a prediction failed.

The tell is whether the reader learns that you were wrong. If they do not, you did the illegitimate one. Under rstack this is an escalation to the user, never a silent edit.

Related: [[principle-falsifiable-claim]], [[principle-claim-evidence-discipline]], [[principle-variance-discipline]].
