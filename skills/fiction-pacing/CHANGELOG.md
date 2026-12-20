# Changelog

All notable changes to `fiction-pacing` are documented in this file.

## [0.3.1] - 2026-12-20

### Added & Changed
- **Candid Craft (No Sycophancy) (`SKILL.md`):** Added always-on anti-sycophancy mechanics—earned `Working Well` praise only (no conversational deference), a one-shot pacing trade-off rule under author pushback while still honoring `Keep`, and required **`Resolved` / `Partially Resolved` / `Still Open`** labels in Verify-Only Re-Check Mode.
- **Learner-Friendly Clarity (`SKILL.md`):** Added a one-time **Pattern to watch** line per flag type plus a visually separated (`---` + italicized) scope/momentum footer stating what the pass did not judge, encouraging finishing the draft over revision-hell, and offering an optional *"anytime"* pre-check self-spot invitation.
- **Severity Gate & Heading Polish (`SKILL.md`):** Clarified `Medium` vs. `Low` in Step 5 (reserving `Medium` for multi-sentence drag, clear repeated-beat echoes, and concrete POV/spatial contradictions while keeping single-sentence phrasing or comedic-timing tweaks at `Low`), and replaced the em-dash in the Output Format heading template with `:` so dash-free workspace rules aren't tripped.

### Rejected / Not Implemented
- **Separate "Tough Editor / Stress-Test Mode":** Rejected in favor of always-on Candid Craft mechanics—extra mode switches add overhead for emerging writers and push LLMs to invent nitpicks against *No Grading on a Curve* (existing *"deep pass"* trigger already covers `Low`-severity polish when wanted).

## [0.3.0] - 2026-12-18

### Added & Changed
- **Short-Span Concept & Jargon Density (`SKILL.md`, `references/examples.md`):** Expanded Lens 3 to catch tight spans (1–3 short paragraphs or dialogue exchanges) stacking technical terms, measurements, hardware specs, or lore nouns, weighing both character needs and reader needs:
  - *Expert -> Expert ("Job vs. Spec Sheet"):* Flags full mechanism explanations when the reader only needs what job the system does, what broke, and one grounding detail, while protecting verified `VOICE_BIBLE.md` anchors in full.
  - *Expert -> Non-Expert & Tactical Jargon:* Clears legitimate briefings pitched to the listener and literal jargon used as a deliberate tactic (such as shutting down an intel-fishing probe), while flagging textbook drift with an intent check.
- **Unmotivated Introductions & `Defer` Action (`SKILL.md`):** Separated canon *accuracy* from scene *placement* in Rule 4 (adding `Defer` while still listing exact values under **Keep intact** with a *"Check intent"* note), added the **"Does It Earn This Scene?"** check to Lens 4, calibrated mid-sprint spec stacks to `Medium` in Step 5, and added Example 9 to `references/examples.md`.

## [0.2.2] - 2026-12-17

### Fixed
- **Mid-Chapter Dateline & Opening-Thought Handling (`scripts/scan_pacing.py`):** Replaced the start-of-file-only `is_leading_meta` check with scene-top tracking (`#` headings and `---` scene breaks) plus a pronoun/punctuation guard so mid-chapter italicized datelines (`*Docking Ring Seven — Three Hours Later*`) are not miscounted as narration paragraphs, while opening italicized internal thoughts (`*I knew it—they lied.*`) are preserved.

## [0.2.1] - 2026-12-16

### Changed
- **Zero-Baseline Rule & No-Replacement Pruning (`SKILL.md`):** Added the **Zero-Baseline Rule** to Lens 4 (flagging repeated remarks on established, unremarkable environmental constants unless they deviate or impede the character, while explicitly protecting first-arrival grounding and deliberate POV motifs) and **No-Replacement Pruning** to Core Rule 1 (suggesting plain deletion or plain physical reality when cutting an outdated metaphor/simile rather than inventing a rhythm-slot replacement).

## [0.2.0] - 2026-12-16

### Added & Changed
- **Optional Read-If-Present `story-state.json` Bridge (Zero Plus Dependency):** `scripts/scan_pacing.py` now auto-detects a valid `story-state.json` in up to 4 parent directories (`Detected Story State: <path> | none`), failing open silently if absent, malformed, or unrelated. `SKILL.md` passively reads detected state to protect active `internal_pushback`, `stance_shift`, and `author_kept` beats from compression—without ever requiring Plus skills, running external validators, or warning when stale.
- **Real-Time Weight vs. Summary Compression (`Expand to Real-Time`) & Within-Chapter Stakes Momentum:** Upgraded Lens 1 (catching high-stakes turning points rushed in two lines of summary alongside routine travel dragging in real time, adding Example 8 to `references/examples.md`) and Lens 6 (catching mid-chapter stakes deflation).
- **Permission to Fail, Dark-Fiction Craft Framing & Rule Provenance:** Added explicit Permission to Fail, neutral craft framing for dark/gritty scenes, and `*(from workspace rules)*` provenance tagging.

## [0.1.1] - 2026-12-12

### Changed
- **Protect Human Cadence via the Inner-Voice Test (`SKILL.md`, `references/examples.md`):** Added an explicit **inner-voice test** under Core Operating Rule 5 for conversational/weight words (`just`, `all just`, `anyway`, `still`, `again`, `even`)—cut if a word explains what the reader already understands or reassures them about the character or the writing; keep if it changes tone or pacing, weights a turn, or sounds like the POV character thinking in their head—plus replaced the `"just numbers on a ledger"` sample phrase in Lens 1 and added Example 7.
- **Anti-Nitpick Severity Gate & Verify-Only Re-Check Mode (`SKILL.md`):** Added Core Operating Rule 6 establishing that a clean pass (`0 flags`) is a valid outcome (no grading on a curve), suppressing `Low` taste-level flags by default unless the author asks for a deep/line-level polish pass, and adding a scoped **Verify-Only Re-Check Mode** (via read-only `git diff` or author-named passages) so follow-up checks verify edited spots without re-auditing the whole chapter.

## [0.1.0] - 2026-12-11

### Added
- Initial universal, project-agnostic release of `fiction-pacing`:
  - `SKILL.md` with read-only recommend-only rules, workspace/spoiler firewall respect, full surrounding context requirement, broadened **Protected Canon Constants, Measurements & Foreshadowing Plants** guardrail, six diagnostic craft lenses, structured audit output format, and a verification checklist.
  - `references/examples.md` with four dash-free fiction examples covering Double-Delivery Echoes (In-World Alert -> Narrator Translation, Dialogue -> Narrator Restatement) and Mode Swaps (Description -> Crisp Exposition, Exposition -> Concrete Perception).
  - `scripts/scan_pacing.py`, a zero-dependency read-only scanner for candidate echoes, long narration runs, oversized narration blocks, and stacked inventory sentences, with line numbers and `--json` output.
  - High / Medium / Low severity tags and a Triage Summary (counts plus compact table) at the top of every report.
  - A **Protected / Intentionally Kept** bucket for deliberate repetition, recaps, and motifs, plus a matching `Keep` example (Example 5).
  - `README.md`, `INSTALL.md` (Snyk-safe passive discovery-path reference), and `LICENSE` (MIT).
