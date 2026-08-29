---
name: principle-no-fabricated-citations
description: Apply to any reference, anywhere. Resolve every citation against a real index before it enters refs.bib, or delete it. Never write a bibliography entry from memory.
---

# No fabricated citations

This is the failure mode that identifies an LLM-written paper instantly, destroys the credibility of everything around it, and is entirely preventable. It is a hard rule with no exceptions.

## The rule

**Never write a `.bib` entry from memory.** Not the title, not the year, not the venue, not the author list. Every entry enters `refs.bib` by being retrieved from an index and pasted, never by being recalled and typed.

Memory is unreliable in a specific and dangerous way here. Plausible-looking references are exactly what a language model produces when it does not know. A wrong year is a typo. An invented paper is misconduct, regardless of intent.

## The mechanics

Resolve through **cite-check**, which queries OpenAlex, Semantic Scholar, arXiv, and Crossref. For every entry you need three things.

1. A **persistent identifier**. DOI, arXiv ID, or an OpenAlex work ID. Not a URL to a homepage.
2. **Title and author list as they appear in the record**, not as you remember them.
3. **The correct venue and year.** Preprint and published versions differ, and citing the preprint of a paper that appeared at a venue three years earlier reads as carelessness.

An entry that cannot be resolved does not go in the paper. There is no "probably exists" tier.

## The claim behind the citation

Resolving the reference is half the job. The other half is that the cited work actually supports the sentence citing it. The recall failure mode has a sibling: a real paper cited for a claim it does not make.

For every citation supporting a specific factual or numerical claim, confirm the claim appears in the abstract or in a section you actually read. A citation used for general context ("agentic systems have been widely studied") carries a lower bar. A citation used as evidence ("X report a 12 point gain") must be checked against the source.

## Self-citation and unpublished work

Citing your own unpublished artifacts is legitimate and must be honest about status. "Technical report, 2026" or "software, available at ..." is fine. Dressing an internal design document up as a publication is not.

Related: [[principle-claim-evidence-discipline]], [[principle-position-against-prior-work]].
