# Setup Reference (`fiction-lint`)

*Human reference documentation only—the AI agent must never modify skill or agent configuration directories at runtime.*

`fiction-lint` requires **Python 3.9+** (standard library only—no `pip install` needed).

## Standard CLI Setup (`skills.sh`)

```bash
npx skills add DavidRWilliamsJr/fiction-skills --skill fiction-lint
```

## Supported Agent Discovery Locations (Reference Only)

| Agent | Project Path | User Path |
|---|---|---|
| **Antigravity** | `.agents/skills/fiction-lint/` | `~/.gemini/config/skills/fiction-lint/` |
| **Claude Code** | `.claude/skills/fiction-lint/` | `~/.claude/skills/fiction-lint/` |
| **Codex** | `.agents/skills/fiction-lint/` (or `.codex/skills/fiction-lint/`) | `~/.codex/skills/fiction-lint/` |

## Verify Scanner

```bash
python .agents/skills/fiction-lint/scripts/scan_prose.py --help
```
