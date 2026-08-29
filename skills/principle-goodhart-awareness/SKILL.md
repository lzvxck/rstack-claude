---
name: principle-goodhart-awareness
description: Apply when choosing a metric, especially for a self-improving or optimising system. Ask what a lazy optimiser would do to your metric, and gate what you care about instead of weighting it.
---

# Goodhart awareness

Any metric a system optimises stops measuring what it measured before the system started optimising it. For a paper about a self-improving system this is not a caveat, it is the central methodological risk, and a reviewer who works in the area will go looking for it first.

## The exercise, before any run

For each metric, write the sentence: "A system that wanted to maximise this while doing nothing useful would ___." Fill it in honestly.

- Token efficiency. It would give up earlier and attempt less.
- Number of tool calls. It would batch blindly, or stop exploring.
- Task success as judged by a model. It would learn to write confident summaries.
- Policy quality by self-report. It would write policies that praise themselves.

If the answer describes something your system could plausibly drift toward, that metric cannot be a reward term. It can be a diagnostic.

## Gate, do not weight

The structural fix is lexicographic, not a weighted sum. A weighted objective lets a cheap dimension buy a expensive one, which is exactly the failure. Instead:

1. **Correctness is a gate.** Any candidate that regresses it is rejected outright, regardless of how good it looks elsewhere. Not down-weighted. Rejected.
2. **Efficiency is the objective**, evaluated only among candidates that pass the gate.
3. **Judged or subjective dimensions are tiebreakers**, never gates and never primary.

This bounds the damage. The worst a Goodharted efficiency metric can do is pick a useless-but-correct candidate, instead of trading away correctness for tokens.

## Keep judges out of the comparison

Model-judged scores carry judge variance, and judge variance is not stable across the versions and prompts you will use over a project. Compute the numbers that decide anything from deterministic instrumentation. Use a judge for dimensions no instrument can reach, report them separately, and never let a judge score enter a gate.

## What goes in the paper

A short subsection naming the metrics, the degenerate strategy each one admits, and the structural reason your setup does not admit it. Reviewers reward this. It reads as someone who has thought about their own failure modes, and it pre-empts the review that would otherwise sink you.

Related: [[principle-baseline-honesty]], [[principle-variance-discipline]], [[principle-falsifiable-claim]].
