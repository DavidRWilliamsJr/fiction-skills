# Fiction Skills

Read-only editorial skills for fiction writers — pairing **zero-dependency Python 3.9+ scanners** with **voice-aware editorial passes** that never modify your manuscript files.

## Quick Install (`skills.sh`)

Install the full suite in one command:
```bash
npx skills add DavidRWilliamsJr/fiction-skills
```

Or install a single skill:
```bash
npx skills add DavidRWilliamsJr/fiction-skills --skill fiction-pacing
npx skills add DavidRWilliamsJr/fiction-skills --skill fiction-lint
```

---

## Included Skills

| Skill | Version | Zoom Level | What It Catches | Docs |
|---|---|---|---|---|
| **`fiction-pacing`** | `0.1.0` | Scene / beat / paragraph (macro flow) | Double-delivery narrator echoes, backstory stalls, exposition vs. description balance, spatial POV slips, and premature mystery-solving | [README](skills/fiction-pacing/README.md) · [SKILL](skills/fiction-pacing/SKILL.md) |
| **`fiction-lint`** | `0.6.0` | Word / sentence (micro polish) | Repeated descriptors, close workhorse-word clusters, cross-chapter echoes, clichés, AI phrase tics, em-dashes, and stray export artifacts (`\!`, `\|`) | [README](skills/fiction-lint/README.md) · [SKILL](skills/fiction-lint/SKILL.md) |

---

## Recommended Order of Operations

> **Draft → `fiction-pacing` (cut echoes, fix drag/mode) → `fiction-lint` (final word & sentence polish)**

1. **Run `fiction-pacing` first** so you don't spend time polishing word clusters inside paragraphs you end up cutting or compressing.
2. **Run `fiction-lint` second** to sweep both the original draft and any fresh word echoes introduced during your pacing edits.

*(Both skills are strictly read-only, require only Python 3.9+ with zero `pip install`, protect deliberate author voice and canon constants, and work best on one `.md` or `.txt` chapter at a time.)*

---

## Repository Layout

```text
fiction-skills/
├── README.md
├── LICENSE
├── .gitattributes
├── .gitignore
└── skills/
    ├── fiction-lint/
    │   ├── SKILL.md
    │   ├── scripts/scan_prose.py
    │   └── references/
    └── fiction-pacing/
        ├── SKILL.md
        ├── scripts/scan_pacing.py
        └── references/
```

## License

MIT — see [`LICENSE`](LICENSE).
