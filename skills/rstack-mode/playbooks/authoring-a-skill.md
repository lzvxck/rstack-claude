# Authoring a skill

Writing or editing an rstack skill. Skills are agent-facing prose, and the failure mode is a document that reads well and changes no behaviour.

## Steps

1. **Name the behaviour that is currently wrong.** A skill exists to change a specific default. If you cannot name what an agent does today that this skill will stop, there is no skill here, only documentation. Write that sentence first and keep it.

2. **Check whether it belongs in an existing skill.** A new skill costs routing attention in `rstack-mode` and dilutes the ones that exist. Extending a principle or adding a step to a playbook is usually the right move. Prefer it.

3. **Write the frontmatter description as a trigger, not a summary.** It is the only part the router reads when deciding. It must say when to use this, in the words that will appear in a real request. "Apply when reporting any number" routes. "Guidance on statistics" does not.

4. **Write rules that a reader could violate.** The test for every line: could an agent do the opposite? "Be rigorous" fails, nothing is the opposite of it. "At least 3 seeds per arm, including the baseline" passes. Delete every line that fails this test, however true it is.

5. **Name the failure the rule prevents.** A rule with a named failure gets followed under pressure. A rule without one gets rationalised away exactly when it matters. Give the concrete scenario, not the abstraction.

6. **Keep it short enough to be read in full.** A principle is 30 to 60 lines. A playbook is numbered steps a todolist can hold. If it is growing past that, the skill is doing two jobs and should be two skills, or it is padded and the padding should go.

7. **Link related skills** with `[[skill-name]]` in principles, and by name in playbooks. A link to a skill that does not exist yet is fine. It marks the gap.

8. **Register it.** A new principle goes in the Principles index in `rstack-mode/SKILL.md`, with its trigger condition. A new playbook goes in the Playbooks list. An unregistered skill is invisible to the router and will never fire.

9. **Apply academic-writing to itself.** These files are prose surfaces and the same banned patterns apply. No long dashes, no mid-sentence colons, no hedged filler.

10. **Test it against a real case.** Take a task the skill should have changed and check that the text actually changes the decision. If you cannot point at the decision it would flip, go back to step 1.

## Reply

What behaviour changes, and the case that proves it changes. Where it is registered. What you chose not to include and why.
