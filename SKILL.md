# Skill Forge

Create a new Muse custom skill in this ecosystem's local format: scaffold it, write it as checkable rules, lint it until clean, install it, and smoke-check the installed copy.

## Interview before you scaffold anything

- Ask what the skill does, in one sentence, before creating any file.
- Ask when the skill triggers: name the requests, situations, or file types that should invoke it.
- Ask what shape the output takes: a file, a message, a decision, a checklist, or a changed state.
- Ask what the skill must never do, and turn each answer into a stop condition.
- Ask which connectors, tools, or files the skill depends on, and verify each one exists.
- Stop the interview when any of the four answers above is missing and ask for it directly.
- Write the description from the interview answers: it must say what the skill does and when it triggers.
- Reject a description that only lists topics; a reader must be able to decide from it alone whether the skill applies.

## Scaffold with the generator, never by hand

- Run `scripts/new_skill.py` with `--name` in snake_case, plus `--title`, `--description`, `--category`, and `--out`.
- Scaffold into a scratch or build directory first, not directly into the live skills folder.
- Never copy an existing skill's files as the starting point; stale rules travel with the copy.
- Stop when the generator refuses to overwrite an existing folder; pick a new name or remove the old folder only with approval.
- Confirm the scaffold produced exactly two files: `SKILL.md` and `skill.yaml`.
- Keep the folder name, the `name` field in `skill.yaml`, and the skill's identity identical.

## Write rules as short imperative sections

- Write each rule as one short imperative sentence a reader can check as done or not done.
- Replace every placeholder marker the scaffold leaves behind; a shipped skill contains none.
- Group rules under `## ` sections named for the stage of work they govern, in the order the work runs.
- State facts, thresholds, and counts numerically where a check depends on them.
- Ban vibe rules: if a rule cannot be verified from an output, a file, or a count, rewrite it until it can.
- Keep `SKILL.md` focused as a playbook: steps, checks, and stop conditions, not background essay or rationale.
- Move long reference material out of `SKILL.md` and link to it instead of padding the playbook.
- End with an "Available connectors"-style closing section naming how to find connectors and related skills.

## Name the stop conditions in every skill

- Give every skill an explicit stop-conditions section; a skill without one is unfinished.
- Name the missing-input stop: which inputs halt the work, and how the halt is reported.
- Name the failure stop: how many failed attempts on one step end the run.
- Name the approval stop: which destructive, costly, or public actions wait for the user.
- Name the out-of-scope stop: what requests the skill refuses because they fall outside its description.
- State what state the work is left in when a stop triggers, so nothing is left half-applied silently.

## Lint until clean, then install

- Run `scripts/lint_skill.py` on the skill folder and read every line of its output.
- Fix each failing check at its source; never edit the linter to make a weak skill pass.
- Re-run the linter after every fix until it prints a full pass with exit code 0.
- Treat any leftover placeholder marker as a failing check, not a cosmetic issue.
- Only after a clean lint, install by copying `SKILL.md`, `skill.yaml`, and any `scripts/` into `~/workspace/custom-skills/<name_with_underscores>/`.
- Never overwrite an installed skill folder without the user's approval for that specific skill.

## Smoke-check the installed copy

- Re-read the installed `SKILL.md` and `skill.yaml` from the live skills folder after installing.
- Run the linter once more against the installed copy and confirm it still passes.
- Confirm the installed `name` field matches the installed folder name exactly.
- Confirm no extra files, drafts, or scratch outputs were copied into the installed folder.
- Report the installed path, the lint result, and any check that could not be run.
- Stop and report instead of claiming success when the installed copy differs from the linted copy.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
