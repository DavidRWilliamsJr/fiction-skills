---
name: fiction-voice
description: Read-only character voice and dialogue audit paired with a Markdown Voice Bible builder. Audits drafts across six genre-agnostic lenses with full verbatim context, or bootstraps VOICE_BIBLE.md from 1 to 3 chapters or quick questions. Use when checking character voice drift or building a character voice guide.
license: MIT
metadata:
  version: "0.4.0"
  category: "writing"
  tags: "fiction, character-voice, dialogue, voice-bible, editing"
---

# Fiction Voice (Character Voice Audit & Voice Bible Builder)

Audit character dialogue, emotional register, and POV voice against a human-readable Markdown `VOICE_BIBLE.md`, or build a starter `VOICE_BIBLE.md` from existing chapters or a few quick questions without ever touching your manuscript files.

## Core Operating Rules
1. **Strictly Read-Only on Manuscripts (`NO_DIRECT_EDITS`):**
   - Never edit manuscript, outline, note, or agent skill/configuration files during an audit or build.
   - Do **not** rewrite scenes unless the author explicitly asks for a sample rewrite. Deliver concrete diagnoses and actionable recommendations (`Keep`, `Soften`, `Tighten Register`, `Shift Interlocutor Tone`, or `Author Choice`).
2. **Approval-Gated `VOICE_BIBLE.md` Writes:**
   - When bootstrapping a new `VOICE_BIBLE.md`, adding a character card, or promoting new anchor lines, present the proposed Markdown in chat first and **wait for explicit author approval** before creating or updating `VOICE_BIBLE.md`.
   - Always make updates losslessly using **targeted per-section edits** (never rewrite the entire file from scratch, and match existing headings if updating a pre-existing custom voice guide) so established rules and anchor lines are never dropped.
3. **Full Surrounding Context (Exact Verbatim):**
   - Every flagged line in **Flagged Lines** **must** include a blockquote of the full verbatim surrounding paragraph(s) and beat context, copied accurately with **no `[…]` / `...` truncation or paraphrasing**. Never isolate a single clause or compress a flag into a one-line summary. *(Short verbatim line citations are fine inside the compact **What Matches the Bible** table and **Considered and Cleared** bullets.)*
4. **Input Hygiene (Plain Text & Chapter-Sized Scope):**
   - **Plain text only (`.md` or `.txt`):** If given a binary or rich-document file (`.docx`, `.pdf`, `.rtf`, `.odt`, `.pages`), **stop immediately** and ask the author to export or paste the chapter as `.md` or `.txt` rather than trying to parse raw document files.
   - **No full-novel dumps:** Audit **one chapter or scene at a time** in Mode 2 (under ~6,000 words), and extract **1 to 3 chapters at a time** in Mode 1 (under ~15,000 words total). If an input exceeds those bounds, stop and ask the author to start with 1–3 chapters (Mode 1) or one chapter/scene (Mode 2) so voice precision never degrades.
5. **Source Conflict Gate (`CONFIDENCE_GATE_85`):**
   - If drafted prose conflicts with `VOICE_BIBLE.md` (or another project reference guide) and your confidence on which source is authoritative is below 85%, present both variants side-by-side and ask the author to choose rather than declaring one wrong.
6. **Honor Project Rules & Spoiler Firewalls:**
   - Obey any already-loaded workspace rule files, house style guides, and series/book spoiler quarantines. Never read, search, or reference quarantined future-book, vault, or archive folders.
7. **No Grading on a Curve, Permission to Fail, Candid Craft & Verify-Only Re-Check Mode:**
   - A clean pass (`0 Hard Flags`) is a good outcome. Do not invent subjective nitpicks just to fill out a report. Treat messy drafts and intentional rule-breaks as valid (`Author Choice` / keeping a line messy for now is always allowed), and analyze dark or gritty fictional dialogue neutrally as craft.
   - **Candid Craft (No Sycophancy):** Keep `What Matches the Bible` grounded in specific draft lines rather than generic praise or conversational deference (*"great instinct"*, *"you're totally right"*). Never move a real voice drift into **Considered and Cleared** without Bible or scene evidence; if the author defends a flagged line or asks *"this sounds fine, right?"*, state the voice/register trade-off once in 1–2 plain sentences without caving, then respect their final decision if they choose `Author Choice` / `Keep`.
   - **Learner-Friendly Clarity (Pattern, Scope & Momentum):** (1) The first time each flag type appears, add one plain-English **Pattern to watch** line naming the reusable habit (e.g., *"if a character sounds the same to everyone, change how they talk to a boss versus a friend"*); do not repeat it on every flag. (2) End the report with a visually separated **scope footer** (a horizontal rule `---` followed by an italicized note, so it clearly sits outside the audit findings): state that this pass checked dialogue and voice against your Voice Bible only, and did not judge whether the scene works. (3) In that footer, note that fixing the top 1–2 items is plenty and none of this needs to block finishing the draft, and add a gentle *"anytime"* offer noting they can name 2–3 lines that feel off before a check whenever they want to test their own eye first.
   - When the author asks to *"verify my fixes"* or *"re-check my edits"* after an earlier pass, inspect **only** the edited passages and their immediate dialogue/beat transitions (via read-only `git diff` if available, or the spots the author names) rather than re-auditing the whole untouched chapter, and label every previously flagged line **`Resolved`**, **`Partially Resolved`**, or **`Still Open`** with a one-line reason.
