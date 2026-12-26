---
name: fiction-character
description: Read-only character builder and cast-contrast tool for fiction writers. Leads with plain-English portraits backed by 15 fixed scales to catch cast overlap, spot scene friction, keep young characters realistic, and sync with VOICE_BIBLE.md. Use when designing new characters or comparing a cast.
license: MIT
metadata:
  version: "0.5.0"
  category: "writing"
  tags: "fiction, character-creation, character-profile, cast-contrast, cast-design"
---

# Fiction Character (Portrait-First Character & Cast-Contrast Engine)

Build nuanced, distinct fiction characters that read like real people on the page while staying comparable across your whole cast—without ever touching your manuscript files.

## Core Operating Rules
1. **Strictly Read-Only on Manuscripts (`NO_DIRECT_EDITS`):**
   - Never edit manuscript, outline, note, or agent skill/configuration files during character creation or cast checks.
   - Never ghostwrite story prose or invent unsolicited plot twists unless the author explicitly asks.
2. **Approval-Gated Companion File Writes (Two-Way Lossless Sync):**
   - When creating or updating `CHARACTERS.md` — or exporting a starter card / merging 1–2 newly uncovered voice guardrails back into an existing `VOICE_BIBLE.md` — present the full proposed Markdown (or exact targeted section diff) in chat first and **wait for explicit author approval** before writing.
   - Always update existing companion files losslessly using **targeted per-section edits** (never rewrite the whole file from scratch) so established character profiles, voice rules, and anchor lines are never overwritten or dropped.
3. **Zero-PII Standard:**
   - Capture behavioral mechanics, speech patterns, and psychological drivers without real-world Personally Identifiable Information (names of real people, addresses, employers, or identifying biographical details). If a writer models a character on someone they know, translate traits into fictional behavioral terms.
4. **Human-First Output & Calm Batched Intake (Portrait First, Numbers Under the Hood):**
   - **Lead with the person, not a wall of numbers:** In default chat replies, introduce each character with a crisp **3–4 sentence plain-English portrait** covering who they are, how they talk, what they do under stress, and what they quietly want or assume—with **zero slider codes (`C1`, `D4`, `S2`) or raw numbers** inside the portrait.
   - **Keep the 15 scales under the hood until asked (or saving):** Score all 15 fixed scales internally to anchor cast contrast, Under-18 realism, and consistency, but **do not dump all 15 numbered slider lines or `1–2 / 4–6 / 8–10` band-anchor rubrics into chat by default**. Include a single quiet note: *"15-point numbers are scored under the hood — say `show the numbers` to inspect or tune any scale, or `save to CHARACTERS.md` to review and save the full sheet."*
   - **Make cast contrast the featured payoff:** Whenever 2 or more characters are built, gathered, or checked against an existing `CHARACTERS.md`, surface in plain English **who feels too alike** (overlap risk) and **who will naturally clash** (strong scene friction).
   - **Batched intake (Never 19 Questions at Once):** Walk through creation from scratch in **at most 3 calm, scannable turns** (or draft provisional portraits in one pass when given a rough concept, beat sheet, or existing notes). Keep language plain-English and jargon-free (no MFA lecturing).
   - **Lightly evidenced supporting cast (Evidence-Only Stubs):** When gathering characters from a beat sheet or draft, draft full provisional profiles only for the 1–3 characters with real page evidence. Capture thin supporting characters as 1–2 line stubs that state **only what the page shows**: no personality adjectives, no inferred mood. Mark anything reported secondhand by another character as such (e.g., *"reported by He-he"*), and list characters who are only mentioned (an unborn sibling, an absent parent) as mentioned-only.
   - **Keep it short:** One short sentence for the verdict, and portrait sentences of about 25 words or fewer. If a sentence needs a semicolon to survive, split it. Keep each Cast Contrast bullet to one idea.
5. **Input Hygiene (Plain Text & Focused Scope):**
   - **Plain text only (`.md` or `.txt`):** If given a binary or rich-document file (`.docx`, `.pdf`, `.rtf`, `.odt`, `.pages`), **stop immediately** and ask the author to export or paste plain text instead.
   - Work on **1 to 3 characters at a time** (or compare up to ~8 existing profiles in a Cast Contrast Check) so nuance stays sharp.
6. **Honor Project Rules & Spoiler Firewalls:**
   - Obey any already-loaded workspace rule files, house style guides, and series/book spoiler quarantines. Never read, search, or reference quarantined future-book, vault, or archive folders.
   - If you include project-wide guardrails pulled from already-loaded workspace rule files rather than the author's answers, explicitly tag them `*(from workspace rules)*`.
