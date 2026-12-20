# Changelog

## 0.3.1 - 2026-12-20
- **Candid Craft (No Sycophancy) (`SKILL.md`):** Added Core Rule 8 for earned positive feedback without generic flattery/deference, plus plain-English one-shot trade-off feedback when a proposed trait feels flat or overlaps another cast member (while respecting the author's choice to keep it as-is).
- **Hybrid Mode Labeling & Fixed Mode 3 Matrix (`SKILL.md`):** Clarified under Mode Selection that invoking Mode 2 on an existing canon character should be labeled as a hybrid **Mode 1 Path C + Mode 2 seed** (anchoring canon traits first), and locked Mode 3 to a fixed Cast Contrast Matrix column structure (`Slider | <Char 1> | ... | Spread / Note`) with delta-only summaries on immediate back-to-back reruns.
- **Rejected — Separate "Tough Editor / Stress-Test Mode" & Audit Scope Footer:** Rejected an extra tough mode in favor of always-on Candid Craft, and intentionally omitted the audit-style scope footer since `fiction-character` is a pre-drafting creation tool rather than a chapter audit.

## 0.3.0 - 2026-12-16
- **Two-Way `CHARACTERS.md <-> VOICE_BIBLE.md` Handoff & Path C (Import & Recalibrate):** Added Mode 1 Path C for importing and calibrating existing characters from `VOICE_BIBLE.md`, cast/genealogy docs, or drafted chapters, plus lossless targeted back-sync of 1–2 newly discovered voice guardrails/stress tells into an existing `VOICE_BIBLE.md` section.
- **Lean Clarification Rule (Conditional Toggles):** Preserved the 15 fixed sliders while permitting brief inline conditional notes (`baseline -> shift` or `context A / B`) on at most 3–5 sliders per character.
- **`D4` Domain Breadth Cue:** Added `sharp in [X] / sheltered or blind in [Y]` to `D4` (Wisdom Style) and Mode 3 Cast Contrast Checks to prevent false overlaps between characters sharing a numerical score.
- **Spoiler-Free Growth Rule & `<<TBD>>` Permission on `The Contradiction`:** Restricted optional **Growth Direction** to internal psychological direction only (no plot spoilers; `<<TBD>>` allowed), and explicitly permitted `<<TBD: refine after drafting>>` on **The Contradiction** so the skill never invents gimmicky quirks just to fill a box.

## 0.2.0 - 2026-12-15
- Added plain-English **Core Assumption** and optional **Growth Direction** fields to `references/character-profile-template.md` and Mode 1 Turn 3 so `CHARACTERS.md` maps cleanly 1:1 to `story-state.json` (`core_assumption` / `growth_direction`) without requiring JSON.
- Added explicit **Permission to Fail** guidance allowing provisional traits and intentional character rule-breaks.

## 0.1.0 - 2026-12-14
- Initial release of `fiction-character`: a read-only, zero-PII 15-point standardized character creation engine for fiction writers.
- Added Mode 1 (Guided Character Builder with 3-turn batched intake and Fast-Track from Concept), Mode 2 (Archetype Remix & Ideation), and Mode 3 (Cast Contrast Check).
- Added `references/character-profile-template.md` with clear `1–2 / 4–6 / 8–10` band anchors across Communication (`C1–C5`), Decision & Mindset (`D1–D5`), and Social & Emotional Maturity (`S1–S5`), plus 4 Written Texture prompts and the Fine-Tip Pen guardrail.
- Added `references/calibration-and-examples.md` with 4 Reference Calibration Archetypes (`#01`–`#04`), remix recipes, and an approval-gated starter handoff format for `VOICE_BIBLE.md` (`fiction-voice`).
