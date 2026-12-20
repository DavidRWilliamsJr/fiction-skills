# Character Profile Template (`CHARACTERS.md`)

Use this standardized 15-point Markdown template to build, compare, and store character profiles with zero real-world PII. Keep each profile scannable so you can compare cast members side by side and hand off cleanly into `VOICE_BIBLE.md` (`fiction-voice`) when drafting begins.

## Scale Calibration Guide (1–10)
To avoid middle-of-the-road clustering, score each slider using three clear anchor bands:
- **`1–2` (Low Pole):** Strong, unmistakable pull toward the left pole.
- **`4–6` (Balanced / Situational):** Default middle ground; shifts depending on context.
- **`8–10` (High Pole):** Strong, unmistakable pull toward the right pole.
*(Use `3` and `7` for clear leans that stop short of an extreme.)*

### Lean Clarification Rule (Conditional Shifts)
Keep the 15 sliders fixed and store the **baseline integer** in the Quick Slider Array so cast contrast stays scannable. When a character genuinely shifts under a specific trigger or domain, add a brief inline conditional note (`baseline -> shift` or `context A / B`, e.g., `6 -> 7 under threat`, `3 -> 7 technical vs. off-duty`, or `9 hardware / 3 paperwork`) on **at most 3–5 sliders per character**—never turn the profile into an RPG stat sheet.

---

## Blank Character Profile

```markdown
## <Character Name / Archetype ID>
- **Role / Context:** `[Brief fictional role and setting, zero real-world PII]`
- **Quick Slider Array:** `[C1, C2, C3, C4, C5, D1, D2, D3, D4, D5, S1, S2, S3, S4, S5]`

### A. Communication (1–10)
1. **Bluntness (`C1`):** `[1–10]` — `1–2` Diplomatic / cushions hard truths | `4–6` Polite by default, direct when needed | `8–10` Brutally direct / zero filter
2. **Verbosity (`C2`):** `[1–10]` — `1–2` Terse / clipped, few words | `4–6` Balanced / conversational | `8–10` Over-explains / rambles or holds the floor
3. **Vocal Expressiveness (`C3`):** `[1–10]` — `1–2` Deadpan / flat, hard to read | `4–6` Measured, rises under emotion | `8–10` Animated / theatrical, big vocal swings
4. **Listening Style (`C4`):** `[1–10]` — `1–2` Interrupts / steers the room | `4–6` Back-and-forth trade-off | `8–10` Patient / absorbs first before speaking
5. **Humor Edge (`C5`):** `[1–10]` — `1–2` Dry / cutting / sarcastic (or dead-serious) | `4–6` Situational / understated wit | `8–10` Warm / self-deprecating / goofy

### B. Decision & Mindset (1–10)
6. **Preparation (`D1`):** `[1–10]` — `1–2` Wings it / improvises on the fly | `4–6` Rough plan, adjusts in motion | `8–10` Over-plans / checklists & contingencies
7. **Risk Tolerance (`D2`):** `[1–10]` — `1–2` Cautious / protects the downside | `4–6` Calculated bets | `8–10` Impulsive / thrill-seeking, leaps first
8. **Logic vs. Gut (`D3`):** `[1–10]` — `1–2` Purely analytical / data-first | `4–6` Balances evidence with instinct | `8–10` Purely instinctual / emotion-first
9. **Wisdom Style (`D4`):** `[1–10]` — `1–2` Street-smart / lived experience | `4–6` Pragmatic mix | `8–10` Book-smart / formal, academic, rule-bound
   - *Domain Breadth:* `sharp in [X] / sheltered or blind in [Y]` *(prevents false overlap between characters who share a score)*
10. **Adaptability (`D5`):** `[1–10]` — `1–2` Dug-in / stubborn, hates pivoting | `4–6` Pivots with convincing proof | `8–10` Fluid / pivots effortlessly mid-stride

### C. Social & Emotional Maturity (1–10)
11. **Social Battery (`S1`):** `[1–10]` — `1–2` Drained by crowds / quiet observer | `4–6` Selective / good in small groups | `8–10` Energized by rooms / natural performer
12. **Conflict Style (`S2`):** `[1–10]` — `1–2` Avoids / deflects / changes subject | `4–6` Firm when pushed, skips petty fights | `8–10` Confronts head-on immediately
13. **Trust (`S3`):** `[1–10]` — `1–2` Skeptical / guarded, assumes motives | `4–6` Trust-but-verify | `8–10` Open / gives benefit of the doubt
14. **Playfulness (`S4`):** `[1–10]` — `1–2` Utilitarian / all-business | `4–6` Lightens up off-duty | `8–10` Mischievous / child-at-heart
15. **Ego & Accountability (`S5`):** `[1–10]` — `1–2` Hyper-accountable / grounded (or self-blaming) | `4–6` Owns mistakes, guards fair credit | `8–10` Entitled / defensive / self-centered

### D. Written Texture (4 Prompts, Zero PII)
1. **Speech Tics & Launchpads:**
   > *[Recurring openers, cadence, vocabulary, or metaphors. Specify triggers rather than raw frequency.]*
2. **Stress Tell:**
   > *[First visible or verbal reaction when cornered, frustrated, caught off-guard, or overwhelmed.]*
3. **The Contradiction:**
   > *[One trait, habit, or soft spot that clashes with the numerical scores above. Use `<<TBD: refine after drafting>>` if still emerging—never invent gimmicky quirks just to fill the box.]*
4. **Core Motivation / Blind Spot:**
   > *[What they quietly want most (respect, peace, control, approval) and the flaw they fail to notice in themselves.]*
   - **Core Assumption:** *[The working survival rule or belief shaping how they read people and events, stated in the character's own unsoftened logic.]*
   - **Growth Direction (Optional, Spoiler-Free):** *[Internal psychological direction only—never late-book plot spoilers or climax beats. Leave blank or `<<TBD>>` if undecided or steady-stance.]*

### E. Usage Guardrail
- **Fine-Tip Pen Rule:** Deploy verbal tics, catchphrases, and fillers (*uh, um, ah*) only at moments of genuine cognitive friction (dodging, delivering awkward news, sudden shock)—never as a mechanical checklist in every paragraph. Let sentence rhythm and physical beats carry normal pauses.
```

---

## Cast Contrast Matrix (Optional — For 2+ Characters)

```markdown
| Slider | Character A | Character B | Character C | Spread / Notes |
| :--- | :---: | :---: | :---: | :--- |
| **C1. Bluntness** | 9 | 3 | 6 | Gap 6 (A vs. B — strong friction) |
| **C2. Verbosity** | 4 | 7 | 3 | Healthy spread |
| **...** | ... | ... | ... | ... |
```
