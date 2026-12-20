# Fiction Pacing

**A read-only pacing and detail-calibration audit for fiction drafts.** Pairs a zero-dependency Python scanner with an editorial pass that diagnoses when crisp exposition works better than sensory description (and vice versa), catches narrator double-delivery echoes, and protects canon constants and foreshadowing plants without ever editing your files.

**Good to Know / Limitations:**
- **Chat-based only (plain Markdown):** Runs directly inside your AI chat with no custom UI or separate app.
- **Plain text only (`.md` or `.txt`):** Does not read `.docx`, `.pdf`, or `.rtf` files directly. Export or paste one chapter as Markdown or plain text.
- **One chapter at a time (best under ~6,000 words):** Built for chapter- or scene-level audits, not full-novel single-pass dumps.
- **Strictly read-only (diagnosis only):** Never edits your files and does not generate rewritten prose unless you explicitly ask for a sample rewrite. *(Makes no file writes and no network requests.)*
- **Requires Python 3.9+ (standard library only):** No `pip install` or external packages needed, and the deterministic scanner runs via Python.
- **English prose:** Patterns and echo heuristics are tuned for English fiction drafts.

*(See [`INSTALL.md`](INSTALL.md) for compatible Antigravity, Claude Code, and Codex discovery paths.)*

---

## Fiction Pacing vs. Generic AI Editors

| Capability | Generic AI Rewriter / Word-Cutter | `fiction-pacing` |
|---|---|---|
| **Edits your manuscript files?** | Usually rewrites in place | **Strictly read-only** (diagnoses + actionable recommendations only) |
| **Forces arbitrary word-count cuts?** | Often trims voice and worldbuilding | **No** (calibrates mode and detail density to scene tempo) |
| **Protects canon constants & plants?** | Frequently erodes numbers and clues | **Yes** (explicitly lists every protected constant/plant before recommending cuts) |
| **Preserves surrounding context?** | Often summarizes in one-liners | **Yes** (quotes full verbatim paragraphs and beat mechanics) |
| **Finds echoes deterministically?** | No (LLM guesswork) | **Yes** (Python scanner gives line numbers; editorial pass confirms) |
| **Ranks what to fix first?** | Flat list | **Yes** (High / Medium / Low severity + triage table) |
| **Protects deliberate repetition?** | Flags it anyway | **Yes** (Protected / Intentionally Kept bucket) |
| **Drops unsolicited rewrites?** | Usually rewrites everything unasked | **No** (offers sample rewrites only if you ask) |

---

## Six Diagnostic Craft Lenses

1. **Mode Selection & Real-Time Weight:** Identifies when crisp summary outperforms camera-level description (scale, schedules, routine travel) and when concrete real-time scenes outperform dry narrator summary (hazards, emotional turning points, active internal pushback, and stance shifts).
2. **The Double-Delivery / Echo Trap:** Catches places where the draft delivers the exact same fact twice across modes (in-world alert -> narrator translation, dialogue -> narrator restatement, or repeated realizations across beats).
3. **Tempo vs. Detail Density:** Flags pre-action encyclopedia paragraphs, stacked passive room/instrument inventories during lulls, narrator essays during active crises, and clinical recaps crowding quiet aftermath dialogue.
4. **Detail Calibration:** Spots over-described mechanics and redundant sensory modifiers alongside under-described spatial whiplash, POV-camera contradictions, and unanchored time jumps.
5. **Double-Duty Check:** Explicitly flags high-density passages that advance worldbuilding and character psychology at the same time (`Keep` anchors) so you know what *not* to cut.
6. **Suspense, Diagnostic Pacing & Stakes Momentum:** Flags premature mystery-solving (requiring mundane diagnostic friction first), over-explained scares, and mid-chapter stakes deflation where active pressure resets cleanly to zero without fallout.

---

## Sample Audit Output (Excerpt)

