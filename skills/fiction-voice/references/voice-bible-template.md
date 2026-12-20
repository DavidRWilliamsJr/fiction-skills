# Voice Bible Template (`VOICE_BIBLE.md`)

Use this compact, human-editable Markdown structure when bootstrapping or expanding a project's `VOICE_BIBLE.md`. Naming the file `VOICE_BIBLE.md` (at the project root or inside a `reference/` or `bible/` folder) allows both `fiction-voice` and `fiction-lint` to auto-detect it out of the box.

Keep each character card scannable (roughly 20 to 35 lines). Add extra sections only when the story genuinely needs them.

```markdown
# Character Voice Bible — <Project Title>

## Project-Wide Voice & Terminology Guardrails
- **House Style / Punctuation:** (e.g., plain prose, no em-dashes, close third-person POV — tag `*(from workspace rules)*` if pulled from project rules rather than the draft)
- **Global Never-Uses / Terminology Bans:** (e.g., avoid modern slang in historical scenes; use "dockmaster" rather than "harbor captain" — tag `*(from workspace rules)*` if pulled from project rules)

---

## <Character Name>
- **Role / Age / Era:** (e.g., Harbor inspector, 44; if the character spans multiple eras/books, list era tags such as `[Era 1: 1924]` vs. `[Era 2: 1941]`)
- **Baseline Rhythm:** (Sentence length, vocabulary level, cadence, warmth vs. restraint)
- **Under Stress:** (How their speech changes when cornered, frightened, or angry)
- **Relaxed / Vulnerable:** (How their speech softens when safe or off-guard)
- **Interlocutor Shifts:**
  - *With <Listener / Group A>:* (Register shift)
  - *With <Listener / Group B>:* (Register shift)
- **Verbal Habits (Protect):** (Recurring phrasing, pet words, deliberate fragments, dialect rhythm)
- **Hard Never-Uses (Flag):** (Tones, jargon, tropes, or speech habits this character would never use)
- **Interiority vs. Spoken Voice:** (What stays strictly internal or subtextual vs. what they actually say aloud)
- **Verbatim Anchor Lines:**
  - *"Exact quote from the manuscript."* (Ch. 1, L42 — stress register)
  - *"Exact quote from the manuscript."* (Ch. 3, L118 — relaxed with <Listener>)
- **Out-of-Voice Example (Anti-Anchor):**
  - *"Short synthetic line this character would NEVER say."* (Illustrates what breaks their Hard Never-Uses or cadence)
```
