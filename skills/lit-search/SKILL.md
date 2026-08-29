---
name: lit-search
description: Use whenever you need to know what the literature says. Searches OpenAlex, Crossref, arXiv, and Semantic Scholar through a no-key script, plus the open web. Never answer a literature question from memory.
---

# Lit search

Your training data has a cutoff and this field moves in weeks. Every literature question is answered by retrieval, never by recall. A remembered paper is a hypothesis to verify, not a citation.

## The tool

`scripts/scholar.py`, standard library Python, no API key. Set `SCHOLAR_MAILTO` to your email for the OpenAlex and Crossref polite pools, which are noticeably faster.

```
python scripts/scholar.py search "trajectory learning agent policy" --limit 25
python scripts/scholar.py search "..." --source arxiv --from-year 2025
python scripts/scholar.py resolve "The AI Scientist"
python scripts/scholar.py bibtex 10.48550/arXiv.2408.06292
```

Use `WebSearch` and `WebFetch` alongside it, not instead of it. The indexes give you resolvable records. The web gives you what is happening this month, which for preprints and blog-published work is often ahead of the indexes.

## Which source for what

- **OpenAlex.** Default. Broadest coverage, aggregates Crossref, PubMed, arXiv, and ORCID. Start here.
- **arXiv.** Anything from the last eighteen months in ML. Most of what matters appears here first and may never be indexed elsewhere.
- **Semantic Scholar.** Strong CS coverage, good abstracts, useful for citation context.
- **Crossref.** Authoritative for published DOIs. Use it to resolve a preprint to its published version.

No single index is complete. A claim that nothing exists requires at least two sources and the open web.

## How to search

**Partition, then fan out.** One `rstack-sonnet-high` worker per partition, all spawned in one message. Partitions come from vocabulary, not from your framing.

The same idea has different names in different communities and each community cites only itself. For self-improving agents, at minimum: self-improving and self-evolving agents, agent memory and experience replay, continual and lifelong learning, RL from execution feedback, automated science and research agents, and prompt or policy optimisation. Search each with that community's own words.

**Search adversarially.** One worker whose only job is to find the paper that makes yours unnecessary. Give it the claim and tell it to search the way a competitor would phrase it, not the way you do. This worker earns its cost the one time it fires.

**Follow the graph.** For any load-bearing paper, look at what it cites and what cites it. The paper that scoops you is usually one hop from the paper you already found.

## What a worker returns

Records, never a summary of a field. Each record needs a persistent identifier, the title as the index has it, year, venue, and one sentence on what it claims and what kind of evidence backs it.

A worker that returns three paragraphs of prose about the state of the art has failed, whatever the prose says. You cannot cite prose and you cannot check it.

## What to do with results

- Merge into `notes/literature.md`, tiered load-bearing, contextual, rejected.
- Load-bearing papers get read beyond the abstract. Fetch the full text.
- Every paper that will be cited goes through **cite-check** before it enters `refs.bib`.
- An empty result is a real finding. Record the queries you ran, so the next sweep does not repeat them and so you can say honestly what you looked for.

Related: **cite-check**, **contradiction-hunt**, **principle-position-against-prior-work**, **principle-no-fabricated-citations**.
