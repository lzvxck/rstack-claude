---
name: cite-check
description: Use before any citation enters refs.bib and before any submission. Resolves every reference against real indexes and verifies that each cited work actually supports the claim citing it. Fabricated citations are the fastest way to lose a reader.
---

# Cite check

Two failures, and the second is the one people forget.

1. **The reference does not exist.** A plausible title, plausible authors, plausible year, no such paper. This is what a language model produces when it does not know, and it identifies an LLM-written paper instantly.
2. **The reference exists and does not say that.** A real paper cited for a claim it never makes. Harder to catch, equally damaging, and more common in careful drafts than the first.

Run both checks. Passing the first is not passing.

## Check 1, resolve every entry

Nothing enters `refs.bib` by being typed from memory. Every entry is retrieved and pasted.

```
python ../lit-search/scripts/scholar.py resolve "<title or DOI or arXiv id>"
python ../lit-search/scripts/scholar.py bibtex <doi>
```

For each entry require a persistent identifier, DOI or arXiv ID or OpenAlex work ID, and title, authors, venue, and year as the record has them rather than as you recall them.

An entry that does not resolve does not go in the paper. There is no probably-exists tier. If the work is real but unindexed, a technical report or a repository, cite it as what it is, with a URL and an access date, and say so.

## Check 2, verify the claim

For every in-text citation, classify it first, because the bar differs.

- **Evidential.** Attached to a specific factual or numerical claim. "X report a 12 point gain", "Y show that this fails under distribution shift." Fetch the abstract at minimum, the relevant section where the claim is precise, and confirm the claim is actually there. If it is not, either the citation is wrong or your sentence is.
- **Contextual.** Situating the work. "Agentic systems have been widely studied [3, 7, 11]." Confirm the papers are about that. No deeper read needed.
- **Positioning.** Naming what a specific paper did and did not do, per **principle-position-against-prior-work**. Highest bar of all. You must have read the paper. These are the citations a reviewer in the area checks first, because they are the ones that most often misrepresent.

## Check 3, preprint versus published

A preprint that later appeared at a venue should usually be cited in its published form. Resolve through Crossref and check. Citing the 2023 arXiv version of a paper that appeared at NeurIPS 2023 is a small thing that reads as carelessness, and reviewers notice it because it suggests the citation came from memory.

## Check 4, at submission

- Every `refs.bib` entry has a persistent identifier.
- Every in-text `\cite` key exists in `refs.bib`. The build catches this, so run **latex-build**.
- Every `refs.bib` entry is cited by something. Orphans are usually leftovers from a cut section.
- Spot check at least five evidential citations against their sources by hand, chosen at random rather than chosen by you.

## Fan-out

For a large bibliography, one `rstack-sonnet-high` worker per batch of ten entries, each returning resolved status and the identifier per entry. Verification of evidential and positioning citations goes to `rstack-opus-max`, because it requires actually reading the source rather than matching a title.

Related: **lit-search**, **principle-no-fabricated-citations**, **principle-claim-evidence-discipline**.
