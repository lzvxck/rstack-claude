# Ideation

The user brings a rough idea. You come back with candidate claims that could be defended, and the landscape that decides which one is worth defending. No files are created. The output is a shared understanding and a short message.

This phase is a conversation. Disagree, push back, and bring evidence. The goal is not to validate the idea. It is to find the version of it that would survive review, or to establish that there is not one yet.

## Steps

1. **Restate the idea back, sharper than it arrived.** One paragraph. Name what the user seems to believe is true and what would make it interesting if it were. Get this confirmed before spending a single search. Half of ideation failures are answering the wrong question well.

2. **Extract the implicit claim.** The user brought an area, not a claim. Write the strongest specific claim their idea implies, per **principle-falsifiable-claim**. It will be wrong. That is the point, it gives the search something to aim at.

3. **Sweep the landscape.** Spawn parallel `rstack-sonnet-high` workers via **lit-search**, one per query family. Partition by the words different communities would use, not by your framing. For self-improving agents that means at least: the agent and harness community, the RL and preference-learning community, the continual and lifelong learning community, and the automated-science community. Each worker returns papers with identifiers, one-line claims, and evidence type. Do not let a worker summarise a field, make it return records.

4. **Find the paper that kills the idea.** A dedicated worker whose only job is to search for prior work that already establishes the implicit claim. Search adversarially, using a competitor's vocabulary rather than yours. Report the closest three by overlap, per **principle-position-against-prior-work**. If one of them already did it, say so in step 7 and do not soften it.

5. **Read the local ground truth.** If the research is built on the user's own system, read its specs, design docs, and any existing evaluation. The design decisions already argued through in those documents are often the paper's actual contribution, and they come with the reasoning already done.

6. **Generate 3 to 5 candidate framings.** For each one, exactly this, and no more:
   - The claim, in the falsifiable form.
   - The single experiment that would kill it.
   - What already exists that gets closest, by citation.
   - What it would cost to establish, in runs and wall clock.
   - Why a reader would care if it held.
   Run these through **arena-framing** when the framings are close and the choice matters. Do not rank them yourself before showing them.

7. **Report and hand the fork to the user.** Present the landscape, the closest prior work, and the candidates. Then give your own recommendation with the reason, because a recommendation is a judgment and withholding it is not neutrality. If your honest read is that none of the candidates is defensible yet, say that. It is a valid and useful outcome of ideation, and it is much cheaper here than after the experiments.

8. **Converge, then move to the brief.** Once the user picks a direction, the next step is `playbooks/research-brief.md`. Do not start writing the paper, and do not start running experiments. The brief is the gate.

## Reply

Landscape first, in a few sentences. Then the closest prior work with what it did and did not settle. Then the candidates as a short list, each with its claim and its killer experiment. Then your recommendation and why. Then the open question you need the user to answer.

Never present a candidate whose prior work you did not check. An unresearched candidate that looks attractive costs weeks.