```markdown
### Fiction Pacing Audit — Chapter 3

#### Summary
`3 flags: 1 High, 1 Medium, 1 Low.` Pacing holds well overall; the main fix is cutting a narrator echo right after Tamsin's warning on L42.

| Lines | Severity | Problem | Fix |
|---|---|---|---|
| L42–L47 | High | Narrator repeats what Tamsin just said | Cut Echo |

#### Working Well (`Keep`)
- **L14–L19:** Establishes the salt embargo and Tamsin's leverage in three lines of physical action.

#### Flags

### L42–L47 — [High] Narrator repeats Tamsin's warning
> "Three salt barges never cleared the southern tollgate," Councilor Tamsin said, sliding the ledger across the oak table. "If the harbor master holds the fourth until Monday, the garrison's winter rations run dry before the first frost."
>
> It was a clear warning. The missing three barges had already strained the city's stores, and delaying a fourth shipment past Monday would leave the soldiers without enough salt to preserve their winter food.

- **Why it drags:** The second paragraph repeats every fact Tamsin just said, flattening the tension.
- **Fix (`Cut Echo`):** Drop the narrator summary and show the room's reaction instead. *(Ask if you want a sample rewrite.)*
- **Keep intact:** `3 salt barges` at the `southern tollgate`, `Monday` deadline for the `fourth` barge, winter rations failing before `the first frost`.
```

---

## Deterministic Scanner

```text
File: drafts/chapter_03.md  (paragraphs: 48, words: 3120)
Detected Story State: none
Candidate Echoes: 1
  - [strong] dialogue L42-42 -> narration L44-44 | numbers: three | terms: barges, fourth, garrison's, monday
Long Narration Runs (4+ paragraphs without dialogue): 1
  - L10-L24: 5 paragraphs, 412 words
Oversized Narration Blocks (150+ words): 0
Stacked Inventory Sentences: 0
```

Run it directly with `python .agents/skills/fiction-pacing/scripts/scan_pacing.py <file>`. Scanner hits are candidates only; the editorial pass confirms or clears them.

### Options Reference (Chat & CLI)

| CLI Flag | What It Does | How to Ask in Chat (No Terminal Needed) |
|---|---|---|
| `--echo-window <N>` | Paragraphs to look ahead for echoes (default `2`) | *"Run `fiction-pacing` on Chapter 4 and check up to 3 paragraphs ahead for echoes."* |
| `--run-length <N>` | Consecutive narration paragraphs to flag (default `4`) | *"Audit Chapter 4 and flag narration runs of 5 or more paragraphs."* |
| `--min-run-words <N>` | Minimum word count for a narration run (default `120`) | *"Audit Chapter 4 and ignore narration runs under 150 words."* |
| `--big-block <N>` | Single narration paragraph word threshold (default `150`) | *"Audit Chapter 4 and flag any narration paragraph over 120 words."* |
| `--json` | Output machine-readable JSON for scripts/automation | *(CLI / automation only)* |

---

## Usage in Chat

No scripts or CLI flags are required. Ask your agent naturally:

- *"Run `fiction-pacing` on `drafts/chapter-04.md`."*
- *"Audit Chapter 7 for dryness, double-delivery echoes, and pacing."*
- *"Check this scene's exposition vs. description balance — report only, no rewrites."*
- *"Show me a dash-free sample rewrite for Flag 2."* *(only when you want sample prose)*

---

## Included Files

```text
fiction-pacing/
├── SKILL.md                  # Read-only audit rules, 6 craft lenses, output format & checklist
├── scripts/
│   └── scan_pacing.py        # Zero-dependency read-only scanner
├── references/
│   └── examples.md           # Dash-free fiction examples (Echoes, Mode Swaps, Keep case)
├── README.md                 # Overview and sample audit excerpt
├── INSTALL.md                # Passive setup & agent discovery reference
├── CHANGELOG.md              # Release history
└── LICENSE                   # MIT License
```

## License

MIT — see [`LICENSE`](LICENSE).
