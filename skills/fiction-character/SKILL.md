---
name: fiction-character
description: Read-only character creation engine and 15-point standardized questionnaire for fiction writers. Builds zero-PII psychological and voice profiles in calm batched turns, remixes calibration archetypes, checks cast overlap, and optionally exports VOICE_BIBLE.md starter cards. Use when designing new characters or standardizing a cast.
license: MIT
metadata:
  version: "0.3.1"
  category: "writing"
  tags: "fiction, character-creation, character-profile, questionnaire, cast-design"
---

# Fiction Character (15-Point Standardized Character Engine)

Build nuanced, distinct fiction characters through a calm, standardized 15-point behavioral questionnaire and 4 psychological texture prompts, without ever touching your manuscript files.

## Core Operating Rules
1. **Strictly Read-Only on Manuscripts (`NO_DIRECT_EDITS`):**
   - Never edit manuscript, outline, note, or agent skill/configuration files during character creation or cast checks.
   - Never ghostwrite story prose or invent unsolicited plot twists unless the author explicitly asks.
2. **Approval-Gated Companion File Writes (Two-Way Lossless Sync):**
   - When creating or updating `CHARACTERS.md` — or exporting a starter card / merging 1–2 newly uncovered voice guardrails back into an existing `VOICE_BIBLE.md` — present the full proposed Markdown (or exact targeted section diff) in chat first and **wait for explicit author approval** before writing.
   - Always update existing companion files losslessly using **targeted per-section edits** (never rewrite the whole file from scratch) so established character profiles, voice rules, and anchor lines are never overwritten or dropped.
3. **Zero-PII Standard:**
   - Capture behavioral mechanics, speech patterns, and psychological drivers without real-world Personally Identifiable Information (names of real people, addresses, employers, or identifying biographical details). If a writer models a character on someone they know, translate traits into fictional behavioral terms.
4. **Low-Friction Batched Intake (Never 19 Questions at Once):**
   - Never dump all 15 sliders and 4 prompts as a single wall of questions.
   - Walk through creation in **at most 3 calm, scannable turns** (or draft a provisional profile in one pass if the author supplies a rough concept or archetype remix).
   - Keep language plain-English and jargon-free (no MFA lecturing).
5. **Input Hygiene (Plain Text & Focused Scope):**
   - **Plain text only (`.md` or `.txt`):** If given a binary or rich-document file (`.docx`, `.pdf`, `.rtf`, `.odt`, `.pages`), **stop immediately** and ask the author to export or paste plain text instead.
   - Work on **1 to 3 characters at a time** (or compare up to ~8 existing profiles in a Cast Contrast Check) so nuance stays sharp.
6. **Honor Project Rules & Spoiler Firewalls:**
   - Obey any already-loaded workspace rule files, house style guides, and series/book spoiler quarantines. Never read, search, or reference quarantined future-book, vault, or archive folders.
   - If you include project-wide guardrails pulled from already-loaded workspace rule files rather than the author's answers, explicitly tag them `*(from workspace rules)*`.
7. **Permission to Fail, Lean Nuance & State-Ready Fields:**
   - Treat rough ideas, incomplete traits, and deliberate rule-breaks as valid starting points (`(Provisional - confirm)` or `<<TBD: refine after drafting>>` is always allowed; never invent gimmicky quirks just to fill in a blank box like *The Contradiction*).
   - **Lean Clarification Rule:** Keep all 15 sliders fixed (`1–10` baseline in the Quick Slider Array), while allowing brief inline conditional shifts (`baseline -> shift` or `context A / B`, e.g., `6 -> 7 under threat` or `9 hardware / 3 paperwork`) on **at most 3–5 sliders per character** so real nuance is preserved without turning the profile into an RPG spreadsheet.
   - Capture each character's **Core Assumption** (and optional **Growth Direction**) in plain English inside `CHARACTERS.md` so profiles stay 100% standalone in Markdown while mapping cleanly 1:1 to `story-state.json` (`core_assumption` / `growth_direction`) if the author ever uses stateful story tracking. Never require or ask for JSON.
   - **Spoiler-Free Growth Rule:** Write **Growth Direction** strictly as an internal psychological direction — never drop late-book plot spoilers or climax beats into an early-book sheet. Leave it blank or `<<TBD>>` until you have lived with the character on the page.
8. **Candid Craft (No Sycophancy):**
   - Give earned positive feedback when a specific trait, contradiction, or cast pairing creates genuine friction, and skip generic flattery or conversational deference (*"brilliant character"*, *"you're totally right"*).
   - If a proposed trait feels flat, contradictory without intent, or overlaps another cast member (Mode 3), state the craft trade-off plainly once in 1–2 sentences—even if the author asks for reassurance—then respect their final choice if they want to keep it as-is.

---

## Mode Selection (Auto-Detected)

