# Calibration Examples (`fiction-voice`)

Use these examples to calibrate extraction discipline (Mode 1), full-context quoting, Hard vs. Soft severity, bucket hygiene, and approval-gated `VOICE_BIBLE.md` updates (Mode 2). All examples are original and dash-free.

---

## Example 1: Mode 1 (Path A — Extracting a Starter Card from Existing Prose)

**Input excerpt (`drafts/ch01.md`, lines 18 to 31):**
> Mara tapped the cracked pressure gauge twice with her knuckle. "Sixty-two. Still sixty-two."
>
> "Could be a sticky needle," Devon said from the doorway, holding two tin mugs.
>
> "Needle's fine. Gasket's shot." Mara took the mug without looking up, blew across the rim, and let her shoulders drop half an inch. "Thanks, Dev. Tell your sister I'll have her wrench back before supper."
>
> In her head, she was already counting how many spare seals sat in the bottom crate, and whether the foreman would dock her pay again if she logged the leak before shift end. She did not mention the crate. Devon had enough on his plate.

**Expected Mode 1 Starter Card (Proposed for Approval):**

```markdown
## Mara
- **Role / Age / Era:** Mechanic / maintenance tech (age unstated; Provisional - confirm)
- **Baseline Rhythm:** Clipped, practical, concrete nouns and short declarative sentences. Drops subjects when focused ("Needle's fine. Gasket's shot.").
- **Under Stress:** Repeats hard measurements and sticks to mechanical facts rather than speculating.
- **Relaxed / Vulnerable:** Softens slightly with shorthand nicknames ("Dev") and small domestic promises ("before supper"), paired with physical release rather than sentimental speeches.
- **Interlocutor Shifts:**
  - *With Devon:* Direct and brief on work matters, warmer and protective on personal details.
- **Verbal Habits (Protect):** Clipped two-to-three-word diagnostic statements; drops leading articles/subjects when working.
- **Hard Never-Uses (Flag):** Long technical lectures or self-pitying complaints (Provisional - confirm).
- **Interiority vs. Spoken Voice:** Keeps financial worry and foreman friction strictly internal; shields Devon from her stress rather than voicing it.
- **Verbatim Anchor Lines:**
  - *"Sixty-two. Still sixty-two."* (Ch. 1, L18 — focused / stress tell)
  - *"Needle's fine. Gasket's shot."* (Ch. 1, L22 — clipped baseline rhythm)
  - *"Thanks, Dev. Tell your sister I'll have her wrench back before supper."* (Ch. 1, L22 — relaxed shift with Devon)
- **Out-of-Voice Example (Anti-Anchor):**
  - *"Honestly, Devon, I feel completely overwhelmed by management's lack of support on this shift."* (Provisional - confirm; breaks clipped cadence and interiority rule)
```

*(Agent stops here and asks the author to confirm or tweak before writing `VOICE_BIBLE.md`.)*

---

## Example 2: Mode 2 (Character Voice & Tone Audit — 5-Bucket Output)

**Target draft (`drafts/ch04.md`, lines 84 to 102) audited against Mara's card above:**

### 1. Verdict
`1 Hard Flag, 1 Soft Flag across 2 speaking characters (Mara, Devon).` Mara's clipped diagnostic cadence holds well early in the scene, with one clear interiority-to-speech leak on L91 and one soft register drift on L97.

### 2. What Matches the Bible
| Character | Bible Rule | Draft Evidence |
|---|---|---|
| Mara | Clipped baseline rhythm (drops subjects) | *"Valve's stuck. Leave it."* (L85) |
| Mara | Softens slightly with Devon via practical care | *"Grab a coat, Dev. Wind's up on the catwalk."* (L88) |

### 3. Flagged Lines

#### [Hard] L91 — Mara voices foreman/pay worry aloud to Devon (Lens 5: Interiority vs. Spoken Voice)
> Mara set the torque wrench on the grate and wiped grease across her trousers. "Look, Devon, I've been carrying this whole shift on my back, and if the foreman docks my pay again because of a blown seal, I honestly don't know how I'm going to keep holding everything together."
>
> Devon stared at her, his mug halfway to his mouth.

- **Diagnosis:** Breaks Mara's **Interiority vs. Spoken Voice** rule (she keeps foreman/pay worry internal to shield Devon) and her **Hard Never-Uses** guardrail (no self-pitying speeches). The sentence is also far longer and more confessional than her clipped baseline.
- **Recommendation (`Tighten Register`):** Keep the worry in Mara's internal narration or physical action, and give Devon a short, practical spoken line instead. *(If Mara is intentionally hitting a breaking point here, mark as `Author Choice` and we can add a breaking-point note to `VOICE_BIBLE.md`.)*

#### [Soft] L97 — Polished corporate phrasing under stress (Lens 2: Emotional Register)
> The warning lamp blinked amber over the intake hatch. "We need to prioritize a comprehensive inspection protocol before the next cycle initiates," Mara said, gripping the rail.

- **Diagnosis:** Under stress, Mara's Bible calls for short, concrete mechanical facts. Words like `"prioritize"`, `"comprehensive"`, and `"protocol"` read like an administrator rather than a hands-on tech.
- **Recommendation (`Soften` / `Tighten Register`):** Strip the bureaucratic phrasing down to plain, concrete shop terms.

### 4. Considered and Cleared
- **L99 (`"Fine. Five minutes, then I'm pulling the breaker."`):** Slightly sharper than her usual tone with Devon, but holds up because the alarm is active and the rhythm stays clipped and concrete.

### 5. Voice Bible Notes (Proposed)
- **Suggested new anchor line for Mara:** *"Grab a coat, Dev. Wind's up on the catwalk."* (Ch. 4, L88 — clean example of protective warmth without sentimentality).
- Let me know if you want me to add this anchor line to `VOICE_BIBLE.md`.
