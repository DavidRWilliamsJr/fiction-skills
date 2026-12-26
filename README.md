# Fiction Skills

Chat-based, read-only editorial skills for fiction writers — delivering plain Markdown reports directly inside your AI chat (no custom UI or separate app) by pairing **zero-dependency Python 3.9+ scanners** with **voice-aware editorial passes** that never modify your manuscript files.

## Quick Install (`skills.sh`)

Install the full suite in one command:
```bash
npx skills add DavidRWilliamsJr/fiction-skills
```

Or install a single skill:
```bash
npx skills add DavidRWilliamsJr/fiction-skills --skill fiction-character
npx skills add DavidRWilliamsJr/fiction-skills --skill fiction-pacing
npx skills add DavidRWilliamsJr/fiction-skills --skill fiction-voice
npx skills add DavidRWilliamsJr/fiction-skills --skill fiction-lint
```

---

## Included Skills

| Skill | Version | Zoom Level | What It Does / Catches | Docs |
|---|---|---|---|---|
| **`fiction-character`** | `0.5.0` | Pre-drafting / cast design | Builds plain-English character portraits backed by 15 fixed scales to catch cast overlap, spot scene friction, keep young characters realistic, remix archetypes, and sync with `VOICE_BIBLE.md` | [README](skills/fiction-character/README.md) · [SKILL](skills/fiction-character/SKILL.md) |
| **`fiction-pacing`** | `0.3.1` | Scene / beat / paragraph (macro flow) | Double-delivery narrator echoes, backstory stalls, short-span jargon/spec stacks, exposition vs. description balance, spatial POV slips, and premature mystery-solving | [README](skills/fiction-pacing/README.md) · [SKILL](skills/fiction-pacing/SKILL.md) |
| **`fiction-voice`** | `0.4.0` | Character / dialogue (voice & register) | Out-of-character dialogue, stress/relaxed register drift, interlocutor mismatches, interiority leaks, and bootstraps a `VOICE_BIBLE.md` | [README](skills/fiction-voice/README.md) · [SKILL](skills/fiction-voice/SKILL.md) |
| **`fiction-lint`** | `0.9.1` | Word / sentence (micro polish) | Repeated descriptors, close workhorse-word clusters, tight-window local echoes, cross-chapter echoes, clichés, AI phrase tics, em-dashes, and stray export artifacts (`\!`, `\|`) | [README](skills/fiction-lint/README.md) · [SKILL](skills/fiction-lint/SKILL.md) |

---

## Recommended Order of Operations

> **`fiction-character` (design cast) → Draft → `fiction-pacing` (cut echoes, fix drag/mode) → `fiction-voice` (check dialogue & register) → `fiction-lint` (final word & sentence polish)**

1. **Run `fiction-character` before (or between) drafts** to standardize new characters, check cast overlap, and export starter `VOICE_BIBLE.md` cards.
2. **Run `fiction-pacing` first on drafts** so you don't spend time polishing dialogue or word clusters inside paragraphs you end up cutting or compressing.
3. **Run `fiction-voice` second** to verify character register, interlocutor shifts, and never-uses — and grow your `VOICE_BIBLE.md` with new verbatim anchor lines.
4. **Run `fiction-lint` third** to sweep word clusters, clichés, and echoes; it automatically detects your `VOICE_BIBLE.md` to protect deliberate character cadence.

*(All four skills are strictly read-only on manuscript files, require zero `pip install`, protect deliberate author voice and canon constants, and work best on plain `.md` or `.txt` files. Optional Plus companion skills — starting with `fiction-scene-coach`, with `fiction-subtext`, `fiction-canon`, and `story-state-auditor` coming soon — are available exclusively on [agensi.io](https://agensi.io).)*

---

## Repository Layout

```text
fiction-skills/
├── README.md
├── LICENSE
├── .gitattributes
├── .gitignore
└── skills/
    ├── fiction-character/
    │   ├── SKILL.md
    │   └── references/
    ├── fiction-lint/
    │   ├── SKILL.md
    │   ├── scripts/scan_prose.py
    │   └── references/
    ├── fiction-pacing/
    │   ├── SKILL.md
    │   ├── scripts/scan_pacing.py
    │   └── references/
    └── fiction-voice/
        ├── SKILL.md
        └── references/
```

## License

MIT — see [`LICENSE`](LICENSE).
