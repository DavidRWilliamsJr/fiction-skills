# Calibration Matrix, Remix Recipes & Worked Examples

Use these reference archetypes to anchor 1–10 scores during **Build or Recalibrate a Character** or remix them on the fly during **Remix an Archetype**.

---

## Reference Calibration Matrix

| Slider | Gruff Mentor (`#01`) | Rigid Bureaucrat (`#02`) | Pageant Perfectionist (`#03`) | Well-Meaning Official (`#04`) |
| :--- | :---: | :---: | :---: | :---: |
| **C1. Bluntness** | 10 | 2 | 4 | 4 |
| **C2. Verbosity** | 7 | 7 | 7 | 7 |
| **C3. Vocal Expressiveness** | 6 | 8 | 8 | 8 |
| **C4. Listening Style** | 4 | 1 | 3 | 4 |
| **C5. Humor Edge** | 5 | 1 | 4 | 7 |
| **D1. Preparation** | 4 | 9 | 8 | 4 |
| **D2. Risk Tolerance** | 4 | 3 | 3 | 3 |
| **D3. Logic vs. Gut** | 6 | 7 | 7 | 7 |
| **D4. Wisdom Style** | 2 | 8 | 9 | 7 |
| **D5. Adaptability** | 3 | 1 | 2 | 4 |
| **S1. Social Battery** | 5 | 6 | 8 | 9 |
| **S2. Conflict Style** | 7 | 4 | 6 | 2 |
| **S3. Trust** | 2 | 1 | 4 | 8 |
| **S4. Playfulness** | 4 | 1 | 4 | 6 |
| **S5. Ego & Accountability** | 3 | 10 | 9 | 6 |

*(Notice how `#01–#04` cluster around Verbosity `7` and Risk Tolerance `3–4`—when building your own cast, intentionally push at least one character down to `1–2` or up to `8–9` on those axes so everyone does not share the same cadence.)*

---

## Sample Written Texture Blocks

### Example A: The Gruff Mentor (`#01` — High Bluntness, Low Trust, Secret Soft Spot)
- **Speech Tics & Launchpads:** Uses conversational launchpads (*"Listen to me,"* *"Let me tell you something"*) to hold the floor right before delivering hard truths.
- **Stress Tell:** Volume rises sharply, followed by launching into a colorful cautionary tale or analogy that does not quite fit the current problem.
- **The Contradiction:** Shows affection through practical action and harsh correction rather than warm words; remains blunt even while helping you.
- **Core Motivation / Blind Spot:** Wants the people around them to be self-reliant and safe; blind to how intimidating they come across at first.

### Example B: The Well-Meaning Official (`#04` — High Social Battery, High Trust, Shallow Retention)
- **Speech Tics & Launchpads:** Opens with rapid-fire personal check-ins (*"How is your family?"*) before pivoting to procedural sign-offs; uses earnest setups (*"Walk me through this"*) before asking overly simple questions.
- **Stress Tell:** When pressed on technical details from a briefing they barely skimmed, cites an obscure rule or bylaw from memory to re-establish gravitas, then pivots back to small talk.
- **The Contradiction:** Memorizes hundreds of names and procedural bylaws effortlessly, yet retains almost zero technical substance from reports.
- **Core Motivation / Blind Spot:** Wants to be a beloved, dignified pillar of the community; mistakes social warmth and visibility for actual problem-solving.

---

## Three Remix Recipes (Remix an Archetype)

1. **The Slider Inversion:**
   - Take Profile `#01` and invert its top three extreme scores (`Bluntness 10 -> 1`, `Wisdom Style 2 -> 9`, `Trust 2 -> 9`). Keep the Core Motivation (*wants people around them to be self-reliant and safe*) unchanged, and generate a new Written Texture block.
2. **The Cross-Pollination:**
   - Combine Communication (`C1–C5`) from `#01`, Decision & Mindset (`D1–D5`) from `#02`, and Social & Maturity (`S1–S5`) from `#04`. Identify the natural internal contradiction created by that mix (e.g., brutally blunt and rule-obsessed, yet deeply conflict-avoidant and eager to trust).
3. **The Setting / Genre Reskin:**
   - Keep the exact 15-point array `[10, 7, 6, 4, 5, 4, 4, 6, 2, 3, 5, 7, 2, 4, 3]` and translate the Written Texture into a new setting (e.g., *orbital salvage engineer*, *Victorian innkeeper*, or *corporate litigator*) without altering the underlying psychology.

---

## Worked Example: Optional Handoff to `VOICE_BIBLE.md` (`fiction-voice`)

When the author approves a character profile and asks for a starter `VOICE_BIBLE.md` card, translate the Communication sliders (`C1–C5`), Speech Tics, Stress Tell, and Contradiction into `fiction-voice`'s card format—marking inferred lines `(Provisional - confirm)` until real chapters supply verbatim anchor lines:

```markdown
## Tomas Halvorsen (Starter Card — from `fiction-character`)
- **Role / Age / Era:** Chief Salvage Mechanic, 52 *(Provisional - confirm)*
- **Baseline Rhythm:** Blunt (`C1: 10`), moderately talkative once rolling (`C2: 7`), measured vocal delivery (`C3: 6`), street-smart plain diction (`D4: 2`).
- **Under Stress:** Volume rises sharply; pivots into an overlong cautionary analogy that barely fits the immediate crisis.
- **Relaxed / Vulnerable:** Remains gruff verbally, but shows quiet care through practical fixes (tightening a strap, sliding over a warm mug) without announcing it. *(Provisional - confirm)*
- **Interlocutor Shifts:**
  - *With rookies / apprentices:* Holds the floor with launchpads (*"Listen to me"*) before hard corrections. *(Provisional - confirm)*
  - *With bureaucrats / inspectors:* Clipped, skeptical (`S3: 2`), refuses to sugarcoat bad news. *(Provisional - confirm)*
- **Verbal Habits (Protect):** Conversational launchpads (*"Listen to me,"* *"Let me tell you something"*) deployed only at friction pivots (Fine-Tip Pen Rule).
- **Hard Never-Uses (Flag):** Corporate softening jargon, syrupy pep talks, or tidy academic explanations. *(Provisional - confirm)*
- **Interiority vs. Spoken Voice:** Keeps genuine worry for his crew strictly internal; voices it aloud as technical criticism. *(Provisional - confirm)*
- **Verbatim Anchor Lines:** *(Add 2–4 exact manuscript quotes after drafting Chapter 1.)*
- **Out-of-Voice Example (Anti-Anchor):** *"I hear your feelings on this, and I think we should align on a mutually comfortable maintenance cadence."* *(Provisional - confirm)*
```
