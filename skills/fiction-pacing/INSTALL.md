# Setup Reference (`fiction-pacing`)

*Human reference documentation only—the AI agent must never modify skill or agent configuration directories at runtime.*

`fiction-pacing` requires **Python 3.9+** (standard library only, no `pip install` needed).

## Standard CLI Setup (`skills.sh`)

```bash
npx skills add DavidRWilliamsJr/fiction-skills --skill fiction-pacing
```

## Supported Agent Discovery Locations (Reference Only)

| Agent | Project Path | User Path |
|---|---|---|
| **Antigravity** | `.agents/skills/fiction-pacing/` | `~/.gemini/config/skills/fiction-pacing/` |
| **Claude Code** | `.claude/skills/fiction-pacing/` | `~/.claude/skills/fiction-pacing/` |
| **Codex** | `.agents/skills/fiction-pacing/` (or `.codex/skills/fiction-pacing/`) | `~/.codex/skills/fiction-pacing/` |

## Verify Scanner

```bash
python .agents/skills/fiction-pacing/scripts/scan_pacing.py --help
```
