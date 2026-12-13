---
name: fiction-pacing
description: Read-only pacing audit for fiction drafts. Runs a zero-dependency Python scanner plus an editorial pass to catch narrator echoes, info-dumps, and over- or under-described beats with line numbers and severity tags, protecting canon constants and deliberate craft without editing files. Use when auditing scenes for pacing, dryness, or detail depth.
license: MIT
metadata:
  version: "0.1.1"
  category: "writing"
  tags: "fiction, prose, pacing, editing"
---

# Fiction Pacing (Exposition vs. Description Audit)

Use this skill when an author wants to evaluate pacing, dryness, concept density, or detail depth in a fiction draft without enforcing arbitrary word-count cuts.

## Core Operating Rules
1. **Recommend-Only (`NO_DIRECT_EDITS`):**
   - Never edit manuscript, outline, reference, or agent skill/configuration files during this audit. Present findings in chat (or in a separate report artifact if requested).
   - Do **not** include rewritten prose samples by default. Provide concrete diagnosis and actionable recommendations (`Keep`, `Compress`, `Cut Echo`, `Swap to Summary`, `Swap to Sensory`, `Split Beats`, or `Anchor POV`), and offer sample rewrites **only upon request**.
2. **Honor Project Rules & Spoiler Firewalls:**
   - Obey any active workspace rules, house style guides, and series/book spoiler quarantines. Never read, search, or reference quarantined future-book, vault, or archive folders during a draft audit.
3. **Full Surrounding Context (Exact Verbatim):**
   - Every flagged passage in the audit report **must** include the full verbatim surrounding paragraph(s), copied accurately with **no `[…]` / `...` truncation or paraphrasing**. Never reduce passages to terse one-line summaries.
4. **Protected Canon Constants, Measurements & Foreshadowing Plants:**
   - Explicitly list every canon constant, measurement, date, count, timing offset, physical/hardware/magic state, and foreshadowing plant inside each flagged passage as **Protected** so no compression recommendation ever erodes continuity or story setup.

