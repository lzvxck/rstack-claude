---
name: claim-audit
description: Use before every red-team panel and before submission. Walks a draft sentence by sentence and maps every assertive sentence to the artifact that establishes it. Sentences with no artifact get cut or weakened.
---

# Claim audit

A mechanical pass over the draft that produces a table. Every assertive sentence, and what backs it. It is mechanical on purpose, because judgment is exactly what fails here. A sentence you wrote feels established because you know why you wrote it, and that feeling is not evidence.

Run it before the panel, never after. The panel should spend its attention on whether your evidence is good, not on finding bare claims you could have found yourself.

## The pass

Read every section. For each sentence, classify.

| Class | What it is | What it needs |
|---|---|---|
| **Established** | A claim this paper demonstrates | A table or figure number |
| **Cited** | A claim from prior work | A resolved citation |
| **Derived** | Follows from a proof or definition | A pointer to it |
| **Definitional** | Introduces a term or states an assumption | Nothing, but it must be marked as an assumption |
| **Connective** | Structure, transitions, summary of what was just shown | Nothing, and it must not smuggle a new claim |
| **Bare** | Asserts and has nothing | A fix |

Emit a table of every Established, Cited, and Bare sentence with its backing. Then work the Bare rows.

## Three fixes for a bare claim, in order of preference

1. **Cut it.** Most bare claims are decoration and the paragraph is stronger without them. Try this first, always.
2. **Weaken it to what the evidence supports.** "Improves task success" becomes "improves task success on 4 of 6 task families, with no significant change on the other 2." Longer and much harder to attack.
3. **Get the evidence.** Route to experiments or literature. Expensive, and correct when the claim is load-bearing.

Adding a hedge is not a fix. "May suggest that the model has learned to generalise" asserts the same unbacked mechanism while making it unfalsifiable, which is worse.

## The sentences that hide

Bold claims get scrutinised. These do not.

- **The causal connective.** "Because the policy captures reusable structure, transfer improves." The "because" asserts a mechanism. Which ablation isolated it?
- **The expectation.** "As expected, performance degrades." Expected by whom? Cite the prediction, or delete the phrase.
- **The interpretation appended to a number.** "Accuracy rose 4 points, indicating the method learns task structure." The number is Established. The clause after the comma is Bare.
- **The scope creep in the conclusion.** The results establish something narrow, the conclusion restates it broadly. Compare the conclusion against the results section directly, sentence by sentence.
- **The intensifier.** "Substantially", "dramatically", "significantly" used non-statistically. Each one is a quantitative claim that either has a number or does not.

## Cross-section consistency

After the sentence pass, check the four statements of the claim against each other. Abstract, introduction, results, conclusion. They should say the same thing at the same strength. Drift between them is the most common serious defect in a draft, and it happens because each section was written on a different day.

Then check all four against `BRIEF.md`. A claim that grew between the brief and the abstract is the defect the panel exists to catch, and finding it yourself is much cheaper.

## Fan-out

One `rstack-opus-max` worker per section, each returning the table for its section. Then do the cross-section consistency check yourself, in the main thread, because it is the one part that requires seeing all of it at once.

Related: **principle-claim-evidence-discipline**, **principle-falsifiable-claim**, **cite-check**.
