# Changelog

All notable changes to `fiction-pacing` are documented in this file.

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
