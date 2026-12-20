# Changelog

All notable changes to `fiction-lint` are documented in this file.

## [0.9.1] - 2026-12-20

### Added & Changed
- **Candid Craft (No Sycophancy) (`SKILL.md`):** Added always-on anti-sycophancy mechanics—earned praise only (no conversational deference), a one-shot craft trade-off rule under author pushback while still honoring *"Keep as-is"*, and required **`Resolved` / `Partially Resolved` / `Still Open`** labels in Verify-Only Re-Check Mode.
- **Learner-Friendly Clarity (`SKILL.md`):** Added a one-time **Pattern to watch** line per flag type plus a visually separated (`---` + italicized) scope/momentum footer stating what the pass did not judge, encouraging finishing the draft over revision-hell, and offering an optional *"anytime"* pre-check self-spot invitation.

### Rejected / Not Implemented
- **Separate "Tough Editor / Stress-Test Mode":** Rejected in favor of always-on Candid Craft mechanics—extra mode switches add overhead for emerging writers and push LLMs to invent nitpicks against *No Grading on a Curve*.

## [0.9.0] - 2026-12-17

### Added
- **Candidate Tight-Window Local Echoes (`scripts/scan_prose.py`, `SKILL.md`):** Added a 25-word narration echo scanner outside quoted dialogue for non-stopword content words (`>= 4` chars) not already tracked by Distinctive or Workhorse lists, automatically excluding proper nouns (`Chen`, `Ganymede`) so adjacent-sentence echoes like `eyes` or `small` surface deterministically.

### Fixed & Changed
- **Heading & Dateline Exemption for `--no-em-dash` (`scripts/scan_prose.py`):** `detect_em_dashes()` now skips Markdown `#` headings and short standalone italicized scene-top dateline/location headers (`*Aboard Ark 04 — Ganymede*`) immediately after start-of-file, headings, or `---` scene breaks while still catching italicized interior-thought em-dashes.
- **Report-Hygiene Hardening (`SKILL.md`):** Clarified that editorial Section 4 AI tics (such as `"quiet [noun]"`—*"quiet reality"*, *"quiet weight"*) always take priority in **Hard Flags** even if *"quiet"* also hit a Workhorse Cluster, and explicitly banned ASCII `...` quote truncation alongside `[…]`.

## [0.8.1] - 2026-12-16

### Changed
- **No-Replacement Pruning (`SKILL.md`):** Added explicit guidance under *Grounded Fixes, Not Thesaurus Soup* so cutting an outdated metaphor, simile, or decorative comparison suggests plain deletion or stating the physical reality plainly rather than inventing a replacement comparison to fill the sentence's rhythm slot.

## [0.8.0] - 2026-12-16

### Added
- **Deterministic Line-Craft Metrics (`scripts/scan_prose.py`, `references/watchlist-core.md`, `SKILL.md`):** Folded three zero-token candidate metrics directly into `scan_prose.py` so line-level polish stays consolidated in one scanner:
  1. **Candidate Filter Constructions (outside dialogue):** Detects POV sensory/cognitive filter phrases (`she noticed`, `he could hear`, `she realized`, etc.) outside quoted speech.
  2. **Candidate `-ly` Dialogue Tags:** Detects speech-verb + `-ly` adverb attribution tags (`said quietly`, `snapped angrily`) adjacent to quoted dialogue while excluding non-adverb `-ly` words (`only`, `early`, `family`, `reply`, etc.).
  3. **Sentence-Length Cadence & Monotony Runs:** Computes sentence count, mean length, standard deviation (`stdev`), and flags 5+ consecutive monotone (tight `<= 3`-word spread) or 4+ consecutive staccato (`<= 5`-word) non-dialogue sentences.
- **Permission to Fail, Dark-Fiction Craft Framing & Rule Provenance (`SKILL.md`):** Added explicit Permission to Fail, neutral craft framing for dark/gritty prose, verbatim no-`[…]`-truncation reminder, and `*(from workspace rules)*` provenance tagging, while routing confirmed filter/`-ly`/cadence issues to **Dialogue & Structural Flags** and cleared intentional uses to **Protected / Intentionally Kept**.

### Fixed
- **Home-Directory Climb Guard (`scripts/scan_prose.py`):** Prevented `find_project_root()` from mistaking a user's global `~/.agents` home folder for the active project root when scanning standalone files outside a git repo, eliminating slow full-home-directory walks.

## [0.7.0] - 2026-12-13

