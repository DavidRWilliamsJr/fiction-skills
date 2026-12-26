# Character Profile Template (`CHARACTERS.md`)

Use this two-layer template so characters read like real people in chat and stay standardized under the hood for cast comparison (`Compare Your Cast`) and downstream handoffs (`VOICE_BIBLE.md`). Zero real-world PII.

---

## 1. Default Chat View (Human-First — Always Use in Chat Unless Numbers Are Requested)

Keep default chat output calm, scannable, and jargon-free. Do **not** print all 15 numbered slider lines or the `1–2 / 4–6 / 8–10` rubric boilerplate in chat unless the author asks to `"show the numbers"` or requests to save the full `CHARACTERS.md` sheet.

```markdown
**Verdict:** [One short sentence: who was built/gathered and the headline cast takeaway if 2+ characters.]

### <Character Name>
[3–4 plain-English sentences of about 25 words or fewer each: who they are, how they talk, what they do under stress, and what they quietly want or assume. Zero slider codes (C1, D4, S2) or raw numbers inside this paragraph. Tag only genuine guesses `(Provisional - confirm)`.]
- **Core Assumption:** *"[Working survival rule in the character's own plain logic.]"* *(Provisional - confirm)*

*(Repeat for up to 3 core characters.)*

### Supporting Cast (Evidence-Only Stubs)
- **<Name>:** [Only what the page shows, no personality adjectives. Mark secondhand details "reported by <Name>".]
- **<Name> (mentioned only):** [Who they are to the story, if they never appear.]

### Cast Contrast at a Glance *(whenever 2+ characters are present or `CHARACTERS.md` exists)*
- **Who feels too alike:** [Check internal <= 2-point clusters first (never claim "no overlap" from surface dialogue alone); one idea naming the main real scene-stall overlap + 1 concrete nudge in plain English, or "Clean spread across all 15 scales."]
- **Who will clash:** [Check internal >= 5-point gaps first; name the top natural friction pair + what tension that creates in a scene, with zero slider codes.]

*15-point calibration numbers are scored under the hood — say "show the numbers" to inspect or tune any scale, or "save to CHARACTERS.md" to review and save the full sheet.*
```

---

## 2. Saved `CHARACTERS.md` Profile Template (And `"show the numbers"` View)

Even in the saved file, **lead with the human portrait and written texture**, then place the compact 15-point calibration table underneath. Never copy-paste the full `1–2 / 4–6 / 8–10` anchor glossary onto every row of a saved profile (the glossary lives once in Section 3 below).

```markdown
## <Character Name / Archetype ID>
- **Role / Context:** `[Brief fictional role and setting, zero real-world PII]`
- **At-a-Glance Portrait:** [3–4 plain-English sentences: who they are, how they talk, what they do under stress, and what they quietly want. Zero slider codes.]

### Written Texture (Zero PII)
- **Speech Tics & Launchpads:** *[Recurring openers, cadence, vocabulary, or metaphors. Specify triggers rather than raw frequency.]*
- **Stress Tell:** *[First visible or verbal reaction when cornered, frustrated, caught off-guard, or overwhelmed.]*
- **The Contradiction:** *[One trait, habit, or soft spot that clashes with their baseline. Use `<<TBD: refine after drafting>>` if still emerging—never invent gimmicky quirks.]*
- **Core Motivation / Blind Spot:** *[What they quietly want most (respect, peace, control, approval) and the flaw they fail to notice in themselves.]*
- **Core Assumption:** *[The working survival rule shaping how they read people and events, stated in the character's own unsoftened logic.]*
- **Growth Direction (Optional, Spoiler-Free):** *[Internal psychological direction only—never late-book plot spoilers or climax beats. Leave blank or `<<TBD>>` if undecided or steady-stance.]*
- **Fine-Tip Pen Rule:** Deploy verbal tics, catchphrases, and fillers (*uh, um, ah*) only at moments of genuine cognitive friction (dodging, delivering awkward news, sudden shock)—never as a mechanical checklist in every paragraph. Let sentence rhythm and physical beats carry normal pauses.

### 15-Point Calibration (Under the Hood)
- **Quick Slider Array:** `[C1, C2, C3, C4, C5, D1, D2, D3, D4, D5, S1, S2, S3, S4, S5]`
- **D4 Domain Breadth:** `sharp in [X] / sheltered or blind in [Y]`

| Scale | Score | Plain-English Read *(+ conditional shift, max 3–5 per character)* |
| :--- | :---: | :--- |
| **C1. Bluntness** | `[1–10]` | `[Short note]` |
| **C2. Verbosity** | `[1–10]` | `[Short note]` |
| **C3. Vocal Expressiveness** | `[1–10]` | `[Short note]` |
| **C4. Listening Style** | `[1–10]` | `[Short note]` |
| **C5. Humor Edge** | `[1–10]` | `[Short note]` |
| **D1. Preparation** | `[1–10]` | `[Short note]` |
| **D2. Risk Tolerance** | `[1–10]` | `[Short note]` |
| **D3. Logic vs. Gut** | `[1–10]` | `[Short note]` |
| **D4. Wisdom Style** | `[1–10]` | `[Short note]` |
| **D5. Adaptability** | `[1–10]` | `[Short note]` |
| **S1. Social Battery** | `[1–10]` | `[Short note]` |
| **S2. Conflict Style** | `[1–10]` | `[Short note]` |
| **S3. Trust** | `[1–10]` | `[Short note]` |
| **S4. Playfulness** | `[1–10]` | `[Short note]` |
| **S5. Ego & Accountability** | `[1–10]` | `[Short note]` |
```

