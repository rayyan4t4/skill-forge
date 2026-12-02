#!/usr/bin/env python3
import sys
from pathlib import Path

REQUIRED_YAML_FIELDS = ["name", "title", "description", "category", "include_in_prompt"]


def parse_flat_yaml(text):
    fields = {}
    for line in text.splitlines():
        if not line or line[0] in " \t#":
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip().strip("'\"")
    return fields


def main():
    if len(sys.argv) != 2:
        print("Usage: lint_skill.py <skill-folder>")
        return 2
    folder = Path(sys.argv[1])
    failures = []

    def check(label, ok, detail=""):
        print(f"{'PASS' if ok else 'FAIL'}: {label}" + (f" — {detail}" if detail and not ok else ""))
        if not ok:
            failures.append(label)

    skill_md = folder / "SKILL.md"
    check("SKILL.md exists", skill_md.is_file(), f"missing file: {skill_md}")
    lines = []
    if skill_md.is_file():
        text = skill_md.read_text(encoding="utf-8", errors="replace")
        lines = text.splitlines()
        check("SKILL.md starts with '# '", bool(lines) and lines[0].startswith("# "))
        sections = [ln for ln in lines if ln.startswith("## ")]
        check("SKILL.md has at least 3 '## ' sections", len(sections) >= 3, f"found {len(sections)}")
        check("SKILL.md length is 40-600 lines", 40 <= len(lines) <= 600, f"found {len(lines)} lines")
        check("no TODO markers left in SKILL.md", "TODO" not in text, "found TODO marker(s) in SKILL.md")

    skill_yaml = folder / "skill.yaml"
    check("skill.yaml exists", skill_yaml.is_file(), f"missing file: {skill_yaml}")
    if skill_yaml.is_file():
        ytext = skill_yaml.read_text(encoding="utf-8", errors="replace")
        fields = parse_flat_yaml(ytext)
        for field in REQUIRED_YAML_FIELDS:
            check(f"skill.yaml has field '{field}'", bool(fields.get(field)), f"field '{field}' missing or empty")
        if fields.get("name"):
            check("skill.yaml name matches folder name", fields["name"] == folder.name,
                  f"name '{fields['name']}' != folder '{folder.name}'")
        if fields.get("description"):
            n = len(fields["description"])
            check("skill.yaml description is 40-300 chars", 40 <= n <= 300, f"found {n} chars")
        check("no TODO markers left in skill.yaml", "TODO" not in ytext, "found TODO marker(s) in skill.yaml")

    if failures:
        print(f"RESULT: FAIL ({len(failures)} check(s) failed)")
        return 1
    print("RESULT: PASS (all checks passed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