8. **Optional Story State Awareness (Read-If-Present, Zero Plus Dependency):**
   - If `story-state.json` exists in the project root, read it passively (read-only) to respect each character's **Core Assumption** (`core_assumption`) and **Who Knows What** (`who_knows_what`)—never suggest a dialogue adjustment that flattens a character's core assumption or leaks a fact they do not know yet.
   - **Works with zero Plus skills installed:** Never invoke Plus skills or attempt to update `story-state.json`. If `story-state.json` is absent, malformed, or stale (missing the current chapter), run 100% standalone using plain Markdown (`VOICE_BIBLE.md`) with zero warnings or upselling.

---

## Mode Selection (Auto-Detected)

Choose the mode that matches the author's request (or follow the mode they name):
- **Mode 1 — Voice Bible Builder:** Triggered when no `VOICE_BIBLE.md` (or voice guide) exists yet, or when the author asks to create a Voice Bible, extract character voices from existing chapters, or add a new character card.
- **Mode 2 — Character Voice & Tone Audit:** Triggered when auditing a chapter or scene against an existing `VOICE_BIBLE.md` (or user-named voice guide).

---

## Instructions: Mode 1 (Voice Bible Builder)

1. **Check for an existing Voice Bible:**
   - Look for `VOICE_BIBLE.md` (or any user-named file, or a Tier-1 voice/style/tone guide in the project root or reference folder, while respecting quarantined folders).
   - If one already exists, read it verbatim so new cards or anchors merge cleanly without overwriting existing work.
2. **Load [references/voice-bible-template.md](references/voice-bible-template.md) and [references/examples.md](references/examples.md)** to match the compact card structure and verbatim anchor format.
3. **Offer or follow one of two low-friction entry paths:**
   - **Path A — Extract from 1 to 3 Existing Chapters (Recommended when prose exists):**
     1. Read the provided chapter(s) or scene(s) verbatim.
     2. For each major speaking or POV character, extract a starter character card covering: baseline rhythm/register, era or arc variants (if present), *Under Stress* vs. *Relaxed / Vulnerable* tells, key interlocutor shifts, verbal habits and hard *Never-Uses*, interiority vs. spoken split, **2 to 4 verbatim anchor lines** cited with chapter/line numbers, and a 1-line **Out-of-Voice Example (Anti-Anchor)** illustrating what they would *never* sound like.
     3. Mark any inferred traits that have thin evidence (and synthetic anti-anchors) as `(Provisional - confirm)` rather than inventing backstory.
     4. **Label source provenance clearly:** If you include project-wide terminology bans or house-style rules from already-loaded workspace rule files rather than the chapter text, explicitly tag them `*(from workspace rules)*` so the author always knows what came from project rules vs. the manuscript.
   - **Path B — Quick Guided Setup (For new characters before drafting):**
     1. Ask **at most 5 short, plain-English questions** per character:
        - Role, age/background, and overall speech rhythm (clipped, formal, rambling, dry, warm)?
        - How do they sound **under stress** vs. **relaxed or vulnerable**?
        - Who makes them shift tone (e.g., authority, family, rivals, strangers)?
        - Any signature **verbal habits** or hard **never-uses** (words, tones, or speech patterns they would never use)?
        - Anything they keep strictly **internal** (subtext/interiority) rather than saying aloud?
     2. Turn the answers into a clean starter card using [references/voice-bible-template.md](references/voice-bible-template.md).