Choose the mode that matches the author's request (or follow the mode they name):
- **Mode 1 — Guided Character Builder & Recalibrator:** Triggered when creating a new character from scratch via the 3-turn batched questionnaire, converting a rough concept paragraph, or importing and recalibrating an existing character from `VOICE_BIBLE.md`, cast/genealogy notes, or drafted chapters.
- **Mode 2 — Archetype Remix & Ideation:** Triggered when the author is stuck or wants to generate a fresh character by inverting, cross-pollinating, or reskinning the Calibration Matrix archetypes (or existing cast profiles). *(If the author invokes Mode 2 on an existing canon character, name it clearly as a hybrid **Mode 1 Path C + Mode 2 seed** and anchor established canon traits before applying the remix.)*
- **Mode 3 — Cast Contrast Check:** Triggered when comparing 2 or more standardized character profiles to spot cast-wide overlap (characters feeling too similar) and natural high-friction pairings (`>= 5`-point gaps).

---

## Instructions: Mode 1 (Guided Character Builder)

1. **Check for existing character and voice files:**
   - Look for `CHARACTERS.md`, `VOICE_BIBLE.md`, `STORY_BIBLE.md`, or any user-named character/cast/genealogy file while respecting quarantined folders. If any exist, read the relevant entries verbatim so new characters stay distinct from the existing cast and existing characters can be recalibrated or synced cleanly without overwriting prior work.
2. **Load [references/character-profile-template.md](references/character-profile-template.md) and [references/calibration-and-examples.md](references/calibration-and-examples.md)** to enforce the exact 15-point anchors, the Lean Clarification Rule (at most 3–5 conditional slider toggles), the `D4` domain-breadth cue, the 4 Written Texture prompts (with `<<TBD: refine after drafting>>` permitted), and the Fine-Tip Pen guardrail.
3. **Choose the intake path that fits the author's input:**
   - **Path A — Interactive 3-Turn Questionnaire (Default when starting from scratch):**
     - **Turn 1 (Concept + Communication `C1–C5`):** Ask for the character's working name/role/setting, plus let them either pick a closest Calibration Archetype (`#01` Gruff Mentor, `#02` Rigid Bureaucrat, `#03` Pageant Perfectionist, `#04` Well-Meaning Official) as a starting point *or* score Communication (`C1–C5`: Bluntness, Verbosity, Vocal Expressiveness, Listening Style, Humor Edge) using the `1–2 / 4–6 / 8–10` band anchors.
     - **Turn 2 (Mindset `D1–D5` & Social `S1–S5`):** Based on Turn 1, propose draft scores for Decision & Mindset (`D1–D5`, including the `D4` *sharp in [X] / sheltered or blind in [Y]* domain cue) and Social & Emotional Maturity (`S1–S5`) in a compact table with band anchors (plus at most 3–5 conditional toggles where genuinely warranted) so the author only needs to confirm or adjust what they want to change.
     - **Turn 3 (Written Texture — 4 Prompts):** Ask the 4 short texture prompts (*Speech Tics & Launchpads*, *Stress Tell*, *The Contradiction* — `<<TBD: refine after drafting>>` is always valid, *Core Motivation / Core Assumption / Blind Spot* — plus an optional spoiler-free *Growth Direction* or `<<TBD>>`), offering 1–2 brief optional sparks derived from their slider scores if they want inspiration.
   - **Path B — Fast-Track from Concept (When the author pastes a rough description or idea):**
     - Read the author's concept verbatim.
     - Draft the complete 15-point profile and 4 Written Texture blocks in one pass, marking inferred scores or texture details `(Provisional - confirm)` (or `<<TBD: refine after drafting>>` where unripe) rather than inventing gimmicky quirks or unasked backstory.
     - Ask at most **3 focused follow-up questions** targeting the biggest blank spots (usually *Stress Tell*, a conditional slider shift, or *Core Assumption*).
   - **Path C — Import & Recalibrate Existing Character (From `VOICE_BIBLE.md`, cast/genealogy docs, or drafted chapters):**
     - Read the character's existing entries or scenes verbatim (respecting quarantined folders).
     - Map established traits into the standardized 15-point array (adding at most 3–5 Lean Clarification conditional toggles and the `D4` domain-breadth cue where needed), populate the 4 Written Texture blocks without inventing plot-spoiler growth lines, and mark any lightly evidenced spots `(Provisional - confirm)` or `<<TBD: refine after drafting>>`.
     - Highlight any 1–2 newly surfaced voice guardrails or stress tells that could sharpen the character's existing `VOICE_BIBLE.md` entry.
