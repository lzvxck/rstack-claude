---
name: decision-log
description: Use in every autonomous phase and from the moment the workspace is created. One TSV row per decision, written as it is made. It is the audit trail, and it is the evidence behind the LLM usage disclosure the paper carries.
---

# Decision log

`DECISIONS.tsv` at the workspace root. One row per decision, written at the moment the decision is made.

It exists for three reasons, and the third is the one people underrate.

1. The user was asleep and needs to audit what happened.
2. A decision made in week one gets questioned in week six, and nobody remembers the reason.
3. The paper will carry an LLM usage disclosure asserting that a human is responsible for every claim. This file is the evidence behind that assertion. A disclosure backed by nothing is a disclosure nobody should sign.

## Format

Tab-separated. This header, exactly.

```
timestamp	phase	decision	why	evidence	result	escalated
```

- **timestamp.** ISO 8601, UTC.
- **phase.** The playbook that was running. `brief`, `lit-review`, `experiment-design`, `experiment-run`, `results-analysis`, `drafting`, `revision`, `camera-ready`.
- **decision.** What you did, in one clause. Not what you considered.
- **why.** The reason, in one clause. If the reason is a principle, name it.
- **evidence.** The path, run identifier, citation, or command that grounds it. `none` is an acceptable and informative value.
- **result.** What happened. For a decision whose outcome is not yet known, `pending`, and update the row when it resolves.
- **escalated.** `no`, or the escalation number from `rstack-mode` Autonomy.

## What gets a row

- The brief being signed, with the claim and decision rule quoted.
- Every protocol freeze, and every change to a frozen protocol.
- Every run deviation. A crash, a rate limit, a discarded smoke run, a retry.
- Every panel finding and its route, including every dismissal with its reason.
- Every claim that was cut or weakened by claim-audit, and which one.
- Every citation that would not resolve, and what you did.
- Every escalation, with what it blocked.
- Every time you chose one option over another and a reasonable person would have chosen differently.

## What does not get a row

Routine execution. Reading a file, running a search, drafting a paragraph that nothing turned on. A log where every action is a row is a log nobody reads, which is the same as no log.

The test is whether a reviewer auditing the paper would want to know. If yes, it is a row.

## Writing it

Append as you go, never reconstruct at the end. A trail written from memory is a story about what you did, and a story smooths over exactly the choices the audit is for.

Subagents do not write to this file. Concurrent appends interleave badly and a worker does not have the context to judge what is decision-worthy. Workers report their decisions in their return, and the orchestrator writes the rows.

```bash
printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$(date -u +%FT%TZ)" "$PHASE" "$DECISION" "$WHY" "$EVIDENCE" "$RESULT" "$ESC" >> DECISIONS.tsv
```

## At camera ready

Read the whole file before writing the disclosure. It tells you which parts of the work had human judgment in the loop and which did not, and the disclosure has to say that accurately. It also surfaces the pending rows nobody resolved, which are usually real loose ends.

Related: the Autonomous run and Camera ready playbooks, and `skills/rstack-mode/references/venue-norms.md`.
