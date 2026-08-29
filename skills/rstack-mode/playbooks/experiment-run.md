# Experiment run

Execute the frozen protocol and collect every result, including the ones you did not want. This phase produces raw data and nothing else. No interpretation happens here, because interpreting while running is how runs get quietly discarded.

## Steps

1. **Verify the protocol is frozen.** `experiments/protocol.md` exists and is logged in `DECISIONS.tsv`. If not, go back to `playbooks/experiment-design.md`. Running before freezing invalidates the pre-registration, which is the thing that makes the results credible.

2. **Smoke-run one arm, one seed, on a handful of tasks.** Confirm the instrumentation actually emits every field the measurement scripts read. Discovering a missing log field after a full sweep costs the whole sweep. Discard the smoke run, and record that you discarded it.

3. **Hand experiment code to the code stack.** Writing or fixing the harness, the runners, or the extraction scripts is code work. If `poteto-mode` is available, route it there. Come back with working code and results. Do not write experiment infrastructure inside this playbook.

4. **Run every arm, every seed, to completion.** Including the arms you expect to lose and the ablations you expect to be flat. Run them in the same conditions and in an interleaved or randomised order where possible, so that drift in an external service does not align with your arm boundaries.

5. **Write raw outputs to `experiments/results/` and never edit them by hand.** Ever. Corrections happen in the extraction script, where they are visible and reversible. A hand-edited results file cannot be audited and cannot be defended.

6. **Log every deviation as it happens.** A crashed run, a rate limit, a provider outage, a task that could not be scored. One `DECISIONS.tsv` row each, with what happened and what you did. Per **principle-report-what-failed**, this record is what stops the analysis phase from silently working with a filtered set.

7. **Report infrastructure failures separately from task failures**, exactly as the protocol specified in step 6. Do not merge these two categories. A method that crashes the harness is not a method that fails the task, and conflating them flatters or damns the wrong arm.

8. **Do not look at the headline comparison while running.** Checking whether you are winning invites stopping when you are ahead. Run the full schedule, then analyse.

9. **Stop and escalate on a protocol-invalidating discovery.** A confound that makes an arm meaningless, a task set that turns out to be contaminated, an instrument that was measuring the wrong thing. Stop the runs. Do not spend the remaining budget on data you already know is unusable.

## Reply

Which arms completed, at how many seeds. Every deviation, listed. Infrastructure failure counts per arm. Total cost against the estimate. State plainly that you have not yet analysed the results, if you have not.