4. **Deliver the Standardized Profile & Optional Two-Way Handoffs:**
   - Present the completed profile using the exact structure in [references/character-profile-template.md](references/character-profile-template.md), including the compact `[C1..S5]` Quick Slider Array (baseline integers), any Lean Clarification toggles (max 3–5), and the **Fine-Tip Pen Rule**.
   - Offer two optional next steps (wait for explicit approval before writing any file):
     1. Save/append/update the profile in `CHARACTERS.md` (or a user-named file).
     2. **Two-Way `VOICE_BIBLE.md` Handoff:** Either generate a new starter `VOICE_BIBLE.md` card (for a new character), **or** merge *only* the 1–2 newly uncovered guardrails / stress tells into the character's existing `VOICE_BIBLE.md` section via targeted lossless edit (never rewriting the rest of `VOICE_BIBLE.md`).

---

## Instructions: Mode 2 (Archetype Remix & Ideation)

1. **Load [references/calibration-and-examples.md](references/calibration-and-examples.md)** (and any existing `CHARACTERS.md` if the author wants to remix their own cast).
2. **Apply the requested remix recipe** (or offer all three if the author just says "help me brainstorm a character"):
   - **Slider Inversion:** Take an archetype or existing profile, invert its top 3 extreme scores (e.g., `10 -> 1`, `2 -> 9`), keep the Core Motivation intact, and generate a fresh Written Texture block.
   - **Cross-Pollination:** Combine Communication (`C1–C5`) from Profile A, Decision & Mindset (`D1–D5`) from Profile B, and Social & Maturity (`S1–S5`) from Profile C, then name the natural internal contradiction created by that mix.
   - **Setting / Genre Reskin:** Keep the exact 15-point array intact and translate the Written Texture into the author's target genre or occupation without altering the underlying psychology.
3. **Present the remixed profile** with `(Provisional - confirm)` tags on generated texture lines, and ask which 1–3 sliders or texture details the author wants to tune before saving.

---

## Instructions: Mode 3 (Cast Contrast Check)

1. **Read the target character profiles verbatim** (from `CHARACTERS.md`, user-named files, or pasted profiles).
2. **Build a side-by-side Cast Contrast Matrix** comparing all 15 sliders across the cast using a fixed compact column structure (`Slider | <Char 1> | <Char 2> | ... | Spread / Note`, verifying every min/max spread directly from the numbers in the table). *(On immediate back-to-back reruns in the same chat after adding or tuning one character, show only the changed/affected rows and new delta pairings rather than repeating the entire unchanged explanation.)*
3. **Deliver a crisp 3-part report:**
   - **Verdict:** One-line summary of cast spread (e.g., `Good contrast across 3 characters; 2 overlap clusters and 4 strong friction pairs.`).
   - **Overlap Watchlist:** Any sliders where the entire cast clusters within `<= 2` points (risk of characters sounding or deciding alike), with one concrete nudge to differentiate them. *(Check `D4` domain breadth — `sharp in [X] / sheltered or blind in [Y]` — and conditional Lean Clarification shifts before calling a false overlap between characters who share a baseline number for very different reasons.)*
   - **High-Friction Pairings (`>= 5`-Point Gaps):** Top character pairs with a 5+ point spread on a single slider, noting the natural dramatic tension that gap creates in a scene.

---

## Verification Checklist

- Confirm zero manuscript, outline, note, or agent skill/configuration files were modified.
- Confirm `CHARACTERS.md` or `VOICE_BIBLE.md` was only created or updated after explicit author approval (and losslessly).
- Confirm zero real-world PII appears in any generated character profile.
- Confirm binary/rich-document files (`.docx`, `.pdf`, `.rtf`) are rejected cleanly with a plain-text request.
- Confirm Mode 1 interactive intake used calm batched turns (never dumping 19 raw questions at once) and preserved all 15 sliders across 3 categories on the 1–10 scale with clear band anchors.
- Confirm inferred scores or synthetic texture details are clearly tagged `(Provisional - confirm)` and any rules pulled from already-loaded workspace rule files are tagged `*(from workspace rules)*`.
- Confirm **Core Assumption** (and optional spoiler-free **Growth Direction** or `<<TBD>>`) is captured in plain English inside `CHARACTERS.md` without requiring JSON, conditional toggles stay within the Lean Clarification limit (at most 3–5 sliders), `D4` includes domain breadth, and `<<TBD: refine after drafting>>` is respected rather than inventing gimmicky quirks.
- Confirm any two-way `VOICE_BIBLE.md` sync (starter card or 1–2 targeted guardrail additions) was approval-gated and lossless.
- Confirm install paths resolve cleanly across Antigravity (`.agents/skills/fiction-character/`), Claude Code (`.claude/skills/fiction-character/`), and Codex (`.codex/skills/fiction-character/`).

## References

- [references/character-profile-template.md](references/character-profile-template.md) — Standardized 15-point profile template with `1–2 / 4–6 / 8–10` band anchors, 4 Written Texture prompts, Fine-Tip Pen guardrail, and Cast Contrast Matrix.
- [references/calibration-and-examples.md](references/calibration-and-examples.md) — Reference Calibration Matrix (`#01`–`#04`), sample texture blocks, remix recipes, and worked examples including a `VOICE_BIBLE.md` starter handoff.
