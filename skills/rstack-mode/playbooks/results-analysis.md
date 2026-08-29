# Results analysis

Turn raw runs into tables, figures, and a verdict on the claim. The verdict is delivered by the decision rule written in `BRIEF.md` before any data existed, not by reading the numbers and deciding what they mean.

## Steps

1. **Re-read the decision rule in `BRIEF.md` before looking at any number.** Quote it into your working notes. This ordering is the entire point. A rule read after the data is a rule bent by the data.

2. **Extract with the script, never by hand.** The extraction script from `experiments/protocol.md` reads `experiments/results/` and emits the tables. Rerun it from scratch, so the numbers in the paper are reproducible by rerunning one command. A number that exists only because someone read a log is a number that cannot be checked.

3. **Compute variance before means.** Per **principle-variance-discipline**, for each arm report central tendency and spread over seeds, and state the noise floor of the system against itself. Look at that floor before looking at any between-arm gap. Most gaps in agent research do not survive it.

4. **Apply the decision rule and write the verdict.** One sentence. The claim held, held partially with the boundary named, or did not hold. Write this sentence before writing any prose about the results, and do not adjust it afterwards.

5. **Read the ablations.** Per **principle-ablate-what-you-claim**, each ablation licenses exactly one mechanism sentence. A flat ablation removes the corresponding sentence from the paper. Do it now, while the mapping is in front of you, rather than in drafting when the sentence has already been written and feels earned.

6. **Hunt your own confounds.** For the headline result, name every alternative explanation you can construct, then say which the design rules out and which it does not. Compute budget, task ordering, model version drift, selection of the task set, and infrastructure failures landing unevenly across arms. What survives goes into Limitations, per **principle-report-what-failed**. Spawn `reviewer-2` against the results tables with the confound question specifically, because your own attachment to the result is now at its highest.

7. **Build the figures.** One figure per question a reader asks, not one per thing you measured. Every figure carries error bars or an explicit statement of why it cannot. Axes labelled with units, and the baseline visible in the same frame as the method. A figure that only shows your arm is an advertisement.

8. **Write the honest results narrative into `notes/results.md`.** Every arm, including the ones that lost. Every ablation, including the flat ones. Every deviation from `DECISIONS.tsv` that affects interpretation. This file is the source the drafting phase writes from, so anything omitted here disappears from the paper.

9. **Escalate if the claim was falsified.** This is escalation 1 from `rstack-mode`. Bring the data, the decision rule, and two or three honest reframings the data would support. Do not pick one and present it as the paper. Per **principle-report-what-failed**, the falsified prediction is a result, and the reader has to learn that it failed.

## Reply

The verdict sentence first. Then the noise floor and whether the headline gap clears it. Then each ablation and the mechanism sentence it does or does not license. Then the confounds that survived. Then what this means for the paper, including whether the brief needs to change.
