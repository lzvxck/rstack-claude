# rstack

Agent workflows for writing AI/ML research papers. Structural sibling of pstack, for papers instead of code.

One gate and two halves. Before the gate you and the agent argue about what is true and write it into `BRIEF.md`. After the gate it runs on its own until the paper survives two clean rounds of a hostile multi-model panel.

## The loop

```
                    HUMAN IN THE LOOP
  idea ──> ideation ──> research brief ──> BRIEF.md signed
                                                │
                    AUTONOMOUS                  ▼
  ┌────────────────────────────────────────────────────┐
  │  lit-review ──> experiment-design ──> experiment-run│
  │       └──> results-analysis ──> drafting ──> build  │
  │                                        │            │
  │                                        ▼            │
  │                                 red-team-paper      │
  │                                        │            │
  │            revision <── not clean ─────┤            │
  │                                        │            │
  └───────── two clean rounds ─────────────┘            │
                     │                                  │
                     ▼                                  │
              camera-ready ──> user submits ────────────┘
```

Three things break the loop back to you. The results falsify the claim you signed. Prior work already did it. A preference call no experiment settles. Nothing else, and softening a claim to fit the data is never one of the agent's options.

## Install

```
/plugin marketplace add <this repo>
/plugin install rstack
```

Then `/rstack:rstack-mode`, or just describe a paper you want to write.

Requires Python 3 for the literature scripts, and a LaTeX engine for builds.
[tectonic](https://github.com/tectonic-typesetting/tectonic/releases) is a single
binary and the fastest path from nothing to a built paper.

## What is in it

**Router.** `rstack-mode`, with eleven phase playbooks under `skills/rstack-mode/playbooks/`.

**Principles.** Ten leaf skills the router indexes. Falsifiable claims, claim-evidence discipline, baseline honesty, ablate what you claim, variance discipline, Goodhart awareness, report what failed, position against prior work, no fabricated citations, one paper one idea.

**Workflow skills.**

| Skill | Does |
|---|---|
| `lit-search` | OpenAlex, Crossref, arXiv, Semantic Scholar through a no-key script |
| `cite-check` | Resolves every reference, and verifies each cited work supports the claim citing it |
| `claim-audit` | Maps every assertive sentence to the artifact that establishes it |
| `red-team-paper` | Multi-model adversarial panel plus a literature adversary, with routed findings |
| `contradiction-hunt` | Searches for what would make you wrong, not for what agrees |
| `arena-framing` | Parallel competing titles and abstracts, judged and grafted |
| `academic-writing` | Section purposes, sentence rules, and the patterns that mark a draft machine-written |
| `latex-build` | Builds, checks defects, produces and test-builds the arXiv package |
| `decision-log` | The audit trail, and the evidence behind the AI disclosure |

**Agents.** Four model lanes plus `reviewer-2`, the hostile reviewer that writes the rejection you would get.

## The disclosure requirement

A paper produced this way used AI assistance heavily and must say so. As of the 2026 cycles, ICLR treats undisclosed LLM use as grounds for immediate rejection and NeurIPS has desk-rejected submissions that could not evidence compliance. `camera-ready` will not finish without a disclosure and without you reading the paper and standing behind every claim in it. See `skills/rstack-mode/references/venue-norms.md`.
