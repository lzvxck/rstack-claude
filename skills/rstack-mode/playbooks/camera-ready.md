# Camera ready

The paper survived two clean panel rounds. This phase makes it submittable and honest about how it was made. Submission itself is always the user's click.

## Steps

1. **Verify the exit condition.** Two consecutive panel rounds with no Act-On findings, both recorded under `review/`. If not, go back to `playbooks/revision.md`. This phase does not lower the bar to reach itself.

2. **Final claim-audit.** Per **principle-claim-evidence-discipline**, across the built PDF rather than the source, since the built artifact is what a reader sees and inclusion errors can drop a section silently.

3. **Final cite-check.** Per **principle-no-fabricated-citations**, every entry in `refs.bib` resolved to a persistent identifier, every in-text citation present in the bibliography, no bibliography entries that nothing cites, and preprint versus published versions correct.

4. **Verify every number in the paper traces to `experiments/results/`.** Rerun the extraction script and diff against the tables in the source. A number in the paper that the script does not produce is a number someone typed, and it is wrong more often than anyone expects.

5. **Write the reproducibility statement.** What code is released and where, exact model identifiers with version strings and the dates runs were executed, the task set and its selection procedure, seeds, and the total compute and cost. Enough that a reader could rerun it, or a clear statement of what they could not.

6. **Write the LLM usage disclosure.** This is not optional and it is not boilerplate. Venues now desk-reject undisclosed LLM use, and a preprint that is later submitted carries the same obligation. State which parts of the work used AI assistance, at what level, and confirm the authors take responsibility for all content including every claim and every citation. `DECISIONS.tsv` is the evidence behind this statement, so it must be accurate. See `../references/venue-norms.md`.

7. **Author responsibility pass.** The user reads the paper. Not skims. This step exists because the disclosure in step 6 asserts that a human stands behind every claim, and that assertion has to be true. Ask for it explicitly and wait.

8. **Build the submission package.** Per **latex-build** in submission mode. Compiles from a clean directory, fonts embedded, figures at usable resolution, page budget met, no `\todo` or draft-mode artifacts left in the source, and the arXiv upload tarball produced and test-built.

9. **Final full-paper read by two lanes.** One `rstack-fable-max` for the argument and whether the paper delivers what the abstract promises, one `rstack-opus-max` for consistency of every number, symbol, reference, and cross-reference between sections. These are different jobs and one reader does them badly.

10. **Hand it to the user. Do not submit.** Present the package, the disclosure, the reproducibility statement, and the known weaknesses. Uploading to arXiv, posting a preprint, or emailing a collaborator is outward-facing and always the user's action.

## Reply

Where the built PDF is. Page count against budget. Confirmation that every number traces to the extraction script. The disclosure text, quoted in full so the user reads exactly what it asserts. The known weaknesses a reader will find, stated plainly. Then the explicit ask for the author responsibility read.