5. **Protect Deliberate Choices & Human Cadence (Permission to Be Uncertain):**
   - Never flag intentional craft as a defect. Route it to **Cleared / Kept on Purpose** (see Output Format).
   - **Protect human cadence with the inner-voice test:** Never strip colloquial rhythm or emotional-weight words (`just`, `all just`, `anyway`, `still` as in *"it's still"* / *"they still"*, `again`, `even`) under `Compress` (or in optional rewrites) merely for "cleaner" prose. **Cut** a word or clause if it explains something the reader already understands, or reassures them about the character or the writing; **keep** it if it changes the tone or the pacing, weights the beat before a turn, or sounds like the character thinking (*if you can hear the POV character saying it in their head, it's doing its job*).
   - When a line could plausibly be deliberate POV voice, irony, or motif rather than drag, do not assert it as a definite flaw. Route it to **Cleared / Kept on Purpose** (or, during an explicit deep-polish pass, flag it as `Low` with a one-line intent check in `Why it drags`, e.g., *"Check intent: if this is deliberate non-expert POV, keep it."*).
6. **No Grading on a Curve (Clean Pass Is Valid & Default Severity Gate):**
   - A clean pass (`0 flags`, or 1–2 real flags) is a good outcome. Never lower your threshold on a tight draft, invent extra nitpicks, or reverse deliberate `Keep` beats just to justify a report.
   - **Default Severity Gate:** Report **High** and clear **Medium** flags only. Suppress **Low** (taste-level polish) flags by default—include `Low` items only when the author explicitly asks for a *"deep"* or *"line-level polish"* pass.
   - **Verify-Only Re-Check Mode:** When the author asks to *"verify my fixes"* or *"re-check my edits"* after an earlier pass, inspect **only** the edited passages and their immediate transitions (via read-only `git diff` if available, or the specific spots the author names; ask which 1–3 spots changed if neither is clear). Confirm canon constants stayed intact and no new echo or spatial whiplash was introduced, then stop—never re-audit untouched sections unless the author explicitly asks for a fresh full-chapter audit.

## Instructions

1. **Run the deterministic scan first:**
   ```bash
   python <skill_dir>/scripts/scan_pacing.py <target_file> [--echo-window N] [--run-length N] [--min-run-words N] [--big-block N] [--json]
   ```
   *(For example, `.agents/skills/fiction-pacing/scripts/scan_pacing.py` in Antigravity/Codex or `.claude/skills/fiction-pacing/scripts/scan_pacing.py` in Claude Code.)* The scanner reports candidate echoes (dialogue or in-world text repeated in later narration), long narration runs, oversized narration blocks, and stacked inventory sentences. These are **candidates only**; confirm each by reading the passage. If the scanner rejects a binary/Word file (exit code `2`) or warns that the draft exceeds ~6,000 words, stop and ask the author to paste or export one chapter (`.md`/`.txt`) at a time instead of auditing a whole novel in one pass.
2. **Read the target draft** verbatim, plus any user-named voice/style guide or already-loaded workspace rule files (respecting any quarantined folders), before judging.
3. **Load [references/examples.md](references/examples.md)** to calibrate echo cuts, mode swaps, dash-free recommendations, and protected `Keep` cases.
4. **Judge each candidate and scan miss** against the six lenses below. The scanner cannot see mode swaps, spatial whiplash, or suspense pacing, so apply those lenses by reading.
5. **Assign severity** to every flag (applying the Default Severity Gate):
   - **High:** stalls the scene or deflates tension (echo during a crisis, pre-action info-dump, mystery solved too early, POV-camera contradiction).
   - **Medium:** clear, noticeable dryness or drag that visibly slows the scene.
   - **Low:** taste-level polish *(suppressed by default; include only when the author explicitly asks for a "deep" or "line-level polish" pass)*.
6. **Deliver the report** using the Output Format below.

---

## Diagnostic Framework: Choosing Exposition vs. Description

Evaluate passages against six practical craft lenses rather than raw word count:

### 1. Mode Selection (When Exposition Beats Description, and Vice Versa)
- **Use Crisp Exposition when:**
  - Conveying scale, schedule pressure, institutional rules, travel logistics, or off-screen system architecture (e.g., fleet mass, launch windows, guild treaties, supply deadlines, magic-system limits) where staging a full physical camera description would take 3× the words for half the clarity.
  - Bridging routine transitions so the scene reaches human friction faster.
- **Use Concrete Description / Perception when:**
  - Anchoring a physical hazard, spatial geometry, physical mechanics, or an emotional beat where abstract narrator summary ("it was devastating", "the losses were staggering") feels dry or distant.
  - One sharp sensory detail (an acoustic note, a cracked wax seal, frost on a sleeve) can carry both factual reality and character state at once.

### 2. The Double-Delivery / Echo Trap (Primary Cause of "Dryness")
Flag any spot where the text delivers the **same information twice** across different modes:
- **In-World Text / Alert -> Narrator Translation:** Showing a console alert, letter, ledger line, or sign and immediately explaining in narrator prose what those exact words just said.
- **Dialogue -> Narrator Restating the Point:** A character delivers a crisp technical, tactical, or emotional line, and the next paragraph summarizes its meaning or repeats its numbers in narrator voice.
- **Repeated Realizations Across Beats:** A character reaches the exact same analytical or emotional conclusion in two separate paragraphs (e.g., mid-crisis and post-crisis) instead of letting the crisis hold the gut-punch and the aftermath hold the reflection.
- **Exception (POV Uptake -> Execution):** When a character mentally recalls an order, announcement, or phrase as a live self-instruction or callback in a later beat, that is character action rather than a redundant echo. Route it to **Cleared / Kept on Purpose**.

### 3. Tempo vs. Detail Density
- **Pre-Action Info-Dumps ("Encyclopedia Paragraphs"):** Flag multi-paragraph worldbuilding, lore, or mechanics lectures that freeze a scene before a character acts. Unless crisp summary is intentionally bridging a routine transition (§1), weave rules into active friction, when a system is failing, contested, or constraining an immediate choice.
- **Setup / Lull:** Description can establish atmosphere and plants, but stacking 3+ passive room, landscape, or instrument inventories in a row stalls forward motion. Interleave human action or trim flat narrator editorializing ("looked fragile, though he knew it was not"). *Do not mistake layperson or unreliable POV rationalization in free indirect discourse (a character guessing outside their expertise) for narrator editorializing; keep voice-driven misjudgments in **Cleared / Kept on Purpose**, and only flag closing generalizations that step outside POV voice into narrator moralizing.*
- **Active Crisis:** Strip narrator essays and negative framing ("it was not like X; without Y there was no Z"). Limit description to what the POV character perceives or acts on in the next second; keep technical or tactical exposition inside clipped dialogue or direct sensory/instrument reads.
- **Aftermath:** Give emotional dialogue room to breathe. Avoid crowding quiet lines with clinical status recaps the reader already saw.

### 4. Detail Calibration (Over-Described vs. Under-Described)
- **Over-Described:** Explaining mechanics the dialogue already names, lingering on secondary geometry that never pays off, or repeating sensory adjectives (`soundless` + `absolute silence`).
- **Under-Described / Spatial Whiplash:** Switching visual anchors mid-beat (e.g., window -> desk ledger -> window without transition), POV-camera contradictions (e.g., a blinded or obstructed vantage point still narrating clear visual action), or missing a physical beat/divider across a major time jump.

### 5. Double-Duty Check
- Passages that simultaneously advance worldbuilding **and** character psychology or tension earn their length (`Keep`). Flag what makes them work so the author preserves those anchors while trimming nearby echoes.

### 6. Suspense & Diagnostic Pacing (Anomalies, Mysteries & Tension)
- **Solving the Mystery Too Early:** Flag beats where characters deduce the exact exotic or hidden cause of an anomaly from a single clean clue or reading. Require diagnostic friction, ruling out mundane failures (human error, misread instruments, weather, mechanical or procedural faults) first.
- **Over-Explaining the Scare:** Flag passages that strip tension by immediately defining an unknown threat with a neat textbook label instead of letting observations clip at their limits or return contradictory evidence.

---

## Output Format

Keep the report **scannable and plain-English** (short sentences, minimal craft jargon, no dense walls of nested bullets). Present focused audits in chat, or write long chapter audits as a report artifact, with four clean sections:

0. **Summary:** One line of counts by severity plus **one plain-English takeaway sentence** (`2 flags: 0 High, 2 Medium (Low notes suppressed by default). Pacing is tight overall; the two real wins are trimming the L23 alert translation and the L128 aftermath echo.` — or `0 flags: Clean pass. Pacing is tight and canon plants are pulling their weight; no changes needed.`), followed by a compact table (`Lines | Severity | Problem (plain English) | Fix`) when flags exist.
1. **Working Well (`Keep`):** 2–4 one-line bullets noting passages that already pull double duty so the author knows what *not* to touch.
2. **Flags (Ordered by Line Number):** For each flag, use a clean, flat block:
   - Heading: `### L43 & L61 — [High] Short plain-English title`
   - **Passage:** Full exact verbatim paragraph(s) as a blockquote (per the Full Surrounding Context rule—no `[…]` truncation). When comparing two non-adjacent passages (like an early setup and a later echo), put each in its own separate blockquote with a blank line between them so they don't blur into a wall of text.
   - **Why it drags:** 1–2 short, plain-English sentences explaining the pacing or echo issue.
   - **Fix (`Action`):** 1 concrete sentence (`Cut Echo`, `Compress`, `Split Beats`, `Swap to Summary`, `Swap to Sensory`, or `Anchor POV`) — **no** rewritten prose unless the author asks.
   - **Keep intact:** One compact line listing every protected number, fact, state, and foreshadowing plant in that passage.
3. **Cleared / Kept on Purpose:** One short line per scanner hit or apparent echo that is deliberate craft (emphasis, recap after a time jump, motif, voice) and why it stays; group similar cleared scanner hits together when there are many.

*(For **Verify-Only Re-Check Mode**, replace the four sections above with a short **Verify Pass (Edited Passages Only)** summary: status line, one bullet per edited passage confirming canon constants and transitions, and a one-line scope note stating untouched sections were not re-audited.)*

---

## Verification Checklist

- Confirm `scan_pacing.py` exited with code `0` and its candidates were each confirmed, downgraded, or moved to **Cleared / Kept on Purpose** after reading.
- Confirm every flag carries a severity and the Summary counts match the flags.
- Confirm zero manuscript, outline, reference, or agent skill/configuration files were modified during the audit (strictly read-only).
- Confirm every flagged passage includes exact verbatim surrounding context with no `[…]` truncation (no terse one-line summaries).
- Confirm every protected canon constant, measurement, state, and foreshadowing plant inside flagged passages is explicitly listed before recommending any cut or compression.
- Confirm no unsolicited prose rewrites were included unless explicitly requested by the author.
- Confirm install paths resolve cleanly across Antigravity (`.agents/skills/fiction-pacing/`), Claude Code (`.claude/skills/fiction-pacing/`), and Codex (`.codex/skills/fiction-pacing/`).

## References

- [scripts/scan_pacing.py](scripts/scan_pacing.py) — Zero-dependency, read-only scanner for candidate echoes, narration runs, oversized blocks, and inventory stacks.
- [references/examples.md](references/examples.md) — Dash-free fiction examples demonstrating Double-Delivery Echoes, Mode Swaps, and a protected `Keep` case.
