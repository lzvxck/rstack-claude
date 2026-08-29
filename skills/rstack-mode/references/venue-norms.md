# Venue norms

What the target venue requires, and the one requirement that now has teeth.

## LLM usage disclosure

This changed recently and it is enforced. Treat it as a hard requirement on every paper this workflow produces, including preprints that might later be submitted.

- **ICLR 2026** treats undisclosed LLM use as grounds for immediate rejection.
- **NeurIPS 2026** requires disclosure of methodologically significant or non-standard LLM and agent use, holds authors fully responsible for all content including text, figures, and references, and has desk-rejected submissions that could not evidence policy compliance when challenged.

The rules differ per track at the same venue. Check the specific track before submitting, and check it again close to the deadline, because these policies have been changing between cycles.

**What this means here.** A paper produced with this workflow used AI assistance heavily and must say so. The disclosure is written at camera ready, backed by `DECISIONS.tsv`, and it must be accurate rather than minimising. The author responsibility step is not a formality. The disclosure asserts a human stands behind every claim and every citation, and that assertion has to be true before it is written.

A disclosure that is honest costs nothing. A disclosure that is discovered to be incomplete costs the paper and more.

## arXiv

The default target for this workflow. No peer review, no checklist, and a permanent public record.

- **Endorsement.** A first-time submitter to a category may need endorsement from an established author in it. Sort this out before the paper is finished, not the night you want to post.
- **Licence.** Chosen at submission and effectively permanent. CC BY 4.0 is the common choice for open work.
- **Versioning.** v1 is permanent. It cannot be deleted, only superseded by v2. Everything the red-team panel would have caught is public forever. This is the argument for the two-clean-rounds exit condition.
- **Cross-lists.** `cs.LG`, `cs.AI`, `cs.CL`, `cs.SE`. Pick the primary where your reviewers read, and cross-list where your users read.
- **Format.** LaTeX source, not a PDF, for anything that is not a special case. Include the `.bbl` so arXiv does not run bibtex. Test-build from a clean directory first, per **latex-build** `--arxiv`.
- **Timing.** Announcement is on a schedule with a daily cutoff, and posting order affects visibility on the day.

## Conference tracks, when one is the target

- **Page limits are hard.** The limit excludes references and appendices at most ML venues, but confirm per venue. Over by a line is a desk reject at several.
- **Paper checklist.** NeurIPS and several others require one covering reproducibility, ethics, limitations, and societal impact. It is graded and reviewers see it. Answering "yes" where the paper does not support it is worse than answering "no" honestly.
- **Anonymisation.** Double-blind venues forbid identifying repository links, acknowledgements, and self-citation phrased as "our previous work". Check the arXiv-preprint policy too, since venues differ on whether a public preprint is allowed during review.
- **Reproducibility statement.** Increasingly required. Model versions with exact version strings, run dates, seeds, task selection procedure, compute, and cost.
- **Rebuttal.** A separate phase with a strict word limit. Answer the reviewer's actual question, concede what is right, and never argue that a reviewer failed to understand.

## The check before any submission

1. Page limit met, in the venue's own template.
2. Anonymisation correct, if the venue is double-blind.
3. Checklist completed honestly, where one exists.
4. Reproducibility statement present.
5. LLM disclosure present, accurate, and backed by `DECISIONS.tsv`.
6. The user has actually read the paper and stands behind every claim in it.

Item 6 is the one that cannot be automated, and it is the one the other five depend on.
