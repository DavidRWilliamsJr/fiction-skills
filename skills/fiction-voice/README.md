# Fiction Voice

**A read-only character voice and dialogue audit paired with a Markdown Voice Bible builder.** Bootstraps a clean, human-editable `VOICE_BIBLE.md` from 1 to 3 existing chapters (or a few short questions), then audits future chapters across six genre-agnostic lenses with full verbatim context and zero unsolicited rewrites.

**Good to Know / Limitations:**
- **Chat-based only (plain Markdown):** Runs directly inside your AI chat with no custom UI or separate app.
- **Plain text only (`.md` or `.txt`):** Best used on Markdown or plain-text chapters rather than binary `.docx` or `.pdf` files.
- **One chapter or scene at a time (best under ~6,000 words):** Keeps every flagged line anchored in full verbatim paragraph context.
- **Strictly read-only on manuscripts:** Never edits your draft, outline, or note files. `VOICE_BIBLE.md` is only created or updated after your explicit approval.
- **Zero dependencies:** Pure Markdown skill — no Python packages or build steps required.
- **Plays directly with `fiction-lint`:** Naming your file `VOICE_BIBLE.md` automatically triggers `fiction-lint`'s Tier-1 voice-guide auto-discovery so deliberate character cadence and habits are protected during prose linting too.

*(See [`INSTALL.md`](INSTALL.md) for compatible Antigravity, Claude Code, and Codex discovery paths.)*

---

## Fiction Voice vs. Generic AI Dialogue Checks

| Capability | Generic AI Prompt | `fiction-voice` |
|---|---|---|
| **Edits your manuscript files?** | Often rewrites dialogue in place | **Strictly read-only** (diagnoses + recommendations only) |
| **Requires a huge upfront setup?** | Often needs long manual prompts | **No** (extracts a starter `VOICE_BIBLE.md` from 1 to 3 chapters, or asks 4 to 5 quick questions) |
| **Keeps a writer-editable bible?** | Buried in chat history or JSON | **Yes** (clean, scannable `VOICE_BIBLE.md` Markdown cards) |
| **Preserves surrounding context?** | Often isolates one-line quotes | **Yes** (quotes full verbatim surrounding paragraphs) |
| **Handles ambiguous canon conflicts?** | Guesses and declares one wrong | **Yes** (85% confidence gate presents both variants for author choice) |
| **Grows with your draft?** | Static | **Yes** (proposes standout new verbatim anchor lines after each audit) |

---

## Two Modes

1. **Mode 1 — Voice Bible Builder:**
   - **Path A (Extract from 1 to 3 existing chapters):** Scans your prose and drafts starter character cards with verbatim anchor lines for you to approve before writing `VOICE_BIBLE.md`.
   - **Path B (Quick guided setup):** Asks at most 5 short questions per character to spin up a starter card before you draft.
2. **Mode 2 — Six-Lens Character Voice Audit:**
   - **Era / Age / Arc Register** — Matches the character's current timeline or story stage.
   - **Emotional Register** — Checks *Under Stress* vs. *Relaxed / Vulnerable* tells.
   - **Interlocutor Shift** — Verifies tone changes based on who they are speaking to.
   - **Verbal Habits & Never-Uses** — Protects deliberate quirks and flags character or project-wide bans.
   - **Interiority vs. Spoken Voice** — Catches internal traits or secrets leaking into spoken speeches.
   - **Bible Coverage & Anchor Growth** — Proposes standout new verbatim anchor lines for `VOICE_BIBLE.md`.

---

## Sample Audit Output (Excerpt)

```markdown
### 1. Verdict
`1 Hard Flag, 1 Soft Flag across 2 speaking characters (Mara, Devon).`

### 2. What Matches the Bible
| Character | Bible Rule | Draft Evidence |
|---|---|---|
| Mara | Clipped baseline rhythm (drops subjects) | *"Valve's stuck. Leave it."* (L85) |

### 3. Flagged Lines

#### [Hard] L91 — Mara voices foreman/pay worry aloud to Devon (Lens 5: Interiority vs. Spoken Voice)
> Mara set the torque wrench on the grate and wiped grease across her trousers. "Look, Devon, I've been carrying this whole shift on my back, and if the foreman docks my pay again because of a blown seal, I honestly don't know how I'm going to keep holding everything together."
>
> Devon stared at her, his mug halfway to his mouth.

- **Diagnosis:** Breaks Mara's Interiority vs. Spoken Voice rule (she keeps foreman/pay worry internal to shield Devon) and her Hard Never-Uses guardrail.
- **Recommendation (`Tighten Register`):** Keep the worry internal or physical, and give Devon a short, practical spoken line instead.

### 5. Voice Bible Notes (Proposed)
- **Suggested new anchor line for Mara:** *"Grab a coat, Dev. Wind's up on the catwalk."* (Ch. 4, L88)
```

---

## Plain-English Chat Examples

- *"Use `fiction-voice` to build a starter `VOICE_BIBLE.md` from `drafts/ch01.md` and `drafts/ch02.md`."*
- *"Run `fiction-voice` to add a new character card for Elena with a few quick questions."*
- *"Audit `drafts/ch05.md` with `fiction-voice` against `VOICE_BIBLE.md`."*
- *"Check Mara's dialogue in this scene for voice drift and suggest any new anchor lines."*

---

## Included Files

```text
fiction-voice/
├── SKILL.md                          # Audit rules, 6 lenses, builder workflow & checklist
├── references/
│   ├── voice-bible-template.md       # Clean, writer-editable VOICE_BIBLE.md template
│   └── examples.md                   # Dash-free calibration examples (Builder + Audit)
├── README.md                         # Overview and sample output
├── INSTALL.md                        # Passive setup & agent discovery reference
├── CHANGELOG.md                      # Release history
└── LICENSE                           # MIT License
```

## License

MIT — see [`LICENSE`](LICENSE).
