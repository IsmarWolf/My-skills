# claude-skills

My Claude Code skills, one folder per skill.

| Skill | What it does |
|---|---|
| [3d-print](3d-print/) | Design, prove, and export 3D-printable parts with the OpenSCAD and build123d MCP servers. Ships `check_print.py`, an STL print-readiness checker (needs `trimesh`, `numpy`). |
| [repo-discoverability](repo-discoverability/) | Audit all your repos and improve GitHub, web, and AI search discoverability, with approval gates and no AI attribution. |

## Install

Each skill is a folder with a `SKILL.md`. Put it in `~/.claude/skills/`.

Windows (PowerShell), linked so edits here are live in Claude:

```powershell
New-Item -ItemType Junction -Path "$HOME\.claude\skills\<skill>" -Target "$PWD\<skill>"
```

macOS/Linux:

```bash
ln -s "$PWD/<skill>" ~/.claude/skills/<skill>
```

## Add a new skill

1. Create `<skill-name>/SKILL.md` with `name` and `description` frontmatter. The description decides when Claude loads it, so say what it does and when to use it.
2. Put any scripts the skill runs inside the same folder and reference them from `SKILL.md`, never by an absolute path on one machine.
3. Link it into `~/.claude/skills/` (see Install), test it, then add a row to the table above.

## License

[MIT](LICENSE)