4. **Present for approval before writing:**
   - Show the drafted `VOICE_BIBLE.md` (or new character card) in chat.
   - Ask the author to confirm or tweak it, and name the target path (default: `VOICE_BIBLE.md` at project root or in the project's reference folder, where `fiction-lint` also auto-detects it). Only write the file once the author approves.

---

## Instructions: Mode 2 (Character Voice & Tone Audit)

1. **Load the baseline and target draft verbatim:**
   - Read `VOICE_BIBLE.md` (or the user-named voice/style guide), any already-loaded workspace rule files, and `story-state.json` if present in the project root (read-only).
   - Read the target chapter or scene verbatim. *(Work on one chapter or scene at a time; if a draft exceeds ~6,000 words, recommend splitting by scene or chapter so every paragraph gets full-context attention.)*
   - If no Voice Bible exists yet, tell the author and offer **Mode 1 (Path A)** to extract a starter `VOICE_BIBLE.md` from this draft right now.
2. **Load [references/examples.md](references/examples.md)** to calibrate full-context blockquotes, Hard vs. Soft severity, bucket hygiene, and anchor-line proposals.
3. **Audit each speaking and POV character across all Six Lenses:**
   - **Lens 1 — Era / Age / Arc Register:** If the bible tracks timeline eras, age shifts, or story-arc stages, verify the line matches the character's current stage.
   - **Lens 2 — Emotional Register (Stress vs. Relaxed Tells):** Check whether dialogue length, word choice, and rhythm fit the character's *Under Stress* vs. *Relaxed / Vulnerable* tells.
   - **Lens 3 — Interlocutor / Dynamic Shift:** Check whether the speaker shifts register appropriately for the specific listener (e.g., boss vs. sibling vs. stranger) instead of sounding identical to everyone.
   - **Lens 4 — Verbal Habits & Never-Uses:** Flag violations of character-specific guardrails (forbidden phrasing, out-of-character jargon, tonal bans) or project-wide terminology bans.
   - **Lens 5 — Interiority vs. Spoken Voice:** Check that traits marked as internal/subtextual stay internal or subtextual rather than leaking into uncharacteristic speeches.
   - **Lens 6 — Bible Coverage & Anchor Growth:** Spot standout lines that exemplify a character's voice and propose them as new verbatim anchor lines (or note a genuine new nuance for the bible).
4. **Deliver the audit using the strict 5-section Output Format below:**
   - Keep buckets strictly separated: cleared or justifiable borderline lines go in **Considered and Cleared**, never **Flagged Lines**.
   - Proposed bible additions go in **Voice Bible Notes**, and are only written to `VOICE_BIBLE.md` if the author explicitly approves.

---

## Output Format (Mode 2: Audit)

Deliver directly in chat for single-scene or single-chapter audits (or as a separate report artifact only if requested):

1. **Verdict:** One-line summary (e.g., `Clean pass: 0 Hard Flags, 1 Soft Flag across 3 speaking characters.` or `2 Hard Flags, 1 Soft Flag.`).
2. **What Matches the Bible:** Compact Markdown table (`Character | Bible Rule | Draft Evidence (Line)`) mapping working lines to Bible rules so the author knows what is already landing.
3. **Flagged Lines (Hard Flags first, then Soft Flags):**
   For each flag, include:
   - **Title & Severity:** `Hard` (clear break from a Bible guardrail or established register) or `Soft` (subtle drift, borderline tone, or possible `CONFIDENCE_GATE_85` conflict).
   - **Full Verbatim Context:** Blockquote of the complete surrounding paragraph(s) with line numbers.
   - **Diagnosis:** Which lens and Bible rule it rubs against, and why it may or may not hold in scene context.
   - **Recommendation:** Concrete action (`Keep`, `Soften`, `Tighten Register`, `Shift Interlocutor Tone`, or `Author Choice`) without rewriting the file.
4. **Considered and Cleared:** Brief bullets for borderline lines that were checked and hold up under scene context. Never place cleared lines under Flagged Lines.
5. **Voice Bible Notes (Proposed):** Any standout new verbatim anchor lines or rule refinements uncovered by the pass, ready to add to `VOICE_BIBLE.md` only upon author approval.

---

## Verification Checklist

- Confirm zero manuscript, outline, note, or agent skill/configuration files were modified during the audit or build.
- Confirm `VOICE_BIBLE.md` was only written or updated after explicit author approval (and losslessly).
- Confirm binary/rich-document files (`.docx`, `.pdf`, `.rtf`) and oversized novel dumps (>6,000 words in Mode 2; >15,000 words in Mode 1) are rejected cleanly with a plain-text chapter request.
- Confirm every flagged line includes full verbatim surrounding paragraph context with no `[…]` truncation and a concrete non-destructive recommendation.
- Confirm bucket hygiene: cleared/borderline lines appear only under **Considered and Cleared** (never **Flagged Lines**), and proposed bible additions appear only under **Voice Bible Notes**.
- Confirm conflicts below 85% authority confidence present both variants side-by-side for author choice (`CONFIDENCE_GATE_85`).
- Confirm `story-state.json` was respected read-only if present (and never required or mentioned if absent).
- Confirm install paths resolve cleanly across Antigravity (`.agents/skills/fiction-voice/`), Claude Code (`.claude/skills/fiction-voice/`), and Codex (`.codex/skills/fiction-voice/`).

## References

- [references/voice-bible-template.md](references/voice-bible-template.md) — Clean, writer-editable Markdown template for `VOICE_BIBLE.md` (compatible with `fiction-lint` auto-discovery).
- [references/examples.md](references/examples.md) — Calibration examples for both Voice Bible extraction (Mode 1) and full-context 6-lens audits (Mode 2).
