---
name: fiction-lint
description: Read-only prose linter for fiction drafts. Runs a zero-dependency Python scanner + editorial pass to catch word clusters, cross-chapter echoes, clichés, and AI tics with exact line numbers, protecting character voice and never editing your files. Use when auditing chapters or scenes for prose polish.
license: MIT
metadata:
  version: "0.7.0"
  category: "writing"
  tags: "fiction, prose, editing, lint"
---

# Fiction Lint

Audit fiction drafts for repetitive descriptors, workhorse-word clusters, clichés, dialogue shortcuts, structural snags, and AI prose tics, combining deterministic script counts with voice-aware editorial judgment.

## Core Rules
- **Report-Only:** Never edit manuscript, outline, reference, or agent skill/configuration files during this audit. Present findings in chat (or in a separate report artifact if requested). *(Only write `<project_root>/.fiction-lint.json` when the author explicitly asks to set up, configure, or reset `fiction-lint` defaults.)*
- **Honor Project Rules & Voice (Permission to Be Uncertain):** Obey any active workspace rules (such as spoiler/folder quarantines or house style guides) and protect deliberate character voice, dialect, and POV motifs. When a hit could plausibly be intentional voice, irony, or motif rather than a mistake, do not assert it as a definite error; include a brief *"Check intent"* note or route it to **Protected / Intentionally Kept**.
- **Grounded Fixes, Not Thesaurus Soup (Protect Human Cadence):** Prefer **cutting**, **folding into physical action/sensory detail**, or **rephrasing plainly**—never swap in purple prose or obscure synonyms. Before flagging or cutting small conversational words (`just`, `all just`, `anyway`, `still` as in *"it's still"* / *"they still"*, `again`, `even`), apply the **inner-voice test**: **cut** a word or phrase if it explains something the reader already understands, or reassures them about the character or the writing; **keep** it if it changes the tone or the pacing, weights the beat before a turn, or sounds like the character thinking (*if you can hear the POV character saying it in their head, it's doing its job*). Only flag such words when one echoes distractingly inside the same sentence or tight paragraph, and preserve them when crafting fixes.
- **No Grading on a Curve (Clean Pass Is Valid):** A clean pass (`0 flags`) is a good outcome. Once deterministic scanner hits are cleared, do not lower your editorial bar in Section 6 to hunt for subjective taste nitpicks just to fill out a report. When asked to *"verify my fixes"* after an earlier pass, check only the edited passages (via read-only `git diff` if available, or the spots the author names) and their immediate transitions rather than re-auditing the whole chapter.

## Optional Setup / Reset Mode
If the author asks to **set up**, **configure**, or **reset** `fiction-lint`: ask 3 brief plain-English questions—(1) primary genre(s) from `references/optional/`, (2) flag all em-dashes (`no_em_dash`: yes/no), and (3) custom `cluster_window` (default `160`; `80` for children's) or `voice_guide` path—then run `python <skill_dir>/scripts/scan_prose.py --init --force ...` (or write `.fiction-lint.json` directly). Never interrupt a normal lint request with a setup wizard; if `Config Loaded: none` appears on a normal run, simply add a one-line footer tip noting they can say *"set up `fiction-lint`"* anytime to save project defaults.

## Instructions

1. **Run the deterministic scan first:**
   Execute [scripts/scan_prose.py](scripts/scan_prose.py) from this skill's directory on the target file (plus optional adjacent chapters for cross-chapter echo checks):
   ```bash
   python <skill_dir>/scripts/scan_prose.py <target_file> [neighbor_files...]
   ```
   *(For example, `.agents/skills/fiction-lint/scripts/scan_prose.py` in Antigravity/Codex or `.claude/skills/fiction-lint/scripts/scan_prose.py` in Claude Code. The scanner automatically loads `<project_root>/.fiction-lint.json` if present. Optional CLI overrides: `--baseline` to ignore `references/preferred/` and scan `watchlist-core.md` only, `--genre scifi,suspense` to select specific packs, `--cluster-window <N>` to adjust workhorse word distance (default `160`), `--voice-guide <path>` for a custom character/style guide, `--no-em-dash` to flag every em-dash and keep suggested fixes dash-free, or `--init [--force]` to create/reset `.fiction-lint.json`. Neighbor chapters passed for cross-chapter echo detection are **comparison-only**—do not mix neighbor-only single-chapter hits into the target chapter's flags. If the scanner rejects a binary/Word file with exit code `2` or warns that a draft exceeds ~6,000 words, stop and ask the author to paste or export one chapter as `.md` or `.txt` rather than auditing a full novel in one pass.)*
2. **Read the target draft and any detected voice/style guide:**
   - Read the target draft verbatim.
   - Check the `Detected Voice / Style Guides:` line printed by Step 1 (as well as any user-named guide or already-loaded workspace rule files, respecting any quarantined folders). **If a guide is listed, read the entries for the scene's POV and speaking characters before judging fragments, cadence, or repeated phrases.** If `none`, infer character voice baseline from the chapter text itself.
3. **Load the core watchlist AND active genre packs:**
   - Read [references/watchlist-core.md](references/watchlist-core.md).
   - Read **every** active genre pack listed on the `Watchlists Loaded:` line from Step 1 (from `references/preferred/` or explicitly selected via `--genre` from `references/optional/`). Honor any Section 5 genre protections/overrides—and if `scan_prose.py` prints a `Genre Compatibility Warning`, note it to the author. Do not load inactive packs from `references/optional/` unless the author requested them.
4. **Synthesize and judge in context:**
   Combine exact script hits (counts, line numbers, publisher-style word spacing) with a careful read of the passage to catch context-dependent clichés, structural AI tics, and local word echoes. Consult [references/examples.md](references/examples.md) when crafting grounded fixes.
5. **Deliver a structured report (with strict bucket hygiene):**
   Group findings for the **target** chapter(s) into four concise sections:
   - **Hard Flags:** Confirmed issues only—distinctive descriptors repeated 2+ times (or echoing an adjacent chapter), clichés, confirmed AI phrase tics, and stray export/AI artifacts (`\!`, `\|`, `[12]`). **Never** list cleared/literal scanner hits or neighbor-chapter-only hits under `Hard Flags`.
   - **Cluster Flags:** Workhorse words (`looked`, `held`/`hold`, `steady`, etc.) bunched closely together—with line numbers, prose-word distance, and grounded fix options (plus any notable non-watchlist local echoes).
   - **Dialogue & Structural Flags:** Context-dependent Section 6 patterns (accidental echoing, false agency, rhetorical striptease, superficial `-ing` tack-ons, synonym cycling, visual-only description)—with line numbers and a grounded fix option.
   - **Protected / Intentionally Kept:** Scanner hits cleared as literal/non-tic usage (e.g., literal verbs) alongside repeated motifs, POV fragments, or verbal habits protected by the voice guide or deliberate craft (group similar cleared hits together when there are many).

## Verification Checklist

- Confirm `scan_prose.py` exited with code `0` and reported publisher word count, cluster hits, phrase matches, and `Detected Voice / Style Guides`.
- Confirm zero manuscript, outline, or reference files were modified during the audit (strictly report-only).
- Confirm cleared/literal scanner hits appear under **Protected / Intentionally Kept** (never **Hard Flags**) and neighbor chapters remain comparison-only.
- Confirm install and script paths resolve cleanly across Antigravity (`.agents/skills/fiction-lint/`), Claude Code (`.claude/skills/fiction-lint/`), and Codex (`.codex/skills/fiction-lint/`).

## References

- [references/watchlist-core.md](references/watchlist-core.md) — Universal fiction watchlist (distinctive descriptors, workhorse words, classic clichés, general & somatic AI tics, dialogue shortcuts, and pacing/rhythm snags).
- [references/preferred/](references/preferred/README.md) — Always-on genre packs directory (empty by default; use `.fiction-lint.json` or `--genre` to select genres at runtime).
- [references/optional/](references/optional/) — Genre pack library (`genre-scifi.md`, `genre-suspense.md`, `genre-intrigue.md`, `genre-fantasy.md`, `genre-childrens.md`, `genre-romance.md`)—loaded when selected via `.fiction-lint.json` or `--genre`.
- [references/examples.md](references/examples.md) — Before/after fiction examples demonstrating grounded, voice-preserving fixes.
