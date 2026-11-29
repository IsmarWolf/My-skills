# My skills

Agent skills I use with Claude Code to fix slow Wi-Fi and keep my projects findable.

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

### Networking

| Skill | What it does |
|---|---|
| [wifi-speed-doctor](skills/networking/wifi-speed-doctor/SKILL.md) | Diagnose slow or unstable Wi-Fi on Windows, macOS, or Linux, find the real bottleneck (device, Wi-Fi link, router, or ISP), estimate the realistic speed gain, and apply only approved router or client changes with before/after measurement and rollback. Read-only unless you approve a change. |

### GitHub

| Skill | What it does |
|---|---|
| [repo-discoverability](skills/github/repo-discoverability/SKILL.md) | Audit all your repos and make them easier to find on GitHub, web search, and AI search. Read-only audit first, prioritized checklist, then only approved edits. Skips repos you don't own and never adds AI attribution to commits. |

## Why these skills

- **Proof, not vibes.** Wi-Fi is faster when the after-measurement says so, not when a setting looks better. A repo is improved when the audit gap is gone, not when the README is longer.
- **You stay in control.** Skills that touch your router, git, GitHub, or files outside the chat stop for approval first, and never ask for passwords in chat.
- **Your name on your work.** When a skill edits your READMEs and docs for better discoverability, the commits are yours alone: no co-author trailers or AI credit lines.

## Contributing

See [CLAUDE.md](CLAUDE.md) for the layout and the checklist for adding a skill. `python scripts/check_skills.py` runs in CI on every push.

## License

[MIT](LICENSE)
