# Working in this repo

This repo holds IsmarWolf's Claude Code skills, published as the `my-skills` plugin.

## Layout

- `skills/<category>/<skill-name>/SKILL.md`, plus any script the skill runs, in the same folder.
- Only skills IsmarWolf wrote go here. Never add a third-party skill from `~/.claude/skills`, even a modified one.
- Categories: `networking` (Wi-Fi, routers, connectivity), `github` (repos, docs, discoverability). Add a new category only when a skill fits neither.
- `.claude-plugin/plugin.json` lists every skill folder. `scripts/check_skills.py` fails if a folder is missing from it.

## Adding or changing a skill

1. `name` in the frontmatter must equal the folder name. `description` says what the skill does and when to use it; it decides when Claude loads the skill. Quote it if it contains `: `.
2. Reference bundled scripts relative to the skill folder, never by an absolute path on one machine.
3. Add the folder to `plugin.json` `skills`, and a row to the README table.
4. Bump `version` in `plugin.json` (patch for fixes, minor for a new skill), so plugin installs update.
5. Run `python scripts/check_skills.py` and any skill self-tests (for example `audit.py --selftest`).
6. Run `scripts/link-skills.ps1` to make a new skill live locally.

## Commits

- Never add `Co-authored-by:` trailers, "Generated with Claude" lines, or any AI attribution to commits, PR bodies, or files.
- One concern per commit, plain imperative message.
