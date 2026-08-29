---
name: contradiction-hunt
description: Use when a claim is written into the brief or the paper, and again in every red-team round. Actively searches the literature and the web for work that disputes the claim, rather than for work that supports it.
---

# Contradiction hunt

A literature review looks for what is relevant. This looks for what would make you wrong. They return different papers, because search engines and your own attention both favour agreement, and you will not stumble across the refutation by reading around the topic.

Run it at the brief, at lit-review, and in every red-team round. The last one matters most. Six weeks pass between the survey and the submission, and in this field six weeks is a lot of arXiv.

## Step 1, state what would refute the claim

Before searching, write out what a refutation would look like. Concretely.

- A paper reporting the opposite effect in a comparable setting.
- A paper showing the effect vanishes under a control you did not run.
- A paper showing your baseline was weak, or that a simpler method matches you.
- A paper establishing the same result first, which is not a contradiction but is the same escalation.
- A methodological result showing your metric does not measure what you say it measures.

Each of these is a different search. Write all five.

## Step 2, search in the refuter's vocabulary

The hardest part. You will naturally search in the words that describe your result, and those words retrieve work that agrees with you.

- Search the negation. If you claim learned policies beat hand-written ones, search for hand-written prompts matching learned ones, for the failure of policy learning, and for negative results in agent memory.
- Search the critique genre directly. Terms like "a critical look at", "do we really need", "reproducibility of", "revisiting", and "on the limitations of" front-load the papers that dispute a consensus.
- Search the method you are beating, in its own community's words, and read what its proponents published recently.
- Search for the confound by name. If task ordering could explain your gain, search for order effects in that setting.

## Step 3, cover both the indexes and the live web

Indexes lag. Use **lit-search** for records, and `WebSearch` for the last few months, workshop papers, and negative results that appear on blogs and never get indexed. In agent research a substantial fraction of what would refute you was never formally published.

## Step 4, triage what you find

| Finding | What it is | What to do |
|---|---|---|
| **Direct contradiction** | Opposite result, comparable setting | Address it in the paper by name. Say why the settings differ, or concede. |
| **Scope limit** | The effect holds, but not where they looked | Goes into Limitations, concretely. |
| **Scoop** | They already established your claim | Escalation 2. Stop and go to the user. |
| **Methodological critique** | Your metric or design is known to be flawed | Route to experiments. This is the expensive one and the one you cannot write around. |
| **Apparent, not real** | Looks contradictory, is not | Record it in `notes/contradictions.md` with the reason. It will resurface, and next time you will have the answer ready. |

## Step 5, write it down

Everything goes in `notes/contradictions.md`, including the searches that found nothing and the queries you ran. A hunt that finds nothing is a result, and it is only a result if you can say what you searched for.

Every direct contradiction gets a sentence in the paper. Addressing the paper that disputes you is what a reviewer in the area is checking for, and silence reads as either ignorance or evasion.

## Fan-out

One `rstack-sonnet-high` worker per refutation shape from step 1, all spawned in one message, each with web access. Give each the claim and its assigned refutation shape, and require records with identifiers rather than prose.

Related: **lit-search**, **principle-position-against-prior-work**, **principle-report-what-failed**.
