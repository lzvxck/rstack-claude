---
name: arena-framing
description: Use when choosing a title, an abstract, the contribution statement, or how to frame a result. Spawns competing framings in parallel, judges them against the evidence, and grafts the strongest parts into one. One attempt locks in the wrong framing.
---

# Arena framing

The title and the abstract are read a hundred times more than the paper. They are also the two artifacts most often written once, late, by a tired person who has stopped being able to see the work from outside.

A single attempt anchors. The second draft is always a revision of the first rather than an alternative to it. Parallel candidates from independent workers do not have that problem, because none of them has seen the others.

## When to run it

- Title and abstract, always.
- The contribution statement in the introduction.
- Framing a result that could be told more than one way, especially a mixed or negative one, where the framing choice is also an honesty choice.
- Any time you notice you are editing the same paragraph for the third time. That is anchoring, and this is the exit.

## Step 1, write the constraint sheet

Every candidate gets the same sheet, and gets nothing else. Not your current draft.

- The claim from `BRIEF.md`, verbatim.
- The verdict sentence from `notes/results.md`, verbatim.
- The three closest prior works and the delta.
- Hard limits. Word count, and what the paper may not claim.

Giving a worker your current draft defeats the exercise. It will produce a variation, and you already have a variation.

## Step 2, spawn candidates

Three to five, in one message, each on a different lane so the failure modes differ. Defaults `rstack-fable-max`, `rstack-opus-high`, `rstack-sonnet-high`, and a second `rstack-fable-max` with a different instruction.

Give each a different angle, because unassigned candidates converge on the same safe framing.

- **The mechanism angle.** Lead with what the system does.
- **The result angle.** Lead with the number and what it overturns.
- **The gap angle.** Lead with what nobody had measured.
- **The negative angle.** Lead with what failed and why that is the interesting part. Include this one even when results are positive. It frequently wins for papers whose real contribution is a careful null.

Each returns a title, an abstract, and a one-sentence contribution statement.

## Step 3, judge against the evidence

A separate `rstack-fable-max` judge, given the candidates and the constraint sheet, scoring on four axes.

- **Accuracy.** Does it claim exactly what the results support? A candidate that overclaims loses regardless of how good it reads. This axis is a gate, not a weight.
- **Specificity.** Would a reader know what was actually done, or could this abstract sit on fifty papers?
- **Findability.** Does the title contain the words someone searching for this would type?
- **Honesty about limits.** Does the abstract concede the boundary, or does it leave the reader to discover it in section 6?

## Step 4, pick a base and graft

Take the strongest candidate as the base, then graft specific parts of the losers into it. A losing abstract often has one precise sentence that beats anything in the winner. Name what you grafted and from where, so the choice is reviewable.

## Step 5, run it past the claim audit

The winning abstract goes through **claim-audit** against the results, sentence by sentence, before it lands. Abstracts overclaim more than any other section, because they are written to be compelling and there is no table next to them to keep them honest.

Related: **claim-audit**, **principle-falsifiable-claim**, **principle-position-against-prior-work**.