### Added
- **Repeated `a single` & `a moment` Tracking (`references/watchlist-core.md`):** Added `a single / a lone / a solitary` and `a moment later / for a moment / a moment` to Section 1 (Distinctive Descriptors) so 1 earned use passes cleanly while 2+ occurrences anywhere in a chapter (sentence-opening or mid-sentence) are flagged.
- **Expanded Beat Cliché Matching (`references/watchlist-core.md`):** Widened Section 3's `a beat.` cliché entry to also catch `a (single/brief/short/long) beat`.
- **Opener Monotony Check (`references/watchlist-core.md`):** Added **Opener Monotony** to Section 6 (Pacing & Rhythm Snags) to flag 3+ consecutive paragraphs opening with an article + noun phrase and no character or verb up front.

### Changed
- **Protect Human Cadence via the Inner-Voice Test (`SKILL.md`, `references/watchlist-core.md`, `references/examples.md`):** Added an explicit **inner-voice test** for small conversational/weight words (`just`, `all just`, `anyway`, `still`, `again`, `even`): cut a word if it explains something the reader already understands or reassures them about the character or the writing; keep it if it changes the tone or pacing, weights a turn, or sounds like the POV character thinking in their head (plus Example 8).
- **No Grading on a Curve & Verify-Only Re-Checks (`SKILL.md`):** Added a Core Rule establishing that a clean pass (`0 flags`) is a valid outcome—preventing Section 6 editorial threshold drift on clean second passes—and scoping *"verify my fixes"* requests to edited passages and their immediate transitions.

## [0.6.0] - 2026-12-11

### Added
- **Binary / `.docx` Guardrail (`scripts/scan_prose.py`, `SKILL.md`):** Detects binary and Word/PDF documents before UTF-8 scanning, exiting cleanly with code `2` and a plain-English prompt to export or paste one `.md`/`.txt` chapter at a time (instead of throwing a `UnicodeDecodeError` traceback).
- **Large-File Warning (`scripts/scan_prose.py`, `SKILL.md`):** Prints a friendly warning when a file exceeds `6,000` publisher words so authors and agents audit one chapter at a time instead of brute-forcing a full novel in one pass.
- **Permission to Be Uncertain & Grouped Cleared Hits (`SKILL.md`):** Gives the editorial pass explicit permission to add a brief *"Check intent"* note on ambiguous voice/motif calls rather than asserting definite errors, and allows grouping similar cleared scanner hits in **Protected / Intentionally Kept** for cleaner reports.

## [0.5.1] - 2026-12-10

### Fixed
- **Security Audit Hygiene (`INSTALL.md`, `README.md`, `SKILL.md`, `references/preferred/README.md`):** Replaced shell `unzip` / `Expand-Archive` / directory-copy commands in `INSTALL.md` with a passive discovery-path reference table and explicit read-only guardrails on skill/config directories to resolve Snyk `W013` static doc warnings.

## [0.5.0] - 2026-12-10

### Added
- **Persistent Project Configuration (`.fiction-lint.json`) & `--init` (`scripts/scan_prose.py`, `SKILL.md`, `README.md`):** Optional project-level config saves permanent defaults for `genre`, `baseline`, `no_em_dash`, `cluster_window`, and `voice_guide` (with non-interactive `--init` / `--init --force`, guided 3-question chat setup, CLI override precedence, and crash-proof fallback on malformed JSON).
- **Complete Options & Chat Reference Table (`README.md`):** Documented every flag (`--init`, `--genre`, `--baseline`, `--no-em-dash`, `--cluster-window`, `--voice-guide`, `--json`) alongside plain-English chat examples.
- **`references/preferred/` & `references/optional/` Library Architecture:** Out-of-the-box runs load only `watchlist-core.md` plus packs placed in `references/preferred/`, while six full genre packs (`scifi`, `suspense`, `intrigue`, `fantasy`, `childrens`, `romance`) live in `references/optional/` and can be moved to `preferred/` or invoked on the fly with `--genre`.
- **`--baseline` CLI Flag (`scripts/scan_prose.py`):** Temporarily ignores `references/preferred/` to scan with `watchlist-core.md` only.
- **Incompatible Genre Guard & Compatibility Table (`scripts/scan_prose.py`, `README.md`):** Warns when conflicting age-band packs (e.g., `childrens` + `romance`/`suspense`/`intrigue`) are loaded together and documents core rule overrides in a compatibility table.
- **Full 5-Section Genre Packs:** Standardized all six genre packs to mirror `watchlist-core.md` (Sections 1, 3, 4, 5 Protections, and 6 Editorial Snags).
- **Genre Rewrite Examples (`references/examples.md`):** Added Political Intrigue (Example 6) and Suspense (Example 7) before/after fixes.

