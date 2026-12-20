---
name: fiction-pacing
description: Read-only pacing audit for fiction drafts. Runs a zero-dependency Python scanner plus an editorial pass to catch narrator echoes, info-dumps, and over- or under-described beats with line numbers and severity tags, protecting canon constants and deliberate craft without editing files. Use when auditing scenes for pacing, dryness, or detail depth.
license: MIT
metadata:
  version: "0.3.1"
  category: "writing"
  tags: "fiction, prose, pacing, editing"
---

# Fiction Pacing (Exposition vs. Description Audit)

Use this skill when an author wants to evaluate pacing, dryness, concept density, or detail depth in a fiction draft without enforcing arbitrary word-count cuts.

## Core Operating Rules
1. **Recommend-Only (`NO_DIRECT_EDITS`):**
   - Never edit manuscript, outline, reference, or agent skill/configuration files during this audit. Present findings in chat (or in a separate report artifact if requested).
   - Do **not** include rewritten prose samples by default. Provide concrete diagnosis and actionable recommendations (`Keep`, `Compress`, `Defer`, `Cut Echo`, `Swap to Summary`, `Expand to Real-Time`, `Swap to Sensory`, `Split Beats`, or `Anchor POV`), and offer sample rewrites **only upon request**.
   - **No-Replacement Pruning:** When recommending deletion of an outdated metaphor, simile, or decorative comparison (e.g., after a context or state change), suggest plain deletion or stating the physical reality plainly—never invent a replacement comparison just to fill the sentence's rhythm slot.
2. **Honor Project Rules, Provenance & Spoiler Firewalls:**
   - Obey any active workspace rules, house style guides, and series/book spoiler quarantines. Never read, search, or reference quarantined future-book, vault, or archive folders during a draft audit.
   - If you apply a pacing or style constraint pulled from already-loaded workspace rule files rather than the draft itself, explicitly tag it `*(from workspace rules)*`.
3. **Full Surrounding Context (Exact Verbatim):**
   - Every flagged passage in the audit report **must** include the full verbatim surrounding paragraph(s), copied accurately with **no `[…]` / `...` truncation or paraphrasing**. Never reduce passages to terse one-line summaries.
4. **Protected Canon Constants, Measurements & Foreshadowing Plants:**
   - Explicitly list every canon constant, measurement, date, count, timing offset, physical/hardware/magic state, and foreshadowing plant inside each flagged passage as **Protected** so no compression recommendation ever silently alters or erodes continuity.
   - **Accuracy vs. placement:** Protecting a fact means never changing its value or erasing it silently—it does **not** mean every spec or measurement must appear in *this* scene. When an unmotivated spec isn't doing scene work yet, you may recommend `Defer` (move to a later scene where it matters) while still listing the exact fact under **Keep intact** with a one-line *"Check intent: keep if this is a deliberate plant for later."*

