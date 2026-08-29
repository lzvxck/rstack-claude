# Revision

Act on the findings from a red-team panel. Every finding gets routed, and the routing is the whole job. Most findings are not prose problems, and fixing a prose problem when the real defect is a missing baseline is how a paper gets polished into rejection.

## Steps

1. **Read the panel report at `review/panel-<n>.md` in full.** Consensus findings, raised independently by two or more reviewers, are the highest signal and get handled first.

2. **Route every finding to exactly one destination.** Write the routing table before fixing anything.
   - **To experiments.** A missing baseline, a missing ablation, an unruled-out confound, insufficient seeds. This is the expensive route and it is the one most often misrouted to prose. If the fix requires a number you do not have, it goes here.
   - **To literature.** An uncited related work, a claim about the field that is wrong, a scoop risk. Goes to **lit-search** and **contradiction-hunt**.
   - **To prose.** The claim is overstated relative to the evidence, a section is unclear, a figure does not show what the text says. Fix by weakening to what the evidence supports, never by adding emphasis.
   - **To the user.** A genuine judgment call, or a finding that implies the claim is wrong. Escalations 1 and 3.
   - **Dismissed.** With a concrete reason, logged. A reviewer without full context can be wrong, and reviewer-2 in particular is calibrated to be harsh. Dismissing is legitimate. Dismissing silently is not.

3. **Log the routing.** One `DECISIONS.tsv` row per finding, with the route and the reason. The next panel round reads this, which stops it re-raising what you already answered and lets it check whether your answer held.

4. **Execute the expensive route first.** Experiments have the longest lead time and their outcome changes what the prose should say. Fixing prose before the new numbers arrive means writing sentences twice, and the second write is the one that gets rushed.

5. **When new results arrive, rerun results-analysis.** Not just the new arm. The decision rule applies to the full picture and a new baseline can change the verdict. Per **principle-report-what-failed**, if the new number falsifies the claim, that is an escalation and not a rewrite.

6. **Fix the prose findings by weakening, not by arguing.** The correct response to "this claim is overstated" is a smaller claim. It is never a longer defence of the large one. A reviewer who was unconvinced by the evidence will not be convinced by more confident phrasing.

7. **Rerun claim-audit, cite-check, academic-writing, and latex-build.** Revisions introduce bare claims and broken references at a high rate, because sentences get edited without their supporting citation being rechecked.

8. **Rerun the panel.** A fresh panel, not a resumed one, per the **red-team-paper** skill. Pass it the previous round and the routing table so it can check your answers rather than repeat its questions.

9. **Stop when two consecutive rounds produce no Act-On findings.** That is the exit condition for the loop and it goes to `playbooks/camera-ready.md`. One clean round is not enough, because panels are stochastic and a single clean round is as likely to be luck as convergence.

## Reply

The routing table, every finding with its destination and reason. What went to experiments and what it will cost. What you dismissed and why. Whether the verdict sentence changed. Then whether this round was clean, and how many consecutive clean rounds you now have.
