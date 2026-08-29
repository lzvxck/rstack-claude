# Experiment design

Turn the pre-registered protocol in `BRIEF.md` into `experiments/protocol.md`, an executable specification precise enough that a different person, or a different agent, would produce the same runs from it.

The protocol is frozen when this playbook ends. Changing it after data exists is a decision that gets logged and disclosed, not an edit.

## Steps

1. **Read the brief, and treat step 5 of it as binding.** The metrics, arms, ablations, seeds, and decision rule are already agreed. Your job is to make them executable, not to revisit them. A genuine flaw discovered here is a revision to the brief, logged and raised with the user, not a silent divergence.

2. **Specify each arm to the level of a command.** Exact system version or commit, exact model identifier including the version string, temperature and decoding parameters, context and tool budget, and the task set with its split. Per **principle-variance-discipline**, an arm whose model version is recorded as an API alias is not reproducible, because the provider can change it under you.

3. **Specify the tasks.** Where they come from, how many, how they were selected, and what makes the split held-out. If tasks are mined from a repository history or a corpus, record the selection procedure and the date, because the corpus will grow. Selection is where bias enters most easily and it is invisible in the results table.

4. **Specify the measurement.** For each metric, the exact computation, from which log field, by which script. Per **principle-goodhart-awareness**, metrics that decide anything come from deterministic instrumentation, and model-judged scores are reported separately and never gate. Write the extraction script now, per **build the lever**, so results parsing is reproducible rather than a one-off read.

5. **Specify the ablations.** The table from **principle-ablate-what-you-claim**, with each row now naming the concrete configuration change and the arm it is compared against. Budget them in the same schedule as the main runs, because ablations scheduled later are ablations that get cut.

6. **Specify failure handling in advance.** What counts as an infrastructure failure rather than a task failure, what gets retried, how many times, and how retried runs are reported. Deciding this after seeing failures is how selection bias enters, and it is the correction reviewer-2 will demand.

7. **Compute the cost.** Runs, tokens, wall clock, and money, per arm and in total. If the total exceeds what the user has authorised, that is a scope conversation before you spend it, not after.

8. **Have the protocol reviewed.** One `rstack-opus-high` worker against `protocol.md` and `BRIEF.md`, with one question. Would running exactly this establish exactly that claim? Fix what it finds.

9. **Freeze and log.** Record the frozen protocol in `DECISIONS.tsv` with its hash or commit. Any later change is a new row with the reason, and it goes in the paper if it happened after data collection began.

## Reply

The arms and what each one isolates. The decision rule restated. The total cost. What the protocol reviewer found. Anything in the brief that turned out to be underspecified and how you resolved it.
