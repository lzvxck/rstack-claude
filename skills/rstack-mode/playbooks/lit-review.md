# Lit review

The survey that becomes the related-work section, plus a `refs.bib` in which every entry has been resolved against a real index. Runs after the gate, driven by the claim in `BRIEF.md`.

Ideation swept the landscape to choose a claim. This phase builds the argument that the chosen claim is not already known, which is a narrower and deeper job.

## Steps

1. **Read the brief.** The claim and the positioning from step 4 of the brief are your search targets. Everything you retrieve is judged by whether it bears on that claim.

2. **Partition the search and fan out.** Spawn `rstack-sonnet-high` workers in one message, one per partition, each following **lit-search**. Partition by community vocabulary, by method family, and by the adversarial query that would surface the paper that scoops you. Each worker returns records with persistent identifiers, never prose summaries of a field.

3. **Deduplicate and tier.** Merge results into `notes/literature.md`. Three tiers:
   - **Load-bearing.** Papers your positioning argument depends on. You must read these beyond the abstract.
   - **Contextual.** Cited to situate the work. Abstract-level reading is honest and sufficient.
   - **Rejected.** Retrieved and judged irrelevant, with one line of why. Keeping this tier stops the next sweep re-surfacing the same papers, and it is the evidence you looked.

4. **Read the load-bearing papers properly.** Fetch the full text. For each, record the claim, the evidence type, the setting, and specifically what it does not settle. Assign one `rstack-opus-high` worker per paper for the ones closest to yours, because the closest papers are where a shallow read costs you.

5. **Run contradiction-hunt.** Per the **contradiction-hunt** skill, against the central claim. Output goes to `notes/contradictions.md`. This is not the same as the survey. It is an active search for work that says you are wrong.

6. **Build refs.bib through cite-check.** Every entry retrieved, never typed from memory, per **principle-no-fabricated-citations**. Every entry carries a DOI, arXiv ID, or OpenAlex ID. An entry that will not resolve does not enter the file.

7. **Write the positioning paragraph.** Not the section yet, the argument. Three to five sentences establishing why the claim is open. Per **principle-position-against-prior-work**, name papers and deltas, and concede the closest overlap rather than hiding it. If this paragraph is hard to write honestly, that is the finding, and it routes to escalation 2.

8. **Check for the scoop.** Explicitly ask whether anything retrieved establishes the claim in `BRIEF.md`. If yes, stop and escalate to the user with the paper, the overlap, and what is left. Do not reframe around it on your own authority.

## Reply

What the field establishes that bears on the claim. The three closest works and the delta for each. Anything that contradicts us and how we answer it. The count of entries in `refs.bib` and confirmation that every one resolved. Then whether the claim is still open, stated plainly.
