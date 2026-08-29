---
name: principle-falsifiable-claim
description: Apply when writing the contribution, the abstract, or the research brief. State the claim so a reviewer could kill it with a specific experiment, then name that experiment yourself.
---

# Falsifiable claim

A claim that cannot fail is not a finding. It is a description. The difference between a paper and a blog post is that the paper states something that could have come out the other way, and then shows which way it came out.

## The form

Every claim in `BRIEF.md` and in the abstract takes this shape.

> Under **[conditions]**, **[intervention]** produces **[measured effect]** relative to **[baseline]**, and this would be false if **[observation]**.

The last clause is the one that gets skipped and the one that matters. Write it. It is the experiment a hostile reviewer would design, so you should design it first and run it.

## Failure shapes to catch

- **The tautology.** "Our method improves performance on the tasks where it improves performance." Nothing could falsify it.
- **The unfalsifiable qualifier.** "Can improve", "helps in some settings", "shows promise". These survive any result, which means they establish nothing.
- **The moving claim.** The abstract claims a general effect, the experiments show a narrow one, and the discussion quietly reverts to the general version. A reviewer who reads in order will catch this every time.
- **The claim with no baseline.** "Our agent achieves 64 percent." Compared to what?

## The discipline this enforces downstream

Once the falsifier is written, three things become mechanical instead of debatable. The experiment design has a target. The results section has a verdict to deliver. And when the falsifier fires, you already agreed in advance what that means, so you cannot rationalise your way past it.

If the result falsifies the claim, that is an escalation to the user, not a rewrite of the claim. See the Autonomy section of `rstack-mode`.

Related: [[principle-claim-evidence-discipline]], [[principle-report-what-failed]], [[principle-ablate-what-you-claim]].
