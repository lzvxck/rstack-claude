---
name: principle-ablate-what-you-claim
description: Apply when the paper claims a specific mechanism produces an effect. One ablation per claimed mechanism, or the claim comes out.
---

# Ablate what you claim

An end-to-end improvement tells you the system is better. It does not tell you why, and every sentence in your paper that says why is an unbacked claim until an ablation backs it.

## The mapping

Build the table before you run anything.

| Claimed mechanism | Ablation that isolates it | What a null result would mean |
|---|---|---|
| The evolved policy carries the gain | Same system, policy replaced by an empty file | The gain is the harness, not the policy |
| Cross-session learning matters | Same system, memory cleared between tasks | The gain is within-session, not learned |
| The correctness gate prevents regression | Same system, gate removed | The gate is inert on this corpus |

Every row of the mechanism column corresponds to a sentence you want to write. If a sentence has no row, either add the ablation or delete the sentence.

## The rule the table enforces

You may claim exactly the mechanisms you ablated. Not one more. "We attribute the improvement to X" requires the X ablation, full stop.

## Reading a null ablation honestly

An ablation that does not move is a real result and usually a more interesting one than the positive. It means the component you thought mattered does not, on this corpus, at this scale. Report it and say what it implies. A component that survives a null ablation and stays in the system without comment is the paper telling a reader you did not look.

## Cost

Ablations are expensive and this is the reason they get cut. Budget them in `experiments/protocol.md` before the first run, when they are still cheap to schedule. Deciding to ablate after the main runs are done means rerunning everything, which is when they get dropped and the mechanism claims stay in anyway.

Related: [[principle-falsifiable-claim]], [[principle-baseline-honesty]], [[principle-report-what-failed]].
