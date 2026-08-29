---
name: red-team-paper
description: Use for "red team this paper", "review this draft", "attack this", "would a reviewer buy this", or before any submission. Multiple models attack the draft from independent angles, one hunts the literature for contradictions, and a lead judge routes every finding.
---

# Red team paper

Spawn a panel of reviewers against a draft. Each model gets the same draft and the same rubric. The adversarial signal comes from model-tier diversity rather than assigned personas, because models differ in what they fail to notice. Agreement across models is high-confidence signal. A lone finding is worth reading and worth weighting lower.

The deliverable is a routed verdict, not edits. This skill never modifies the paper.

## Step 1, assemble the packet

The panel reviews the built PDF or the full source, plus the grounding it needs to judge whether the paper delivers what it promised.

- `paper/` or the built PDF
- `BRIEF.md`, so reviewers can see the claim the paper committed to and the decision rule
- `notes/results.md`, so a reviewer can check the paper against what was actually found
- `DECISIONS.tsv`, so deviations are visible
- The previous `review/panel-<n-1>.md` and its routing table, if this is not round 1

A reviewer who cannot see `BRIEF.md` cannot catch the most important defect, which is a paper that quietly claims something different from what was pre-registered.

## Step 2, state the intent

Write one paragraph. What does this paper claim, and what evidence does it offer. Derive it from `BRIEF.md` and the abstract. If those two disagree, stop, because that disagreement is the finding and it outranks everything the panel would produce.

Reviewers challenge whether the paper establishes the claim. They do not challenge whether the claim is worth making. That was settled at the gate.

## Step 3, spawn the panel

Launch all reviewers in a single message. Use the `red team reviewers` list from `~/.claude/rstack-models.md` when present, otherwise these defaults.

| Reviewer | Default lane | Angle |
|---|---|---|
| A | `rstack-fable-max` | Full review against the rubric |
| B | `rstack-opus-high` | Full review against the rubric |
| C | `rstack-sonnet-high` | Full review against the rubric |
| Hostile | `reviewer-2` | Find the one thing that sinks it |
| Literature | `rstack-sonnet-high` | **contradiction-hunt** against the central claim, with web access |

All reviewers are read-only. Say so explicitly in the prompt. Fill `references/reviewer-prompt.md` with the intent, the packet paths, and `references/rubric.md`.

The Literature reviewer is not optional and is not a duplicate of lit-review. Its job is to search now, against the paper as it currently stands, for work published since the survey that contradicts or scoops the claim. This catches the failure where a survey ran in week one and the paper ships in week six.

## Step 4, synthesize

1. Parse all findings.
2. Mark consensus. Raised independently by two or more reviewers is the highest signal available.
3. Mark lone findings. Read them, weight them lower, and never dismiss one just because it is alone. Reviewer-2 findings are frequently alone and frequently right.
4. Deduplicate. Different models describe the same defect in different vocabulary. Merge and record who raised it.
5. Record disagreements. One reviewer flagging what another explicitly cleared is useful signal about how a real reviewer pool would split.

## Step 5, lead judgment

You are the lead reviewer and you have context the panel does not. The budget, the stage, what was already tried, what the brief scoped out. Use it. You are not a neutral aggregator.

Categorise every finding.

- **Act on.** Affects whether the claim is established. A missing baseline, an unruled confound, an overstated claim, an unresolved citation, a scoop. These block submission.
- **Consider.** Legitimate, and you are not sure it clears the cost of addressing it now. Goes to the user.
- **Noted.** Valid and not actionable. Out of scope per the brief, or a known limitation already stated.
- **Dismissed.** Wrong, or missing context. Give the concrete reason. This is how the user overrides your judgment, so an unexplained dismissal is a failure of the review.

For each finding record who raised it, the category, and one line of rationale.

## Step 6, write the round

Write `review/panel-<n>.md` with the full verdict. Then hand to `playbooks/revision.md`, which owns routing each Act-On finding to experiments, literature, prose, or the user.

## Output format

### Intent
The paragraph from step 2.

### Panel
One line per reviewer. Lane, angle, finding count, headline verdict.

### Act on
Each finding. What it is, who raised it, why it blocks, and which route it implies.

### Consider
Each finding with the tradeoff.

### Noted
Brief list.

### Dismissed
Each with the concrete reason.

### Agreement map
Where models converged and where they split, and what that pattern says about how a real reviewer pool would receive this paper.

### Round verdict
Clean, or not clean, and the count of consecutive clean rounds. Two consecutive clean rounds is the exit condition for the revision loop.
