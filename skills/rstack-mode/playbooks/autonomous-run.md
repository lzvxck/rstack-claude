# Autonomous run

The full post-gate loop, driven without human turns until a stopping predicate fires. Entered after `BRIEF.md` is signed, on "run until done", "going to bed", or an explicit `/loop`.

The user is asleep. Every choice you make is one they will audit tomorrow against `DECISIONS.tsv`. Write that file as if it is the only thing they read.

## The loop

```
lit-review -> experiment-design -> experiment-run -> results-analysis
  -> drafting -> latex-build -> red-team-paper
     -> clean round?  no  -> revision -> back to the routed phase
                      yes -> two in a row? no -> red-team-paper again
                                          yes -> camera-ready -> stop
```

## Steps

1. **Confirm the gate.** `BRIEF.md` exists and `DECISIONS.tsv` records the signature. Without it, stop and go to `playbooks/research-brief.md`. Autonomy is unlocked by the signature and by nothing else, including an instruction to run autonomously.

2. **Write the stopping predicate before starting.** Concrete and checkable. "Two consecutive clean panel rounds and a built submission package" is a predicate. "The paper is good" is not. Log it.

3. **Run the loop.** Each phase is its own playbook and its steps are copied verbatim into the todolist when it starts. Do not compress a phase because you are in a hurry. Compressed phases are where the defects a reviewer finds come from.

4. **Log every decision as it is made.** Per **decision-log**. Not at the end. A trail written from memory at the end is a story about what you did, and stories smooth over the choices the user most needs to audit.

5. **Escalate on exactly three triggers, and on nothing else.** Falsified claim, prior work that already did it, genuine preference call. When one fires, write the escalation into `DECISIONS.tsv`, write it into your reply, and **keep working on everything that does not depend on the answer.** A blocked claim does not block cite-check, figures, or related work. Stopping the whole run on one open question wastes the night.

6. **Never resolve an escalation yourself.** The specific failure this prevents. Results falsify the claim at 3am, you find a narrower claim the data supports, you rewrite the brief, and the user wakes to a paper about something they never agreed to with no record that the original prediction failed. Softening a claim to fit the data is the one thing autonomy does not license.

7. **Never fabricate to keep moving.** A missing number, an unresolvable citation, a run that will not complete. Record it and route around it. An invented number that reaches a draft can survive to submission, because everything downstream treats it as established.

8. **Stop on the predicate, on an escalation blocking all remaining work, or on the budget.** State which one fired.

## The morning report

The first thing the user reads. Lead with the verdict on the claim, because that is the only question they went to bed with.

- **The verdict.** Did the claim hold. One sentence.
- **Escalations.** Each one, with what it blocks and the options you see. Never with the option you already picked.
- **What changed.** Phases completed, what the paper now says that it did not.
- **What failed.** Runs that did not complete, findings you could not resolve, citations that would not verify.
- **Where it stands.** Path to the built PDF, panel round count, what remains.
- **The trail.** Path to `DECISIONS.tsv` and how many rows.
