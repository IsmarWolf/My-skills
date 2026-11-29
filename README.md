# My skills

Agent skills I use with Claude Code to design real parts and keep my projects findable.

Each skill does one job, checks its own work before it calls anything done, and asks before it changes anything outside your chat. Read them, adapt them, make them your own.

## Install

Pick one way per agent. Installing both gives you every skill twice.

<details open>
<summary><strong>Claude Code plugin</strong> (updates with the repo)</summary>

```bash
claude plugin marketplace add IsmarWolf/My-skills
claude plugin install my-skills@ismarwolf
```

</details>

<details>
<summary><strong>Any agent, as editable files</strong> (Cursor, Codex, OpenCode and others)</summary>

```bash
npx skills@latest add IsmarWolf/My-skills
```

Update with `npx skills@latest update`.

</details>

<details>
<summary><strong>Linked from a clone</strong> (for editing the skills)</summary>

```bash
git clone https://github.com/IsmarWolf/My-skills
```

Windows: `./scripts/link-skills.ps1` links every skill into `~/.claude/skills`, so edits are live. macOS/Linux: `ln -s "$PWD/skills/<category>/<skill>" ~/.claude/skills/<skill>`.

</details>

## Skills

### Making

| Skill | What it does |
|---|---|
| [3d-print](skills/making/3d-print/SKILL.md) | Design and change 3D-printable parts with the OpenSCAD and build123d MCP servers. Proves each part before handing it over with the bundled `check_print.py` (wall thickness, watertightness, bed fit), then exports STL/STEP with a spec block for whoever prints it. Needs `pip install trimesh numpy`. |

### GitHub

| Skill | What it does |
|---|---|
| [repo-discoverability](skills/github/repo-discoverability/SKILL.md) | Audit all your repos and make them easier to find on GitHub, web search, and AI search. Read-only audit first, prioritized checklist, then only approved edits. Skips repos you don't own and never adds AI attribution to commits. |

## Why these skills

- **Proof, not vibes.** A part is printable when the checker says `PASS`, not when the render looks right. A repo is improved when the audit gap is gone, not when the README is longer.
- **You stay in control.** Skills that touch git, GitHub, or files outside the chat stop for approval first.
- **Your name on your work.** No co-author trailers or AI credit lines, ever.

## Contributing

See [CLAUDE.md](CLAUDE.md) for the layout and the checklist for adding a skill. `python scripts/check_skills.py` runs in CI on every push.

## License

[MIT](LICENSE)
