# Skill Forge

Scaffold, lint, and install agent skills in the Muse custom-skill format — `SKILL.md` + `skill.yaml` under `~/workspace/custom-skills/<name_with_underscores>/`.

## The problem

A Muse custom skill is two small files, but hand-matching the format is error-prone:

- The `name` in `skill.yaml` drifts from the folder name, so the skill loads under the wrong identity or not at all.
- The description says what the skill is about but not when it should trigger, so it fires too often or never.
- Rules get written as vibes ("be careful", "do a good job") that no one can check as done or not done.
- Placeholder text from a copied template ships unnoticed.
- Skills land with no stop conditions, so a run has no defined point where it must halt and report.

Each mistake is one line long and easy to miss by eye — and only shows up later, when the skill misbehaves in a real run.

## How this is better than generic skill creators

Generic skill creators (including ones aimed at Claude Code's `.claude/skills` layout and the AgentSkills spec) scaffold a different format for a different ecosystem. Skill Forge targets this ecosystem specifically:

- **This ecosystem's format** — generates exactly the house layout: a plain-markdown `SKILL.md` starting with `# Title` and rule-style `## ` sections, plus a flat `skill.yaml` with `name` / `title` / `description` / `category` / `include_in_prompt`.
- **A linter, not just a template** — `lint_skill.py` checks file presence, the `# ` title, at least 3 `## ` sections, 40–600 lines, all required yaml fields, name-matches-folder, description length (40–300 chars), and that no placeholder markers remain. It prints PASS/FAIL per check and exits 1 on any failure.
- **An installer workflow** — the skill itself teaches the full loop: interview → scaffold → write checkable rules → lint until clean → install into `~/workspace/custom-skills/` → smoke-check by re-reading and re-linting the installed copy.
- **Quality rules built in** — the description must say what *and* when, every rule must be checkable, every skill names its stop conditions, and `SKILL.md` stays a focused playbook rather than an essay.
- **Zero dependencies** — both scripts are Python 3 standard library only; the yaml check uses a tiny built-in parser for the flat fields instead of PyYAML.

## Usage

Scaffold a new skill:

```bash
python3 scripts/new_skill.py \
  --name demo_skill \
  --title "Demo Skill" \
  --description "Do the demo thing when a demo request arrives and produce a checked demo output file." \
  --category "Work and knowledge" \
  --out /tmp/skills-scratch
```

The generator creates `<out>/<name>/SKILL.md` (house skeleton: title, intro line, three starter rule sections with placeholder markers, a stop-conditions section, and an "Available connectors"-style closing section) and `<out>/<name>/skill.yaml`. It refuses to overwrite an existing folder.

Replace every placeholder marker with real, checkable rules, then lint:

```bash
python3 scripts/lint_skill.py /tmp/skills-scratch/demo_skill
```

Fix each FAIL at its source and re-run until the linter prints `RESULT: PASS` and exits 0. Only then install:

```bash
cp -r /tmp/skills-scratch/demo_skill ~/workspace/custom-skills/demo_skill
python3 scripts/lint_skill.py ~/workspace/custom-skills/demo_skill
```

The second lint is the smoke check: the installed copy must pass exactly as the scratch copy did.

Using the skill itself: ask Muse to create a new custom skill, and the `skill_forge` skill drives the interview, scaffolding, rule-writing, linting, install, and smoke-check loop above.

## Keywords

agent skills, skill creator, claude skills, skill template, agent skill
