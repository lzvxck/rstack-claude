# Review rubric

Six axes. Score each 1 to 4 and justify every score with a specific pointer into the paper. A score without a pointer is not a review.

The first three decide whether the paper is correct. The last three decide whether it is worth reading. A paper can fail on either half.

## 1. Claim integrity

Does the paper state one claim clearly, and is it the same claim in the abstract, the introduction, the results, and the conclusion?

- Extract the central claim in your own words from the abstract alone. Then from the results alone. Compare them. Any gap is a finding, and this is the single most common serious defect.
- Check the claim against `BRIEF.md`. A paper that shifted its claim after seeing data, without saying so, is the most serious defect on this rubric. Report it as fatal.
- Is the claim falsifiable? Could it have come out the other way?

**1**, the claim moved or cannot be extracted. **4**, one claim, consistent everywhere, falsifiable, matching the brief.

## 2. Evidence sufficiency

For the central claim, name the one table, figure, or proof that establishes it.

- Does that artifact actually establish it, or does it establish something adjacent?
- Are there bare assertions doing load-bearing work? Quote them.
- Do the numbers in the text match the numbers in the tables?
- Are mechanism claims backed by ablations, one per claimed mechanism?

**1**, the central claim rests on assertion or on the wrong artifact. **4**, one decisive artifact, mechanism claims ablated.

## 3. Comparison validity

- Is the baseline the strongest thing a knowledgeable reader would reach for? Name the missing one if there is one.
- Was the baseline tuned with the same budget as the method? Is the budget stated?
- Is there a trivial floor arm, so the reader can see how much of the number is the task being easy?
- Are seeds reported, with spread, for every arm including baselines?
- Does the headline gap clear the noise floor of the system against itself?
- What alternative explanation for the headline number does the design fail to rule out? There is almost always one. Name it.

**1**, strawman or untuned baseline, or single runs. **4**, strong baseline at matched budget, seeds and spread throughout, confounds addressed.

## 4. Positioning

- Is the closest prior work cited and addressed directly, or buried in a list?
- Is the delta stated concretely, or gestured at with "unlike prior work"?
- Any novelty theater? "First to" claims, or differentiating on setting without showing the setting changes the answer.
- Is there a paper that makes this one unnecessary? If you can name one, that is the finding.

**1**, closest work missing or misrepresented. **4**, closest work engaged directly with an honest delta.

## 5. Honesty

- Does the paper report what failed? A paper with no negative result and no flat ablation is either lucky or filtered.
- Is the limitations section concrete, naming actual boundaries, or is it filler about future work?
- Are the metrics gameable, and does the paper address that? For a self-improving or optimising system, absence of this discussion is a serious finding.
- Are the citations real, and do they support the specific claims they are attached to? Spot check at least three.

**1**, no negative results, filler limitations, uncheckable citations. **4**, failures reported in the main text, boundaries named, metric gaming addressed.

## 6. Presentation

Judged last and weighted least. A clear paper with no result is still no result.

- Can a reader get the contribution from the abstract and figure 1 alone?
- Does every figure carry error bars or state why it cannot, with the baseline in the same frame?
- Is the method reimplementable from the method section?
- Are there undefined symbols, broken cross-references, or tables the text never discusses?

**1**, contribution unreadable without the appendix. **4**, contribution lands from the abstract and first figure.

## Verdict

Give an overall recommendation, then this line, which matters more than the scores.

**The one thing that would most improve this paper.** Name one concrete action. An experiment, a baseline, a cut, or a weakened claim. Not a list. One.
