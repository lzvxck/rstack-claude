---
name: principle-baseline-honesty
description: Apply when designing any comparison. The baseline is the strongest thing a knowledgeable reader would reach for, tuned as carefully as your method.
---

# Baseline honesty

The most common way a paper is wrong is not a bad method. It is a comparison against something nobody would actually use.

## The test

Ask what a competent engineer with your budget and no interest in your method would build to solve this. That is your baseline. If your baseline is weaker than that, your result measures your baseline choice and not your method.

## The four cheats, named

- **The untuned baseline.** You swept your method and took the default for theirs. Equalise the tuning budget and say what it was.
- **The strawman baseline.** A simplified version of prior work that is easier to beat than the real thing. If you reimplemented a baseline, say so, and say why you did not use the authors' code.
- **The missing obvious baseline.** In agent work this is almost always the same one. Did you compare against the simple thing? A well-written static prompt, a fixed heuristic, no adaptation at all. If a hand-written policy matches your evolved one, that is the finding.
- **The favourable budget.** Your method gets more compute, more context, more calls, or more wall clock. Report the budget for every arm on the same axis. Cost-matched comparison or explicitly stated asymmetry, never silence.

## The floor and the ceiling

Report both when you can. The floor is the trivial arm that does nothing, which tells the reader how much of your number is the task being easy. The ceiling is an oracle or human arm, which tells them how much headroom is left. A method that closes 3 percent of a 60 percent gap reads very differently from one that closes 3 percent of a 5 percent gap, and the raw delta hides which one you have.

## The self-improving-systems case

Systems that adapt over time have a specific baseline obligation. Compare against the same system with adaptation disabled, on the same tasks, at the same total budget. Otherwise the improvement you measure may be the extra compute, the extra attempts, or the task ordering, and not the learning.

Related: [[principle-ablate-what-you-claim]], [[principle-goodhart-awareness]], [[principle-variance-discipline]].
