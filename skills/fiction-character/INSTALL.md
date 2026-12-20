# Setup Reference (`fiction-character`)

*Human reference documentation only—the AI agent must never modify skill or agent configuration directories at runtime.*

`fiction-character` is a chat-based, pure Markdown skill with zero external dependencies (no Python packages, custom UI, or build steps needed).

## Supported Agent Discovery Locations (Reference Only)

| Agent | Project Path | User Path |
|---|---|---|
| **Antigravity** | `.agents/skills/fiction-character/` | `~/.agents/skills/fiction-character/` |
| **Claude Code** | `.claude/skills/fiction-character/` | `~/.claude/skills/fiction-character/` |
| **Codex** | `.agents/skills/fiction-character/` (or `.codex/skills/fiction-character/`) | `~/.codex/skills/fiction-character/` |

## Verifying Setup

Once installed and your agent session restarts (or reloads skills), start a chat with a prompt such as:

- *"Use `fiction-character` to build a new character profile with me."*
- *"Run a `fiction-character` Cast Contrast Check on `CHARACTERS.md`."*
