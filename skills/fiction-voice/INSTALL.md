# Setup Reference (`fiction-voice`)

*Human reference documentation only—the AI agent must never modify skill or agent configuration directories at runtime.*

`fiction-voice` is a chat-based, pure Markdown skill with zero external dependencies (no Python packages, custom UI, or build steps needed).

## Supported Agent Discovery Locations (Reference Only)

| Agent | Project Path | User Path |
|---|---|---|
| **Antigravity** | `.agents/skills/fiction-voice/` | `~/.agents/skills/fiction-voice/` |
| **Claude Code** | `.claude/skills/fiction-voice/` | `~/.claude/skills/fiction-voice/` |
| **Codex** | `.agents/skills/fiction-voice/` (or `.codex/skills/fiction-voice/`) | `~/.codex/skills/fiction-voice/` |

## Verifying Setup

Once installed and your agent session restarts (or reloads skills), start a chat with a prompt such as:

- *"Use `fiction-voice` to extract a starter `VOICE_BIBLE.md` from Chapter 1."*
- *"Run `fiction-voice` on `drafts/chapter-04.md` against `VOICE_BIBLE.md`."*
