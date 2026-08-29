---
name: principle-variance-discipline
description: Apply when reporting any number. A single run is an anecdote. Report seeds, spread, and whether the comparison survives them.
---

# Variance discipline

The gap between two systems is meaningless without the noise floor of one system against itself. This is the most common reason a reported improvement fails to replicate, and in LLM-agent work the noise floor is enormous.

## The minimum

- **At least 3 seeds**, 5 or more where cost allows, for every arm you compare. Not just yours.
- **Report spread**, not just the mean. Standard deviation, or min and max, or a confidence interval. Pick one and use it everywhere.
- **State the comparison in terms of the spread.** "62.1 vs 58.4" is not a result. "62.1 (sd 1.2) vs 58.4 (sd 3.9) over 5 seeds" is, and it tells the reader the honest thing, which is that these overlap.
- **Never report more precision than the variance supports.** If the spread is 4 points, do not write 62.13.

## Sources of variance specific to agent and LLM research

These are the ones that get forgotten, and each one can dominate your effect.

- **Sampling temperature and decoding.** Report it. Temperature 0 is not deterministic across providers or batch sizes.
- **The model version behind an API name.** A provider can change the model under a stable name mid-experiment. Record the exact version string and the run dates.
- **Task order and history.** For any system with memory or a growing policy, the order tasks arrive changes the result. Shuffle across seeds, or the ordering is a confound.
- **Prompt and harness version.** Pin them. A harness change between arms invalidates the comparison.
- **Non-determinism in tool execution.** Network, timeouts, and rate limits produce failures that look like task failures. Separate infrastructure failure from task failure in the reporting.

## When you cannot afford seeds

Say so, plainly, in the paper. "Budget permitted a single run per arm, so these differences should be treated as suggestive" is honest and survives review. Presenting a single run with two decimal places and no caveat does not.

## The test before you write the sentence

Before writing "our method outperforms", ask whether you would bet on the ranking holding if you reran every arm tonight with different seeds. If not, the honest sentence is that the results are inconclusive, and that sentence belongs in the paper.

Related: [[principle-baseline-honesty]], [[principle-report-what-failed]], [[principle-claim-evidence-discipline]].
