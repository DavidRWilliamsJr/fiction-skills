# Changelog

## 0.4.0 - 2026-12-20
- **Candid Craft (No Sycophancy) (`SKILL.md`):** Added always-on anti-sycophancy mechanics—grounded `What Matches the Bible` praise only (no conversational deference), evidence-only clearing into **Considered and Cleared**, a one-shot voice/register trade-off rule under author pushback while honoring `Author Choice` / `Keep`, and required **`Resolved` / `Partially Resolved` / `Still Open`** labels in Verify-Only Re-Check Mode.
- **Learner-Friendly Clarity (`SKILL.md`):** Added a one-time **Pattern to watch** line per flag type plus a visually separated (`---` + italicized) scope/momentum footer stating what the pass did not judge, encouraging finishing the draft over revision-hell, and offering an optional *"anytime"* pre-check self-spot invitation.
- **Full-Context Scope Clarification (`SKILL.md`):** Clarified under Core Rule 3 that strict zero-truncation full-paragraph blockquotes apply to **Flagged Lines**, while brief verbatim citations are fine inside the compact **What Matches the Bible** table and **Considered and Cleared** bullets.
- **Rejected — Separate "Tough Editor / Stress-Test Mode":** Rejected in favor of always-on Candid Craft mechanics to avoid extra mode overhead and prevent models from inventing subjective nitpicks.

## 0.2.0 - 2026-12-15
- Added optional read-if-present `story-state.json` awareness in Mode 2 so dialogue suggestions respect each character's **Core Assumption** (`core_assumption`) and **Who Knows What** (`who_knows_what`) without ever requiring JSON for standalone Free users.
- Added explicit **Permission to Fail** and neutral fiction-analysis framing alongside the existing No Grading on a Curve rule.

## 0.1.0
- Initial release of `fiction-voice`.
- Added **Mode 1 (Voice Bible Builder)** with two entry paths: extracting a starter `VOICE_BIBLE.md` (with verbatim anchor lines) from 1 to 3 existing chapters, or spinning up a character card via 5 short guided questions.
- Added **Mode 2 (Character Voice & Tone Audit)** covering six genre-agnostic lenses (Era/Age Register, Emotional Register, Interlocutor Shifts, Verbal Habits & Never-Uses, Interiority vs. Spoken Voice, and Bible Coverage / Anchor Growth) with full verbatim surrounding paragraph context, an 85% source-conflict gate, and approval-gated `VOICE_BIBLE.md` updates.
- Added input hygiene guardrails (plain text `.md`/`.txt` only, no `.docx`/`.pdf` parsing, ~6,000-word single-chapter cap for Mode 2, ~15,000-word / 1–3 chapter cap for Mode 1), no `[…]` blockquote truncation, and Verify-Only Re-Check Mode.
- Included writer-editable `VOICE_BIBLE.md` template (`references/voice-bible-template.md`, auto-detected by `fiction-lint`) with source-provenance tags (`*(from workspace rules)*`) and one-line `Out-of-Voice Example (Anti-Anchor)` guardrails, plus dash-free calibration examples (`references/examples.md`).