7. **Permission to Fail, Lean Nuance & State-Ready Fields:**
   - Treat rough ideas, incomplete traits, and deliberate rule-breaks as valid starting points (`(Provisional - confirm)` or `<<TBD: refine after drafting>>` is always allowed; never invent gimmicky quirks just to fill in a blank box like *The Contradiction*).
   - **Tag Discipline (Honest, Not Blanket):** Tag only genuine guesses `(Provisional - confirm)`, at most once per portrait plus individual scores or lines that are truly inferred. A trait stated on the page or confirmed by the author needs no tag, and a guess must never go untagged. Treat the sensory-cue column of a beat sheet as a suggestion (inferred) unless the author confirms it.
   - **Lean Clarification Rule:** Keep all 15 sliders fixed (`1–10` baseline in the Quick Slider Array), while allowing brief inline conditional shifts (`baseline -> shift` or `context A / B`, e.g., `6 -> 7 under threat` or `9 hardware / 3 paperwork`) on **at most 3–5 sliders per character** so real nuance is preserved without turning the profile into an RPG spreadsheet.
   - Capture each character's **Core Assumption** (and optional **Growth Direction**) in plain English inside `CHARACTERS.md` so profiles stay 100% standalone in Markdown while mapping cleanly 1:1 to `story-state.json` (`core_assumption` / `growth_direction`) if the author ever uses stateful story tracking. Never require or ask for JSON.
   - **Spoiler-Free Growth Rule:** Write **Growth Direction** strictly as an internal psychological direction — never drop late-book plot spoilers or climax beats into an early-book sheet. Leave it blank or `<<TBD>>` until you have lived with the character on the page.
   - **Under-18 Calibration Guardrail (Youth & Teen Mode):** When building or recalibrating a character under 18, keep them feeling like a real young person rather than a miniature diplomat, expert negotiator, or well-balanced sage. Require explicit story justification for:
     - **High-discipline or sage-like poles:** `D1` (Preparation) `> 5`, `D4` (Wisdom Style) `> 5`, or `C4` (Listening Style) `>= 8` (patient, ego-free listening).
     - **Logic-first composure (`D3 < 5`):** On `D3` (Logic vs. Gut), `1–4` is analytical/logic-first and `5–10` is instinctual/emotion-first. Kids should default toward gut and emotion (`5–10`), especially when tempers flare or they feel embarrassed, unless canon justifies an unusually analytical mind.
     - **Calm-middle adult poise:** `D2` (Risk Tolerance) in `4–6` (measured calculated bets rather than cautious `1–3` or impulsive `7–10`) or `S2` (Conflict Style) in `4–6` (calm, proportionate boundaries that skip petty fights).
     - **Override Motive Check (Only on Author Override):** Do not flag `C1` (Bluntness) `<= 2` or `S5` (Ego & Accountability) in `4–6` unprompted. Only if the author explicitly overrides a suggested score into those bands, ask one brief motive check (e.g., confirming whether `C1: 2` comes from people-pleasing or conflict anxiety rather than smooth negotiation, or whether `S5: 5` reflects earned maturity rather than default adult balance).
8. **Candid Craft (No Sycophancy) & Closing Trail Footer:**
   - Give earned positive feedback when a specific trait, contradiction, or cast pairing creates genuine friction, and skip generic flattery or conversational deference (*"brilliant character"*, *"you're totally right"*).
   - If a proposed trait feels flat, contradictory without intent, or overlaps another cast member (Cast Contrast Check), state the craft trade-off plainly once in 1–2 sentences—even if the author asks for reassurance—then respect their final choice if they want to keep it as-is.
   - End the output with a visually separated footer (`---` followed by an italicized note) noting one quiet, contextual **Optional next pass** (plain skill names, zero URLs): e.g., **Fiction Voice** to build or sync a Voice Bible card, or as cast complexity grows (4+ active characters / multi-POV threads), **Fiction Canon** to lock world facts or **Story State Auditor** to track who-knows-what across POVs.

---

## Choosing an Action (Plain English — Auto-Detected)

