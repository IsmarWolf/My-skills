"""Fail if any skill would not load, or if plugin.json and skills/ disagree.

Checks every skills/**/SKILL.md: YAML frontmatter parses, `name` and
`description` are non-empty strings, and `name` matches the folder name.
Then checks .claude-plugin/plugin.json lists exactly the skill folders on disk.
Needs PyYAML (`pip install pyyaml`).
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def main():
    failures = []
    found = set()
    for skill_md in sorted((ROOT / "skills").rglob("SKILL.md")):
        folder = skill_md.parent
        where = skill_md.relative_to(ROOT).as_posix()
        found.add("./" + folder.relative_to(ROOT).as_posix())
        m = re.match(r"^---\r?\n(.*?)\r?\n---", skill_md.read_text(encoding="utf-8"), re.S)
        if not m:
            failures.append(f"{where}: no frontmatter block")
            continue
        try:
            data = yaml.safe_load(m.group(1)) or {}
        except yaml.YAMLError as e:
            failures.append(f"{where}: {str(e).splitlines()[0]} (quote values containing ': ')")
            continue
        for key in ("name", "description"):
            if not isinstance(data.get(key), str) or not data[key].strip():
                failures.append(f"{where}: missing `{key}`")
        if data.get("name") and data["name"] != folder.name:
            failures.append(f"{where}: name `{data['name']}` does not match folder `{folder.name}`")

    listed = set(json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["skills"])
    for path in sorted(found - listed):
        failures.append(f"plugin.json: missing {path}")
    for path in sorted(listed - found):
        failures.append(f"plugin.json: lists {path}, which has no SKILL.md")

    if failures:
        print("\n".join(failures), file=sys.stderr)
        sys.exit(1)
    print(f"{len(found)} skills OK")


if __name__ == "__main__":
    main()
