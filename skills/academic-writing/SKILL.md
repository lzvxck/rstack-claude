---
name: academic-writing
description: Use when writing or revising any paper prose. What each section must do, sentence-level rules, and the patterns that mark a draft as machine-written. Write clean as you draft, because the cleanup pass reliably misses things.
---

# Academic writing

Two halves. What each section is for, and how sentences are written. Both apply to every draft, including the first.

Write clean as you go. The cleanup pass has been measured to fail, so do not generate the bad sentence and plan to fix it.

## What each section does

- **Title.** The finding, in the words someone searching for it would type. Not a description of the system.
- **Abstract.** Five sentences of work. The problem, the gap, what you did, what you found with the number, what it means. The fourth sentence carries the paper.
- **Introduction.** Four moves. Why the problem matters, what is not known, what we did, what we found. It ends with a contribution list only if the list is specific enough to check.
- **Related work.** The argument that the claim is open. Named papers, named deltas.
- **Method.** Enough to reimplement. Every non-obvious choice gets one sentence of why.
- **Experiments.** The setup a reader needs to judge the results. Arms, tasks, budgets, seeds, metrics.
- **Results.** The verdict and what each table shows. Interpretation only to the extent the decision rule licenses.
- **Limitations.** Concrete boundaries. The section reviewers read to see whether you are honest.
- **Conclusion.** What is now known that was not. Not a summary of the paper.

## Sentence rules

- **One thought per sentence.** Ended with a period.
- **The long-dash character is banned outright.** Rewrite as two sentences or use a comma.
- **A colon as a mid-sentence connector is out.** A colon before a list is fine.
- **Active voice with a stated agent** where a human made a choice. "We chose 5 seeds" tells the reader who decided. "5 seeds were chosen" hides it.
- **Passive is correct** where the agent is irrelevant. "Runs were executed on a single machine" is fine.
- **Numbers carry their uncertainty.** Never a bare mean where a spread exists.
- **Intensifiers are quantitative claims.** "Substantially", "dramatically", "significantly". Each one either has a number behind it or comes out.
- **Present tense for what the paper does**, past tense for what was run. "We show" and "we ran".

## Banned patterns

These mark a draft as machine-written, and reviewers have become very good at spotting them.

- **The tricolon.** Three parallel items where two would do. "Robust, scalable, and efficient."
- **The negation flourish.** "This is not just X, it is Y." Say what it is.
- **Empty transitions.** "It is important to note that", "it is worth mentioning", "notably", "crucially". Delete the phrase and keep the sentence.
- **The hedge stack.** "May potentially suggest that." Pick one level of confidence.
- **The vacuous future work.** "Future work could explore additional settings." Either name the setting and why it matters, or delete the sentence.
- **The unearned superlative.** "Novel", "state of the art", "groundbreaking", "comprehensive". Let the result carry it.
- **Section openers that restate the section title.** "In this section, we describe our method."
- **The false consensus.** "It is well known that", "widely recognised". Cite it or drop it.
- **The gratuitous "delve", "leverage", "underscore", "pivotal", "realm", "landscape".** Use plain words.

## Reader load

- **Define every symbol before use**, and do not reuse one for two things.
- **Every table and figure is discussed in the text.** A table nothing mentions is a table nobody reads.
- **Figures readable in greyscale and at print size.** Never encode a distinction in colour alone.
- **Forward references sparingly.** "As we show in Section 5" makes the reader hold something. One or two per paper.
- **The first sentence of each paragraph carries the paragraph.** A reader skimming first sentences should get the argument.

## The check

Read your section as a reviewer with forty papers and twenty minutes. Would they get the contribution from the abstract and the first figure? If not, no amount of sentence polish fixes it, and the problem is in the framing rather than the prose. Go to **arena-framing**.

Related: **claim-audit**, **arena-framing**, **principle-claim-evidence-discipline**.
