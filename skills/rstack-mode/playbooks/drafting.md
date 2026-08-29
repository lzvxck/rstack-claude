# Drafting

Write the paper section by section against the brief and the results. Sections are separate files under `paper/sections/`, included by `main.tex`, so they can be written in parallel and revised independently.

Order matters. Write the sections that constrain the others first.

## Steps

1. **Read `BRIEF.md`, `notes/results.md`, `notes/literature.md`, and `notes/contradictions.md` in full.** Everything you write traces to these. Anything you cannot trace to them is something you invented, per **principle-claim-evidence-discipline**.

2. **Write the results section first.** It is the load-bearing section and every other section is written to serve it. The tables and figures are already built, so this is the verdict plus what each table shows, in the order a reader needs them. No interpretation beyond what the decision rule licenses.

3. **Write the method section.** Enough for reimplementation. Every choice that a reader would question gets a sentence of why. Dispatch to `rstack-opus-max`, because this section is a faithful transcription of `experiments/protocol.md` rather than an act of judgment.

4. **Write related work from the positioning paragraph.** Per **principle-position-against-prior-work**, papers named, deltas named, closest overlap conceded rather than buried. Dispatch to `rstack-fable-max`, since this section is an argument.

5. **Write the introduction last among the body sections.** It is a compression of everything above it, and writing it first means writing a promise the results may not keep. Four moves and no more. The problem and why it matters. What is not known. What we did. What we found, stated at the strength the results support.

6. **Write limitations from the threats to validity plus the surviving confounds.** Verbatim from `BRIEF.md` step 6 and `notes/results.md` step 6, made concrete. Per **principle-report-what-failed**, name the boundary. A limitations section that says future work could explore more settings is a section that admits nothing.

7. **Write the abstract and title through arena-framing.** These are the two highest-leverage artifacts in the paper, they are what most people will read, and a single attempt locks in the wrong one. Run the bakeoff.

8. **Run claim-audit across the full draft.** Per **principle-claim-evidence-discipline**, every assertive sentence maps to a table, figure, citation, or definition. Fix each bare claim by cutting it, weakening it to what the evidence supports, or going and getting the evidence. Do this before the panel, not after.

9. **Run cite-check across `refs.bib` and every in-text citation.** Per **principle-no-fabricated-citations**, every entry resolves, and every citation supporting a specific factual claim actually makes that claim.

10. **Run academic-writing over every section.** Style, banned patterns, and the sentence-level rules. Write clean as you draft rather than cleaning up afterwards, because the cleanup pass reliably misses things.

11. **Build it.** Per **latex-build**. It compiles, no broken references, no undefined citations, no overfull boxes, inside the page budget. A draft that does not build is not ready for the panel, and the panel should not be spending its attention on formatting.

## Reply

The verdict sentence as the paper now states it. Which sections exist and which are stubs. What claim-audit cut or weakened. What cite-check could not resolve. Page count against budget. Then what the panel should attack first, in your own judgment.