### Fixed
- **Core Watchlist Parser Bug (`references/watchlist-core.md`, `scripts/scan_prose.py`):** Changed `*(Caution / Style Preference: ...)*` on the `"bright"` bullet to `*(Note: ...)*` and widened the parser's parenthetical stripper to also recognize `Caution:` so editorial notes are never split into scan phrases.

### Changed
- **Terminology & Housekeeping (`SKILL.md`, `references/watchlist-core.md`, `references/optional/genre-scifi.md`):** Retired leftover `"crutch"` wording in favor of `Dialogue Shortcuts`, `Pacing & Rhythm Snags`, `Lazy Syntax Shortcuts`, and `Protected Motifs & Voice Anchors (Do Not Flag)`.
- **Flexible Descriptor Heading Parsing (`scripts/scan_prose.py`):** Matches any `## ` heading containing `descriptors` so custom genre packs parse cleanly.
- **README, Verify Script & License Polish (`README.md`, `scripts/verify.sh`, `LICENSE`):** Added a concise "lint trap" intro tagline, completed the `1 → 2 → 3 → 4` sample report excerpt, updated `verify.sh` for the `preferred/` + `optional/` layout, and added copyright attribution.

## [0.4.0] - 2026-12-10

### Added
- **Optional `--no-em-dash` Toggle (`scripts/scan_prose.py`, `SKILL.md`):** Opt-in strict mode that deterministically flags every em-dash (`—`) and double-hyphen dash (`--`) with exact line numbers and keeps all suggested fixes em-dash-free (off by default so authors who use em-dashes aren't penalized).
- **Em-Dash-Free Example Variant (`references/examples.md`):** Added a dash-free alternative alongside the standard grounded fix in Example 2.

## [0.3.0] - 2026-12-10

### Added
- **Automatic Voice & Style Guide Discovery (`scripts/scan_prose.py`):** Two-tier workspace discovery finds project voice/style/tone guides (or character/cast sheets as fallback) without requiring fixed filename prefixes, while pruning archive, inbox, manuscript, and spoiler/vault directories.
- **`--voice-guide` CLI flag:** Allows explicit override path(s) for custom character voice or style guides.

### Changed
- **Cross-model workflow hardening (`SKILL.md`):**
  - Made reading detected voice/style guides an explicit step before judging POV fragments or dialogue habits.
  - Moved genre-pack loading after reading the target draft so models reliably load matching `references/genre-*.md` files.
  - Tightened report bucket rules: neighbor chapters passed for cross-chapter echo checks are comparison-only, and literal/non-tic scanner hits are routed to *Protected / Intentionally Kept* rather than *Hard Flags*.

## [0.2.0] - 2026-12-10

### Added
- **Stray Export & AI Artifact Detection (`scripts/scan_prose.py`):** Deterministically flags leaked Markdown/Google-Docs backslash escapes (`\!`, `\|`, `\~`, `\_`, `\<`, `\>`), numeric bracket citations (`[12]`), and leftover template tags (`{{TAG: ...}}`) while preserving `<<...>>` author placeholders.
- **Redundant Sensory Doubles (`references/watchlist-core.md`):** Editorial check for redundant modifier pairs (*"soundless silence," "whispered softly," "empty void"*).
- Expanded deterministic phrase matching for standalone `a beat.`, `well-practiced`, and `long practice`.

### Changed
- Clarified `"bright"` on voices/sounds as a soft style-preference caution rather than a hard ban unless restricted by the project's house style guide.

## [0.1.0] - 2026-12-10

### Added
- Initial modular release of `fiction-lint`:
  - `SKILL.md` with report-only audit workflow and four-bucket output format.
  - `scripts/scan_prose.py` deterministic scanner for publisher-style word counts, distinctive descriptor repeats, cross-chapter echoes, lemma-grouped workhorse clusters, and cliché/AI-tic phrase matching.
  - `references/watchlist-core.md` covering universal descriptors, workhorse words, classic clichés, somatic/tech-metaphor anxiety tics, dialogue crutches, and structural/rhythm patterns (false agency, staccato fragmentation, staged punctuation, negative-listing "rhetorical striptease" with inline-reasoning fix guidance, self-answered questions, superficial `-ing` tack-ons, synonym cycling, and copula avoidance).
  - Optional genre packs: `genre-scifi.md`, `genre-suspense.md`, and `genre-intrigue.md`.
  - `references/examples.md` with grounded fiction Before/After transformations.
