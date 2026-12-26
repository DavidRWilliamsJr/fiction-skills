# Changelog

## [Unreleased]
- **Rejected: multi-round interviews or a separate "interview mode":** One short check, one round, max 3 questions. More than that recreates the 19-question wall the skill was built to avoid.
- **Rejected: asking questions about supporting characters:** Thin supporting characters stay evidence-only stubs; quizzing the author about minor characters adds friction without improving the core cast.
- **Rejected: blanket `(Provisional - confirm)` on every line:** Over-tagging made real inferences invisible. Tags now mark only genuine guesses.

## 0.5.0 - 2026-12-25
- **Quick Evidence Check (`SKILL.md`):** New step before scoring. When a core character's page evidence is thin (how they talk, what they do under pressure, what they want, and for young or magical characters, age and what others can perceive), the skill asks at most 3 short questions in one round, with a `just draft it` escape hatch. Triggered by real feedback that without it most output ends up labeled provisional or invented.
- **Evidence-Only Stubs (`SKILL.md`, template):** Supporting characters state only what the page shows, mark secondhand details as *reported by*, and mentioned-only characters (e.g., an unborn sibling) are listed as such.
- **Tag Discipline (`SKILL.md`):** `(Provisional - confirm)` is reserved for genuine guesses; beat-sheet sensory cues count as inferred until the author confirms them.
- **Voice-Dump Flag (`SKILL.md`):** Repeated-word or restart speech in quoted lines is raised as a question (cadence vs. filler) instead of scored as a trait.
- **Length Cap & Score-Anchored Contrast (`SKILL.md`, template):** One short sentence for the verdict, about 25 words per portrait sentence, one idea per Cast Contrast bullet, and *Cast Contrast at a Glance* explicitly anchored to internal `<= 2`-point / `>= 5`-point score checks so models never claim "no overlap" from surface dialogue alone.

## 0.4.0 - 2026-12-25
- **Portrait-First Default Chat View & Numbers on Request (`SKILL.md`, `references/character-profile-template.md`):** Separated the default chat view from raw 15-slider storage based on real writer feedback that printing all 15 numbered scales + band-anchor rubrics per character felt too dense and LLM-oriented. Chat replies now lead with a crisp 3–4 sentence plain-English portrait per character (zero slider codes), surface **Cast Contrast at a Glance** (*who feels too alike* / *who will clash*) whenever 2+ characters are present, keep lightly evidenced supporting characters as 1–2 line stubs, and reveal the compact 15-point breakdown on `"show the numbers"` or when reviewing a `CHARACTERS.md` save.
- **Cleaner Saved `CHARACTERS.md` Layout (`references/character-profile-template.md`):** Moved the **At-a-Glance Portrait** and **Written Texture** above the **15-Point Calibration** table inside saved profiles and moved the `1–2 / 4–6 / 8–10` band-anchor rubric to a single reference section so it is no longer copy-pasted 15 times per character.
- **Plain-English Cast Payoff First (`SKILL.md`):** Reordered **Compare Your Cast** to lead with *Verdict*, *Who Feels Too Alike*, and *Who Will Clash* before the Cast Contrast Matrix grid.
- **"What Makes This Different?" README Section (`README.md`):** Replaced the technical comparison table with a plain-English *Why Not Just Ask ChatGPT?* breakdown emphasizing standardized cast comparison, overlap detection, Under-18 realism, candid craft pushback, draft/note extraction, and lossless `VOICE_BIBLE.md` handoff, alongside an updated portrait-first sample output and plain-English action names.
- **Under-18 Calibration Guardrail (`SKILL.md`, `references/character-profile-template.md`):** Added Youth & Teen calibration rules requiring explicit story justification for miniature-adult poles (`D1 > 5`, `D4 > 5`, `C4 >= 8`, `D3 < 5`) and calm-middle adult poise (`D2` / `S2` in `4–6`), plus an author-override-only motive check on `C1 <= 2` and `S5` in `4–6`.
- **Plain-English Action Names & Quick Menu (`SKILL.md`, `references/calibration-and-examples.md`):** Replaced abstract `Mode 1 / 2 / 3` and `Path A / B / C` labels with plain-English action names (*Build or Recalibrate a Character*, *Remix an Archetype*, *Compare Your Cast*) and added a quick *"What do you want to do?"* menu when invoked without input.
- **Closing Trail Footer (`SKILL.md`):** Added a visually separated (`---` + italicized) closing footer with a quiet, contextual **Optional next pass** note (plain skill names, zero URLs) pointing to `Fiction Voice`, `Fiction Canon`, or `Story State Auditor` as cast complexity grows.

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