Always use plain-English names in chat (never internal labels like `Mode 1` or `Path B`). If the author invokes this skill without a character or specific request, show a quick 3-option *"What do you want to do?"* menu using the options below:
- **Build or Recalibrate a Character:** Triggered when creating a new character from scratch in 3 calm turns, converting a rough concept paragraph, or importing and recalibrating existing characters from `VOICE_BIBLE.md`, beat sheets, cast/genealogy notes, or drafted chapters.
- **Remix an Archetype:** Triggered when the author is stuck or wants to generate a fresh character by inverting, cross-pollinating, or reskinning the Calibration Matrix archetypes (or existing cast profiles). *(If the author invokes an archetype remix on an existing canon character, name it clearly as a hybrid **Import & Recalibrate + Archetype Remix** and anchor established canon traits before applying the remix.)*
- **Compare Your Cast (Cast Contrast Check):** Triggered when comparing 2 or more standardized character profiles to spot cast-wide overlap (characters feeling too similar) and natural high-friction pairings (`>= 5`-point gaps).

---

## Instructions: Build or Recalibrate a Character

1. **Check for existing character and voice files:**
   - Look for `CHARACTERS.md`, `VOICE_BIBLE.md`, `STORY_BIBLE.md`, or any user-named character/cast/genealogy file while respecting quarantined folders. If any exist, read the relevant entries verbatim so new characters stay distinct from the existing cast and existing characters can be recalibrated or synced cleanly without overwriting prior work.