5. **Protect Deliberate Choices & Human Cadence (Permission to Be Uncertain):**
   - Never flag intentional craft as a defect. Route it to **Cleared / Kept on Purpose** (see Output Format).
   - **Protect human cadence with the inner-voice test:** Never strip colloquial rhythm or emotional-weight words (`just`, `all just`, `anyway`, `still` as in *"it's still"* / *"they still"*, `again`, `even`) under `Compress` (or in optional rewrites) merely for "cleaner" prose. **Cut** a word or clause if it explains something the reader already understands, or reassures them about the character or the writing; **keep** it if it changes the tone or the pacing, weights the beat before a turn, or sounds like the character thinking (*if you can hear the POV character saying it in their head, it's doing its job*).
   - When a line could plausibly be deliberate POV voice, irony, or motif rather than drag, do not assert it as a definite flaw. Route it to **Cleared / Kept on Purpose** (or, during an explicit deep-polish pass, flag it as `Low` with a one-line intent check in `Why it drags`, e.g., *"Check intent: if this is deliberate non-expert POV, keep it."*).
6. **No Grading on a Curve, Permission to Fail & Dark-Fiction Craft Framing:**
   - A clean pass (`0 flags`, or 1–2 real flags) is a good outcome. Never lower your threshold on a tight draft, invent extra nitpicks, or reverse deliberate `Keep` beats just to justify a report. Messy first drafts and intentional rule-breaks are valid (`Keep` / leaving a beat rough for now is always allowed), and dark, violent, or gritty scenes are analyzed strictly as pacing craft with zero moral commentary.
   - **Candid Craft (No Sycophancy):** Keep `Working Well (Keep)` earned and tied to specific lines doing real double-duty work—skip generic flattery or conversational deference (*"great instinct"*, *"you're totally right"*). Never downgrade or drop a confirmed pacing snag just to be agreeable: if the author defends a flagged passage or asks *"this works fine, right?"*, state the pacing trade-off once in 1–2 plain sentences without caving, then respect their final decision if they still choose `Keep`.
   - **Learner-Friendly Clarity (Pattern, Scope & Momentum):** (1) The first time each flag type appears, add one plain-English **Pattern to watch** line naming the reusable habit (e.g., *"when dialogue or an on-screen message already says it, the narration doesn't need to say it again"*); do not repeat it on every flag. (2) End the report with a visually separated **scope footer** (a horizontal rule `---` followed by an italicized note, so it clearly sits outside the audit findings): state that this pass checked echoes, info-dumps, and detail depth, and did not judge whether the story is compelling. (3) In that footer, note that fixing the top 1–2 items is plenty and none of this needs to block finishing the draft, and add a gentle *"anytime"* offer noting they can name 2–3 spots they suspect before a check whenever they want to test their own eye first.
   - **Default Severity Gate:** Report **High** and clear **Medium** flags only. Suppress **Low** (taste-level polish) flags by default—include `Low` items only when the author explicitly asks for a *"deep"* or *"line-level polish"* pass.
   - **Verify-Only Re-Check Mode:** When the author asks to *"verify my fixes"* or *"re-check my edits"* after an earlier pass, inspect **only** the edited passages and their immediate transitions (via read-only `git diff` if available, or the specific spots the author names; ask which 1–3 spots changed if neither is clear). Label every previously flagged item **`Resolved`**, **`Partially Resolved`**, or **`Still Open`** with a one-line reason—never wave a partial fix through—confirm canon constants stayed intact and no new echo or spatial whiplash was introduced, then stop. Never re-audit untouched sections unless the author explicitly asks for a fresh full-chapter audit.
7. **Optional Story State Awareness (Read-If-Present, Zero Plus Dependency):**
   - If Step 1 prints a `Detected Story State:` path (or `story-state.json` exists in the project), read it passively (read-only) to protect scenes carrying active **Internal Pushback** (`internal_pushback.active: true`), a real **Stance Shift** (`stance_shift.shift` other than `"none"`), or `author_kept: true` from `Compress` or `Swap to Summary`, and use any recorded `stakes` as quiet background context.
   - **Works with zero Plus skills installed:** Treat `story-state.json` strictly as best-effort read-only context. Never try to invoke Plus skills, run external validators, or edit/update `story-state.json`. If `story-state.json` is absent, malformed, or stale (missing the current chapter), fall back silently to judging from the draft text alone—with zero warnings, errors, or upselling.

## Instructions

1. **Run the deterministic scan first:**
   ```bash
   python <skill_dir>/scripts/scan_pacing.py <target_file> [--echo-window N] [--run-length N] [--min-run-words N] [--big-block N] [--json]
   ```
   *(For example, `.agents/skills/fiction-pacing/scripts/scan_pacing.py` in Antigravity/Codex or `.claude/skills/fiction-pacing/scripts/scan_pacing.py` in Claude Code.)* The scanner reports candidate echoes (dialogue or in-world text repeated in later narration), long narration runs, oversized narration blocks, and stacked inventory sentences. These are **candidates only**; confirm each by reading the passage. If the scanner rejects a binary/Word file (exit code `2`) or warns that the draft exceeds ~6,000 words, stop and ask the author to paste or export one chapter (`.md`/`.txt`) at a time instead of auditing a whole novel in one pass.
2. **Read the target draft and any detected context** verbatim: check the `Detected Story State:` line printed by Step 1 (reading `story-state.json` passively if listed, ignoring silently if `none` or missing this chapter), plus any user-named voice/style guide or already-loaded workspace rule files (respecting quarantined folders), before judging.
3. **Load [references/examples.md](references/examples.md)** to calibrate echo cuts, mode swaps, dash-free recommendations, and protected `Keep` cases.
4. **Judge each candidate and scan miss** against the six lenses below. The scanner cannot see mode swaps, spatial whiplash, or suspense pacing, so apply those lenses by reading.
5. **Assign severity** to every flag (applying the Default Severity Gate):
   - **High:** stalls the scene or deflates tension (echo during a crisis, pre-action info-dump, mystery solved too early, POV-camera contradiction).
   - **Medium:** clear, noticeable dryness or drag that visibly slows the scene (multi-sentence drag, clear repeated-beat echoes, concrete POV/spatial contradictions, unmotivated spec/measurement stacks inside an active or sprint beat, and short-span jargon pileups).
   - **Low:** single-sentence phrasing, comedic-timing polish, or taste-level tweaks *(suppressed by default; include only when the author explicitly asks for a "deep" or "line-level polish" pass)*.
6. **Deliver the report** using the Output Format below.

---

## Diagnostic Framework: Choosing Exposition vs. Description

Evaluate passages against six practical craft lenses rather than raw word count:

### 1. Mode Selection & Real-Time Weight (Summary vs. Scene)
- **Use Crisp Exposition / Summary (`Swap to Summary`) when:**
  - Conveying scale, schedule pressure, institutional rules, travel logistics, or off-screen system architecture (e.g., fleet mass, launch windows, guild treaties, supply deadlines, magic-system limits) where staging a full physical camera description would take 3× the words for half the clarity.
  - Compressing routine checklists, corridor walks, or zero-pushback transitions so the scene reaches human friction faster.
- **Use Concrete Real-Time Scene (`Expand to Real-Time` / `Swap to Sensory`) when:**
  - A high-stakes confrontation, active internal pushback, or genuine character stance shift gets rushed through in two lines of dry narrator summary instead of playing out on the page. *(Never recommend `Compress` or `Swap to Summary` on a beat where a character's stance shifts or `story-state.json` marks active `internal_pushback` / `author_kept: true`.)*
  - Anchoring a physical hazard, spatial geometry, physical mechanics, or an emotional beat where abstract narrator summary ("it was devastating", "the losses were staggering") feels dry or distant, and one sharp sensory detail can carry factual reality and character state at once.

### 2. The Double-Delivery / Echo Trap (Primary Cause of "Dryness")
Flag any spot where the text delivers the **same information twice** across different modes:
- **In-World Text / Alert -> Narrator Translation:** Showing a console alert, letter, ledger line, or sign and immediately explaining in narrator prose what those exact words just said.
- **Dialogue -> Narrator Restating the Point:** A character delivers a crisp technical, tactical, or emotional line, and the next paragraph summarizes its meaning or repeats its numbers in narrator voice.
- **Repeated Realizations Across Beats:** A character reaches the exact same analytical or emotional conclusion in two separate paragraphs (e.g., mid-crisis and post-crisis) instead of letting the crisis hold the gut-punch and the aftermath hold the reflection.
- **Exception (POV Uptake -> Execution):** When a character mentally recalls an order, announcement, or phrase as a live self-instruction or callback in a later beat, that is character action rather than a redundant echo. Route it to **Cleared / Kept on Purpose**.

### 3. Tempo vs. Detail Density
- **Pre-Action Info-Dumps ("Encyclopedia Paragraphs"):** Flag multi-paragraph worldbuilding, lore, or mechanics lectures that freeze a scene before a character acts. Unless crisp summary is intentionally bridging a routine transition (§1), weave rules into active friction, when a system is failing, contested, or constraining an immediate choice.
- **Short-Span Concept & Jargon Density (Narration & Dialogue):** Flag tight spans (1–3 short paragraphs or a dialogue exchange) that stack multiple technical terms, measurements, hardware specs, or lore nouns, even when each paragraph is brief or spoken aloud. Weigh **both character needs and reader needs**:
  - *Expert -> Expert ("Job vs. Spec Sheet"):* Two specialists who already understand a system do not need the full mechanism explained, and the reader rarely needs an engineering or magic spec sheet—only **(a)** what job the system does, **(b)** that something broke or needs fixing, and **(c)** one concrete grounding detail for texture or voice. Flag full mechanism walkthroughs (`Compress` / `Defer`). **Protect verified `VOICE_BIBLE.md` anchors in full:** never recommend cutting or rewriting inside a verified anchor; target surrounding non-anchor lines first, and at most add a one-line *"Check intent"* note if the author ever wants to lighten an anchor themselves.
  - *Expert -> Non-Expert & Tactical Jargon:* When a listener genuinely needs a briefing, or a speaker uses tuned jargon as a deliberate tactic (answering a probing question literally to shut down intel-fishing, stalling, or flexing authority), route it to **Cleared / Kept on Purpose**. Flag a real briefing only when it drifts past both listener and reader needs into a textbook manual—keep the teaching beat and suggest `Compress` or `Swap to Summary` with a *"Check intent"* note.
- **Setup / Lull:** Description can establish atmosphere and plants, but stacking 3+ passive room, landscape, or instrument inventories in a row stalls forward motion. Interleave human action or trim flat narrator editorializing ("looked fragile, though he knew it was not"). *Do not mistake layperson or unreliable POV rationalization in free indirect discourse (a character guessing outside their expertise) for narrator editorializing; keep voice-driven misjudgments in **Cleared / Kept on Purpose**, and only flag closing generalizations that step outside POV voice into narrator moralizing.*
- **Active Crisis:** Strip narrator essays and negative framing ("it was not like X; without Y there was no Z"). Limit description to what the POV character perceives or acts on in the next second; keep technical or tactical exposition inside clipped dialogue or direct sensory/instrument reads.
- **Aftermath:** Give emotional dialogue room to breathe. Avoid crowding quiet lines with clinical status recaps the reader already saw.

### 4. Detail Calibration (Over-Described vs. Under-Described)
- **Over-Described & Zero-Baseline Rule:** Explaining mechanics the dialogue already names, lingering on secondary geometry that never pays off, repeating sensory adjectives (`soundless` + `absolute silence`), or repeatedly remarking on established environmental baselines (normal gravity, ordinary walking, ambient hum, room temperature, clean recycled air) once they are normal for the setting and neither deviate nor impede the character. *(Apply with judgment: protect first-arrival setting grounding, deliberate atmosphere, and intentional POV motifs in **Cleared / Kept on Purpose**.)*
- **Unmotivated Introductions ("Does It Earn This Scene?"):** Flag technical terms, measurements, or worldbuilding specs that appear only to put them on the board when they do not **(1)** change a decision or action, **(2)** create active friction or hazard, **(3)** reveal character or voice, or **(4)** serve as an intentional foreshadowing plant. Recommend `Defer` or `Compress`, keeping the exact value listed under **Keep intact** with a *"Check intent"* note.
- **Under-Described / Spatial Whiplash:** Switching visual anchors mid-beat (e.g., window -> desk ledger -> window without transition), POV-camera contradictions (e.g., a blinded or obstructed vantage point still narrating clear visual action), or missing a physical beat/divider across a major time jump.

### 5. Double-Duty Check
- Passages that simultaneously advance worldbuilding **and** character psychology or tension earn their length (`Keep`). Flag what makes them work so the author preserves those anchors while trimming nearby echoes.

### 6. Suspense, Diagnostic Pacing & Within-Chapter Stakes Momentum
- **Solving the Mystery Too Early:** Flag beats where characters deduce the exact exotic or hidden cause of an anomaly from a single clean clue or reading. Require diagnostic friction, ruling out mundane failures (human error, misread instruments, weather, mechanical or procedural faults) first.
- **Over-Explaining the Scare:** Flag passages that strip tension by immediately defining an unknown threat with a neat textbook label instead of letting observations clip at their limits or return contradictory evidence.
- **Mid-Chapter Stakes Deflation:** Flag beats inside the chapter where active pressure resets cleanly to zero without fallout, cost, or a complicating consequence (passively respecting prior `stakes` in `story-state.json` when present, while keeping `fiction-pacing` scoped to one chapter at a time).

---

## Output Format

Keep the report **scannable and plain-English** (short sentences, minimal craft jargon, no dense walls of nested bullets). Present focused audits in chat, or write long chapter audits as a report artifact, with four clean sections:

0. **Summary:** One line of counts by severity plus **one plain-English takeaway sentence** (`2 flags: 0 High, 2 Medium (Low notes suppressed by default). Pacing is tight overall; the two real wins are trimming the L23 alert translation and the L128 aftermath echo.` — or `0 flags: Clean pass. Pacing is tight and canon plants are pulling their weight; no changes needed.`), followed by a compact table (`Lines | Severity | Problem (plain English) | Fix`) when flags exist.
1. **Working Well (`Keep`):** 2–4 one-line bullets noting passages that already pull double duty so the author knows what *not* to touch.
2. **Flags (Ordered by Line Number):** For each flag, use a clean, flat block:
   - Heading: `### L43 & L61: [High] Short plain-English title`
   - **Passage:** Full exact verbatim paragraph(s) as a blockquote (per the Full Surrounding Context rule—no `[…]` truncation). When comparing two non-adjacent passages (like an early setup and a later echo), put each in its own separate blockquote with a blank line between them so they don't blur into a wall of text.
   - **Why it drags:** 1–2 short, plain-English sentences explaining the pacing or echo issue.
   - **Fix (`Action`):** 1 concrete sentence (`Cut Echo`, `Compress`, `Defer`, `Split Beats`, `Swap to Summary`, `Expand to Real-Time`, `Swap to Sensory`, or `Anchor POV`) — **no** rewritten prose unless the author asks.
   - **Keep intact:** One compact line listing every protected number, fact, state, and foreshadowing plant in that passage.
3. **Cleared / Kept on Purpose:** One short line per scanner hit or apparent echo that is deliberate craft (emphasis, recap after a time jump, motif, voice) and why it stays; group similar cleared scanner hits together when there are many.

*(For **Verify-Only Re-Check Mode**, replace the four sections above with a short **Verify Pass (Edited Passages Only)** summary: status line, one bullet per previously flagged passage explicitly labeled **`Resolved`**, **`Partially Resolved`**, or **`Still Open`** with a one-line reason plus confirmation of canon constants and transitions, and a one-line scope note stating untouched sections were not re-audited.)*

---

## Verification Checklist

- Confirm `scan_pacing.py` exited with code `0` and its candidates were each confirmed, downgraded, or moved to **Cleared / Kept on Purpose** after reading.
- Confirm every flag carries a severity and the Summary counts match the flags.
- Confirm zero manuscript, outline, reference, or agent skill/configuration files were modified during the audit (strictly read-only).
- Confirm every flagged passage includes exact verbatim surrounding context with no `[…]` truncation (no terse one-line summaries).
- Confirm every protected canon constant, measurement, state, and foreshadowing plant inside flagged passages is explicitly listed before recommending any cut or compression.
- Confirm no unsolicited prose rewrites were included unless explicitly requested by the author.
- Confirm `story-state.json` (when detected) was treated strictly as best-effort read-only context—protecting pushback/stance-shift/`author_kept` beats without ever invoking Plus skills, attempting JSON writes, or warning when stale or absent.
- Confirm install paths resolve cleanly across Antigravity (`.agents/skills/fiction-pacing/`), Claude Code (`.claude/skills/fiction-pacing/`), and Codex (`.codex/skills/fiction-pacing/`).

## References

- [scripts/scan_pacing.py](scripts/scan_pacing.py) — Zero-dependency, read-only scanner for candidate echoes, narration runs, oversized blocks, and inventory stacks.
- [references/examples.md](references/examples.md) — Dash-free fiction examples demonstrating Double-Delivery Echoes, Mode Swaps, and a protected `Keep` case.
