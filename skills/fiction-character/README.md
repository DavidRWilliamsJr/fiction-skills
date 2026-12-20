# Fiction Character

**A read-only character creation engine and 15-point standardized questionnaire for fiction writers.** Builds zero-PII psychological and voice profiles in calm, batched turns, remixes calibration archetypes when you are stuck, checks cast-wide overlap, and optionally exports starter cards for `VOICE_BIBLE.md` (`fiction-voice`).

**Good to Know / Limitations:**
- **Chat-based only (plain Markdown):** Runs directly inside your AI chat with no custom UI or separate app.
- **Zero-PII by design:** Models behavioral mechanics, speech patterns, and psychological drivers without storing real-world personal data.
- **Calm, batched intake:** Never dumps 19 questions in a single wall of text—walks through creation in at most 3 short turns (or fast-tracks from a rough concept paragraph).
- **Strictly read-only on manuscripts:** Never edits your draft, outline, or note files. `CHARACTERS.md` (and optional `VOICE_BIBLE.md` starter cards) are only written after your explicit approval.
- **Zero dependencies:** Pure Markdown skill — no Python packages or build steps required.
- **Two-way sync with `fiction-voice`:** Exports starter `VOICE_BIBLE.md` cards for new characters **or** imports existing characters from `VOICE_BIBLE.md`/cast notes and merges newly discovered guardrails back losslessly.

*(See [`INSTALL.md`](INSTALL.md) for compatible Antigravity, Claude Code, and Codex discovery paths.)*

---

## Fiction Character vs. Generic AI Character Sheets

| Capability | Generic AI Character Prompt | `fiction-character` |
|---|---|---|
| **Standardizes traits across a cast?** | Freeform paragraphs that are hard to compare | **Yes** (15-point `[C1..S5]` array across 3 categories with `1–2 / 4–6 / 8–10` anchors) |
| **Prevents flat "RPG stat" caricatures?** | Often turns traits into mechanical checklists | **Yes** (requires *The Contradiction*, *Stress Tell*, *Blind Spot*, and the *Fine-Tip Pen Rule*) |
| **Overwhelms with 20 questions at once?** | Frequently dumps long intake forms | **No** (batched into 3 calm turns, or fast-tracks from a rough idea) |
| **Spots cast-wide sameness?** | Reviews one character in isolation | **Yes** (Mode 3 Cast Contrast Matrix flags overlap clusters and `>= 5`-point friction pairs) |
| **Helps when you are stuck?** | Generic brainstorming lists | **Yes** (Mode 2 Calibration Matrix + Slider Inversion, Cross-Pollination, and Setting Reskin) |
| **Connects to dialogue auditing?** | Disconnected one-off output | **Yes** (optional starter-card handoff to `VOICE_BIBLE.md` for `fiction-voice`) |

---

## Three Modes

1. **Mode 1 — Guided Character Builder & Recalibrator:**
   - **Path A (Interactive 3-Turn Questionnaire):** Builds a complete 15-point profile (with up to 3–5 optional **Lean Clarification** conditional toggles and `D4` domain breadth) + 4 Written Texture blocks across 3 short, low-friction turns.
   - **Path B (Fast-Track from Concept):** Converts a rough paragraph or vibe into a provisional standardized profile with at most 3 focused follow-up questions.
   - **Path C (Import & Recalibrate Existing Character):** Pulls an existing character from `VOICE_BIBLE.md`, cast/genealogy notes, or drafted chapters into a standardized 15-point profile and optionally back-syncs 1–2 newly uncovered guardrails into `VOICE_BIBLE.md` losslessly.
2. **Mode 2 — Archetype Remix & Ideation:**
   - Uses 4 Reference Calibration Archetypes (`#01` Gruff Mentor, `#02` Rigid Bureaucrat, `#03` Pageant Perfectionist, `#04` Well-Meaning Official) or your existing cast to run **Slider Inversion**, **Cross-Pollination**, or **Setting / Genre Reskin**.
3. **Mode 3 — Cast Contrast Check:**
   - Compares 2+ profiles side by side to flag **Overlap Clusters** (`<= 2`-point spread across the cast) and highlight **High-Friction Pairings** (`>= 5`-point gaps).

---

## Sample Output (Excerpt)

```markdown
## Tomas Halvorsen
- **Role / Context:** Chief Salvage Mechanic on an aging orbital drydock
- **Quick Slider Array:** `[10, 7, 6, 4, 5, 4, 4, 6, 2, 3, 5, 7, 2, 4, 3]`

### D. Written Texture
1. **Speech Tics & Launchpads:** Opens hard corrections with *"Listen to me"* or *"Let me tell you something"* to hold the floor.
2. **Stress Tell:** Volume rises sharply, then launches into a colorful cautionary analogy that barely fits the immediate crisis.
3. **The Contradiction:** Shows affection through practical fixes rather than warm words; stays blunt even while helping.
4. **Core Motivation / Blind Spot:** Wants his crew self-reliant and safe; blind to how intimidating he comes across at first.

### E. Usage Guardrail
- **Fine-Tip Pen Rule:** Deploy verbal launchpads only at genuine friction pivots—never as a mechanical checklist.
```

---

## Plain-English Chat Examples

- *"Use `fiction-character` to build a new antagonist with me step by step."*
- *"Run `fiction-character` on this rough paragraph and score the 15-point profile for me."*
- *"Use `fiction-character` to cross-pollinate Archetype `#01` and `#04` into a Victorian innkeeper."*
- *"Run a `fiction-character` Cast Contrast Check on `CHARACTERS.md` to see where my cast overlaps."*
- *"Export Tomas's approved profile as a starter `VOICE_BIBLE.md` card for `fiction-voice`."*

---

## Included Files

```text
fiction-character/
├── SKILL.md                                   # Core rules, 3 modes, batched questionnaire & checklist
├── references/
│   ├── character-profile-template.md          # Standardized 15-point CHARACTERS.md template & band anchors
│   └── calibration-and-examples.md            # Calibration Matrix (#01-#04), remixes & VOICE_BIBLE handoff
├── README.md                                  # Overview, comparison table & sample output
├── INSTALL.md                                 # Passive setup & agent discovery reference
├── CHANGELOG.md                               # Release history
└── LICENSE                                    # MIT License
```

## License

MIT — see [`LICENSE`](LICENSE).