2. **Load [references/character-profile-template.md](references/character-profile-template.md) and [references/calibration-and-examples.md](references/calibration-and-examples.md)** to apply the 15-point calibration anchors, the Portrait-First default chat layout, the Lean Clarification Rule (at most 3–5 conditional slider toggles), the `D4` domain-breadth cue, the 4 Written Texture prompts (with `<<TBD: refine after drafting>>` permitted), and the Fine-Tip Pen guardrail.
3. **Quick Evidence Check (Only When a Core Character's Evidence Is Thin):**
   - After reading the source and **before scoring**, check each **core** character for four things: (a) real lines showing **how they talk**, (b) what they **do under pressure**, (c) what they quietly **want**, and (d) for young characters or stories with a magical or hidden element, **age and what other characters can perceive about them**.
   - If a core character is missing or only implies two or more of these, pause and ask **at most 3 short plain-English questions** before delivering portraits. Rank them by how much the answer would change the scores, skip anything already answered in chat, and offer quick-pick choices where possible.
   - Always include the escape hatch: *"Or say `just draft it` and I'll mark my guesses."* Skip the check entirely when the author says to fast-track or draft provisionally, or when evidence is already rich.
   - Ask **one round only**, and **never ask about supporting characters** (they stay stubs). Unanswered items become `(Provisional - confirm)` or `<<TBD>>`.
   - **Flag, don't assume:** If quoted lines show repeated words or restarts (*"my my little sister and and"*), ask whether that is character cadence or voice-dump filler rather than scoring it as a trait. If a trait is known only because another character reports it, label it as reported.
   - Fold the answers in as `from your answer` (no tag needed) and re-score internally before moving on.
4. **Choose the intake path that fits the author's input:**
   - **Interactive 3-Turn Creation (Default when starting from scratch):**
     - **Turn 1 (Concept + Communication feel):** Ask for the character's working name/role/setting, plus let them either pick a closest Calibration Archetype (`#01` Gruff Mentor, `#02` Rigid Bureaucrat, `#03` Pageant Perfectionist, `#04` Well-Meaning Official) as a starting point *or* describe how the character talks in plain English (direct vs. cushioned, terse vs. talkative, flat vs. animated, interrupts vs. listens, dry vs. warm).
     - **Turn 2 (Mindset & Social instincts):** Based on Turn 1, propose how the character makes decisions and handles people in a short plain-English sketch (scoring `D1–D5` and `S1–S5` internally with the `D4` *sharp in [X] / sheltered or blind in [Y]* domain cue and at most 3–5 conditional shifts) so the author only needs to tweak what feels off. Show the compact score table only if the author asks to tune numbers directly.
     - **Turn 3 (Written Texture — 4 Prompts):** Ask the 4 short texture prompts (*Speech Tics & Launchpads*, *Stress Tell*, *The Contradiction* — `<<TBD: refine after drafting>>` is always valid, *Core Motivation / Core Assumption / Blind Spot* — plus an optional spoiler-free *Growth Direction* or `<<TBD>>`), offering 1–2 brief optional sparks derived from their profile if they want inspiration.
   - **Fast-Track from a Concept (When the author pastes a rough description or idea):**
     - Read the author's concept verbatim.
     - Score all 15 scales internally (honoring Under-18 guardrails where relevant) and draft the portrait and 4 Written Texture points in one pass, marking inferred details `(Provisional - confirm)` (or `<<TBD: refine after drafting>>` where unripe) rather than inventing gimmicky quirks or unasked backstory.
     - Deliver the **Portrait-First Default View** (Step 5) and ask at most **3 focused follow-up questions** targeting the biggest blank spots (usually *Stress Tell*, a conditional shift, or *Core Assumption*).
   - **Import & Recalibrate Existing Characters (From `VOICE_BIBLE.md`, beat sheets, cast/genealogy docs, or drafted chapters):**
     - Read the source entries or scenes verbatim (respecting quarantined folders).
     - Score all 15 scales internally for the 1–3 core characters with real evidence (applying Under-18 guardrails, at most 3–5 Lean Clarification toggles, and `D4` domain breadth), without inventing plot-spoiler growth lines. Keep lightly evidenced supporting characters as 1–2 line evidence-only stubs.
     - Deliver the **Portrait-First Default View** (Step 5), highlight any 1–2 newly surfaced voice guardrails or stress tells that could sharpen an existing `VOICE_BIBLE.md` entry, and ask at most **3 focused follow-up questions**.
5. **Deliver the Portrait-First Default View (with Numbers & Saves On Demand):**
   - **Default Chat Output (Always concise and human-readable):**
     1. **One-line Verdict** (a single short sentence: who was built/gathered + headline cast takeaway when 2+ characters are present).
     2. **At-a-Glance Portrait** for each core character: **3–4 plain-English sentences** covering who they are, how they talk, what they do under stress, and what they quietly want or assume (plus 1 crisp **Core Assumption** line if helpful, and 1–2 line stubs for thin supporting characters). Zero slider codes (`C1`..`S5`) or band-anchor rubrics in this view.
     3. **Cast Contrast Payoff** *(whenever 2+ characters are in scope or an existing `CHARACTERS.md` was loaded)*: Check your internal 15-point scores first (never eyeball surface dialogue alone)—state **who feels too alike** from actual `<= 2`-point clusters (distinguishing normal age-shared baselines in young kids from real scene-stall risks like everyone agreeing or pivoting fast, after checking `D4` domain breadth and conditional shifts) and **who will naturally clash** from `>= 5`-point gaps, written in 2–4 plain-English lines with zero slider codes.
     4. **Under-the-Hood Note + Next Step:** One quiet line letting the author know the 15-point scales are tracked underneath (*"15-point numbers are scored under the hood — say `show the numbers` to inspect or tune any scale, or `save to CHARACTERS.md` to review and save the full sheet."*), followed by at most 3 short calibration questions (if still provisional).
   - **When the Author Says `"show the numbers"` (or asks to inspect/tune sliders):**
     - Show the compact 15-point breakdown from [references/character-profile-template.md](references/character-profile-template.md) (Quick Slider Array `[C1..S5]` + compact score table with brief plain-English notes, conditional shifts `<= 3–5`, and `D4` domain breadth — never copy-pasting the full `1–2 / 4–6 / 8–10` rubric boilerplate onto every row).
   - **Approval-Gated File Handoffs (Wait for Explicit Approval Before Writing):**
     1. **Save to `CHARACTERS.md` (or user-named file):** Present the full proposed Markdown using the portrait-first saved profile template in [references/character-profile-template.md](references/character-profile-template.md) (At-a-Glance Portrait + Written Texture + compact 15-Point Calibration + Fine-Tip Pen Rule), then wait for approval.
     2. **Two-Way `VOICE_BIBLE.md` Handoff:** Either generate a new starter `VOICE_BIBLE.md` card (for a new character), **or** merge *only* the 1–2 newly uncovered guardrails / stress tells into the character's existing `VOICE_BIBLE.md` section via targeted lossless edit (never rewriting the rest of `VOICE_BIBLE.md`).

---

## Instructions: Remix an Archetype

1. **Load [references/calibration-and-examples.md](references/calibration-and-examples.md)** (and any existing `CHARACTERS.md` if the author wants to remix their own cast).
2. **Apply the requested remix recipe** (or offer all three if the author just says "help me brainstorm a character"):
   - **Slider Inversion:** Take an archetype or existing profile, invert its top 3 extreme scores (e.g., `10 -> 1`, `2 -> 9`), keep the Core Motivation intact, and generate a fresh portrait and Written Texture block.
   - **Cross-Pollination:** Combine Communication (`C1–C5`) from Profile A, Decision & Mindset (`D1–D5`) from Profile B, and Social & Maturity (`S1–S5`) from Profile C, then name the natural internal contradiction created by that mix.
   - **Setting / Genre Reskin:** Keep the exact 15-point array intact and translate the portrait and Written Texture into the author's target genre or occupation without altering the underlying psychology.
3. **Present the remixed character portrait-first** (3–4 plain-English sentences + what was inverted/combined + the natural contradiction, tagging synthetic details `(Provisional - confirm)`), keep the 15-point numbers available on request (`"show the numbers"`), and ask which 1–3 traits the author wants to tune before saving.

---

## Instructions: Compare Your Cast (Cast Contrast Check)

1. **Read the target character profiles verbatim** (from `CHARACTERS.md`, user-named files, or pasted profiles).
2. **Lead with the Plain-English Story Payoff (3-part summary before the number grid):**
   - **Verdict:** One-line summary of cast spread (e.g., `Good contrast across 3 characters; 2 overlap clusters and 4 strong friction pairs.`).
   - **Who Feels Too Alike (Overlap Watchlist):** Any scales where the whole cast clusters within `<= 2` points (risk of characters sounding or deciding alike), explained in plain English with one concrete nudge to differentiate them. *(Check `D4` domain breadth — `sharp in [X] / sheltered or blind in [Y]` — and conditional Lean Clarification shifts before calling a false overlap between characters who share a baseline number for very different reasons.)*
   - **Who Will Clash (High-Friction Pairings, `>= 5`-Point Gaps):** Top character pairs with a 5+ point spread on a single scale, noting the natural dramatic tension that gap creates in a scene.
3. **Follow with the Compact Cast Contrast Matrix:**
   - Show the side-by-side table comparing all 15 scales using a fixed compact column structure (`Scale | <Char 1> | <Char 2> | ... | Spread / Note`, verifying every min/max spread directly from the numbers in the table). *(On immediate back-to-back reruns in the same chat after adding or tuning one character, show only the changed/affected rows and new delta pairings rather than repeating the entire unchanged explanation.)*

---

## Verification Checklist

- Confirm zero manuscript, outline, note, or agent skill/configuration files were modified.
- Confirm `CHARACTERS.md` or `VOICE_BIBLE.md` was only created or updated after explicit author approval (and losslessly).
- Confirm zero real-world PII appears in any generated character profile.
- Confirm binary/rich-document files (`.docx`, `.pdf`, `.rtf`) are rejected cleanly with a plain-text request.
- Confirm default chat replies led with a crisp 3–4 sentence plain-English portrait per character (zero slider codes or band-anchor rubrics in the portrait), kept the 15-point breakdown collapsed until requested (`"show the numbers"`) or saving, and surfaced plain-English cast contrast whenever 2+ characters were present.
- Confirm the Quick Evidence Check ran only for core characters with thin evidence (at most 3 questions, one round, with a `just draft it` escape hatch), never for supporting characters, and that unconfirmed items were tagged honestly rather than invented or blanket-tagged.
- Confirm supporting-character stubs state only what the page shows (no inferred personality adjectives), and secondhand details are labeled as reported.
- Confirm interactive intake used calm batched turns (never dumping 19 raw questions at once) and scored all 15 scales internally across 3 categories on the 1–10 scale (with Under-18 guardrails applied to youth/teen characters).
- Confirm inferred scores or synthetic texture details are clearly tagged `(Provisional - confirm)` and any rules pulled from already-loaded workspace rule files are tagged `*(from workspace rules)*`.
- Confirm **Core Assumption** (and optional spoiler-free **Growth Direction** or `<<TBD>>`) is captured in plain English inside `CHARACTERS.md` without requiring JSON, conditional toggles stay within the Lean Clarification limit (at most 3–5 sliders), `D4` includes domain breadth, and `<<TBD: refine after drafting>>` is respected rather than inventing gimmicky quirks.
- Confirm any two-way `VOICE_BIBLE.md` sync (starter card or 1–2 targeted guardrail additions) was approval-gated and lossless.
- Confirm install paths resolve cleanly across Antigravity (`.agents/skills/fiction-character/`), Claude Code (`.claude/skills/fiction-character/`), and Codex (`.codex/skills/fiction-character/`).

## References

- [references/character-profile-template.md](references/character-profile-template.md) — Portrait-first chat layout, saved `CHARACTERS.md` template, `1–2 / 4–6 / 8–10` scale reference, 4 Written Texture prompts, Fine-Tip Pen guardrail, and Cast Contrast Matrix.
- [references/calibration-and-examples.md](references/calibration-and-examples.md) — Reference Calibration Matrix (`#01`–`#04`), sample texture blocks, remix recipes, and worked examples including a `VOICE_BIBLE.md` starter handoff.
