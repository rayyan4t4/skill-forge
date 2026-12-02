#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path

SKELETON = """# {title}

{description}

## TODO: Name the first stage of the workflow

- TODO: State the first checkable step of this stage as an imperative rule.
- TODO: State what input or evidence this stage needs before it starts.
- TODO: State what this stage produces when it succeeds.
- Run this stage before any later stage, in the order written here.
- Record the result of this stage before moving on.

## TODO: Name the second stage of the workflow

- TODO: State the first checkable step of this stage as an imperative rule.
- TODO: State the condition that must hold before this stage runs.
- TODO: State what this stage produces when it succeeds.
- Stop this stage when its input is missing and name the missing input.
- Record the result of this stage before moving on.

## TODO: Name the third stage of the workflow

- TODO: State the first checkable step of this stage as an imperative rule.
- TODO: State how the output of this stage is verified.
- TODO: State the exact form the final output takes.
- Check the final output against the rules above before delivering it.
- Report any check that failed instead of hiding it.

## Stop conditions

- Stop when a required input is missing and name the missing input.
- Stop when a check fails twice on the same step and report both failures.
- Stop before any destructive, costly, or public action the user has not approved.
- Stop when the request falls outside what this skill describes and say so plainly.
- Leave nothing half-written when a stop condition triggers.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with the custom connector setup skill, or build a custom connector.
"""

YAML_TEMPLATE = """name: {name}
title: {title}
description: {description}
category: {category}
include_in_prompt: false
"""


def main():
    parser = argparse.ArgumentParser(description="Scaffold a new Muse custom skill.")
    parser.add_argument("--name", required=True, help="snake_case skill name")
    parser.add_argument("--title", required=True, help="Human-readable title")
    parser.add_argument("--description", required=True, help="What the skill does and when it triggers (40-300 chars)")
    parser.add_argument("--category", default="Work and knowledge", help="Skill category")
    parser.add_argument("--out", required=True, help="Output directory; the skill folder is created inside it")
    args = parser.parse_args()

    if not args.name.replace("_", "").isalnum() or not args.name.islower() or args.name[0].isdigit():
        print(f"FAIL: --name must be snake_case (lowercase letters, digits, underscores): {args.name}")
        return 1

    target = Path(args.out) / args.name
    if target.exists():
        print(f"FAIL: refusing to overwrite existing folder: {target}")
        return 1

    target.mkdir(parents=True)
    (target / "SKILL.md").write_text(
        SKELETON.format(title=args.title, description=args.description), encoding="utf-8"
    )
    (target / "skill.yaml").write_text(
        YAML_TEMPLATE.format(name=args.name, title=args.title, description=args.description, category=args.category),
        encoding="utf-8",
    )
    print(f"Created skill scaffold: {target}")
    print(f"  {target / 'SKILL.md'}")
    print(f"  {target / 'skill.yaml'}")
    print("Next: replace every placeholder marker in SKILL.md, then run lint_skill.py on the folder.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