---

## 3. Scale Calibration Reference (1–10 Anchor Guide)

Use these reference anchors internally when scoring characters (do not paste this full rubric into every character sheet).

- **`1–2` (Low Pole):** Strong, unmistakable pull toward the left pole.
- **`4–6` (Balanced / Situational):** Default middle ground; shifts depending on context.
- **`8–10` (High Pole):** Strong, unmistakable pull toward the right pole.
*(Use `3` and `7` for clear leans that stop short of an extreme.)*

### Lean Clarification Rule (Conditional Shifts)
Keep the 15 sliders fixed and store the **baseline integer** in the Quick Slider Array so cast contrast stays scannable. When a character genuinely shifts under a specific trigger or domain, add a brief inline conditional note (`baseline -> shift` or `context A / B`, e.g., `6 -> 7 under threat`, `3 -> 7 technical vs. off-duty`, or `9 hardware / 3 paperwork`) on **at most 3–5 sliders per character**—never turn the profile into an RPG stat sheet.

### Under-18 Calibration Guardrail (Youth & Teen Mode)
For characters under 18, keep scores grounded in real youth/teen behavior rather than miniature-adult poise. Require explicit story justification for `D1 > 5`, `D4 > 5`, `C4 >= 8`, `D3 < 5` (default kids toward gut/emotion `5–10`), or calm-middle adult poise (`D2` in `4–6`, `S2` in `4–6`). Do not flag `C1 <= 2` or `S5` in `4–6` unprompted—only run a brief 1-line motive check if the author explicitly overrides a suggested score into those bands.

### Anchor Bands by Category

**A. Communication (`C1–C5`)**
1. **Bluntness (`C1`):** `1–2` Diplomatic / cushions hard truths | `4–6` Polite by default, direct when needed | `8–10` Brutally direct / zero filter
2. **Verbosity (`C2`):** `1–2` Terse / clipped, few words | `4–6` Balanced / conversational | `8–10` Over-explains / rambles or holds the floor
3. **Vocal Expressiveness (`C3`):** `1–2` Deadpan / flat, hard to read | `4–6` Measured, rises under emotion | `8–10` Animated / theatrical, big vocal swings
4. **Listening Style (`C4`):** `1–2` Interrupts / steers the room | `4–6` Back-and-forth trade-off | `8–10` Patient / absorbs first before speaking
5. **Humor Edge (`C5`):** `1–2` Dry / cutting / sarcastic (or dead-serious) | `4–6` Situational / understated wit | `8–10` Warm / self-deprecating / goofy

**B. Decision & Mindset (`D1–D5`)**
6. **Preparation (`D1`):** `1–2` Wings it / improvises on the fly | `4–6` Rough plan, adjusts in motion | `8–10` Over-plans / checklists & contingencies
7. **Risk Tolerance (`D2`):** `1–2` Cautious / protects the downside | `4–6` Calculated bets | `8–10` Impulsive / thrill-seeking, leaps first
8. **Logic vs. Gut (`D3`):** `1–2` Purely analytical / data-first | `4–6` Balances evidence with instinct | `8–10` Purely instinctual / emotion-first
9. **Wisdom Style (`D4`):** `1–2` Street-smart / lived experience | `4–6` Pragmatic mix | `8–10` Book-smart / formal, academic, rule-bound *(always pair with `sharp in [X] / sheltered or blind in [Y]`)*
10. **Adaptability (`D5`):** `1–2` Dug-in / stubborn, hates pivoting | `4–6` Pivots with convincing proof | `8–10` Fluid / pivots effortlessly mid-stride

**C. Social & Emotional Maturity (`S1–S5`)**
11. **Social Battery (`S1`):** `1–2` Drained by crowds / quiet observer | `4–6` Selective / good in small groups | `8–10` Energized by rooms / natural performer
12. **Conflict Style (`S2`):** `1–2` Avoids / deflects / changes subject | `4–6` Firm when pushed, skips petty fights | `8–10` Confronts head-on immediately
13. **Trust (`S3`):** `1–2` Skeptical / guarded, assumes motives | `4–6` Trust-but-verify | `8–10` Open / gives benefit of the doubt
14. **Playfulness (`S4`):** `1–2` Utilitarian / all-business | `4–6` Lightens up off-duty | `8–10` Mischievous / child-at-heart
15. **Ego & Accountability (`S5`):** `1–2` Hyper-accountable / grounded (or self-blaming) | `4–6` Owns mistakes, guards fair credit | `8–10` Entitled / defensive / self-centered

---

## 4. Cast Contrast Matrix (For `Compare Your Cast` — Place After Plain-English Summary)

```markdown
| Scale | Character A | Character B | Character C | Spread / Notes |
| :--- | :---: | :---: | :---: | :--- |
| **C1. Bluntness** | 9 | 3 | 6 | Gap 6 (A vs. B — strong friction) |
| **C2. Verbosity** | 4 | 7 | 3 | Healthy spread |
| **...** | ... | ... | ... | ... |
```
