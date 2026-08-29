# Research brief

`BRIEF.md` is the contract. It states what the paper claims, what would falsify it, and what will be run. The user signs it, and the signature is what unlocks autonomous execution. Everything downstream is measured against this file, so vagueness here becomes drift everywhere.

Write it with the user, in conversation. Do not generate it and ask for approval. Draft, argue, revise.

## Steps

1. **Create the workspace.** The layout in the `rstack-mode` Workspace section, at `<paper-slug>/`. Create `DECISIONS.tsv` with its header in the same step, per the **decision-log** skill. The trail starts now, not when the autonomous phase begins.

2. **Write the claim.** One sentence, no conjunctions, in the falsifiable form from **principle-falsifiable-claim**. Then the falsifier as its own sentence. If you cannot write the falsifier, the claim is not ready and the rest of the brief is premature.

3. **Write the scope, both halves.** What this paper establishes, and explicitly what it does not. The second half is the one that saves you, per **principle-one-paper-one-idea**. Every attractive adjacent contribution goes in a "not this paper" list, by name, so that when it resurfaces in month two you can point at the line.

4. **Position it.** The three closest works from ideation, each with what they showed and what they left open. This is the seed of related work and it is also the check that the claim is still worth making. If step 2 changed the claim, redo this against the new claim, because prior work that was distant from the old framing may be adjacent to the new one.

5. **Pre-register the protocol.** Per **principle-baseline-honesty**, **principle-ablate-what-you-claim**, and **principle-variance-discipline**:
   - Metrics, with what each one measures and how it is computed. Deterministic instrumentation wherever possible.
   - The Goodhart pass from **principle-goodhart-awareness**. For each metric, the degenerate strategy it admits and the structural reason your setup rejects it. Gates named as gates.
   - Arms, including the trivial floor and the strongest baseline a reader would reach for.
   - Ablations, one per claimed mechanism, in the table form from that principle.
   - Seeds, and the budget for each arm, matched across arms or explicitly asymmetric.
   - The decision rule. What result counts as the claim holding, written before any data exists. This is the single most valuable line in the file.

6. **Write the threats to validity.** Three to five, concrete. Confounds you cannot remove, populations you cannot generalise to, instrumentation you have to trust. Each one gets the sentence a hostile reviewer would write. These become the Limitations section verbatim, so writing them now costs nothing later.

7. **Write the target.** arXiv preprint unless stated otherwise. Page budget, figure budget, and the deadline if there is one. A page budget set now prevents the drafting phase producing twenty pages that have to be cut by someone who has fallen in love with them.

8. **Red-team the brief before the user signs it.** Spawn `reviewer-2` against `BRIEF.md`. It reviews the plan, not a draft, and the question is whether this protocol could establish this claim. A brief that reviewer-2 can sink is a brief that will produce a paper reviewers sink, and it is a hundred times cheaper to fix here. Fold the findings in, or record in `DECISIONS.tsv` why you rejected each one.

9. **Get the signature.** Present the brief and ask directly. Do not proceed on silence, and do not proceed on "looks good" if the user has not engaged with the decision rule in step 5. That line is the one they must actually agree to, because it is the line that will later force an escalation neither of you wants.

10. **Log the signature.** One row in `DECISIONS.tsv` recording that the brief was signed, with the claim and the decision rule quoted. This row is what the autonomous phase checks against when it asks whether something is in scope.

## Reply

The claim and its falsifier, quoted. The decision rule, quoted. What you and the user disagreed about and how it resolved. What reviewer-2 attacked and what you did about each finding. Then the explicit ask for the signature.
