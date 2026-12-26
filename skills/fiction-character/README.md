# Fiction Character

**A read-only character builder and cast-contrast tool for fiction writers.** Leads with plain-English character portraits you can read at a glance, while tracking 15 standardized scales under the hood so you can compare any two characters, catch cast-wide sameness, keep young characters realistic, and hand off cleanly into `VOICE_BIBLE.md` (`fiction-voice`).

---

## What Makes This Different? (Why Not Just Ask ChatGPT?)

A single character profile is easy to get from any AI chat. **The hard part is making an entire cast feel like different people—and keeping them distinct across chapters.**

In a generic chat, an AI invents a fresh set of adjectives for every character, agrees with almost everything you pitch, and drifts toward polite, well-balanced, adult-sounding people. `fiction-character` gives you a human-readable portrait up front while scoring every character on the **same 15 fixed scales** behind the scenes—making cast comparison, scene friction, and consistent voices possible.

| Generic AI chat | `fiction-character` |
| :--- | :--- |
| Invents fresh, freeform traits every time, so no two characters are comparable | Scores every character on the **same 15 fixed scales** under the hood so you can compare any two side by side |
| Drifts toward likable, middle-of-the-road characters who sound alike | Anchors scores against 4 calibration archetypes and flags **cast-wide overlap** when characters cluster on the same habits |
| Often gives kids and teens miniature-adult composure and logic | Applies an **Under-18 Guardrail** that keeps young characters grounded in age-real impulse, emotion, and boundaries |
| Agrees with whatever you propose | Gives **candid craft feedback once** when a trait feels flat or overlaps another character, then respects your choice |
| Starts from a blank slate, dumps a 20-question form, or quietly invents what the page never said | Pulls characters straight from your **existing notes, beat sheets, or drafts**, asks at most 3 questions when evidence is thin, and keeps minor characters to what the page actually shows |
| Stops at a disconnected one-off sheet | Leads with a **3–4 sentence plain-English portrait**, saves cleanly to `CHARACTERS.md`, and syncs losslessly with `VOICE_BIBLE.md` (`fiction-voice`) without ever editing your manuscript |

---

## Good to Know / Limitations

- **Portrait-first in chat, numbers on request:** Default chat replies show a short plain-English portrait for each character plus who is too alike and who will clash—say `"show the numbers"` anytime to inspect or tune the 15 scales.
- **Asks before it guesses (only when needed):** If a main character has thin evidence on the page, it asks up to 3 quick questions first (or you can say `just draft it`), so fewer details end up as guesses. Supporting characters are never quizzed.
- **Chat-based only (plain Markdown):** Runs directly inside your AI chat with no custom UI or separate app.
- **Zero-PII by design:** Models behavioral mechanics, speech patterns, and psychological drivers without storing real-world personal data.
- **Strictly read-only on manuscripts:** Never edits your draft, outline, or note files. `CHARACTERS.md` and `VOICE_BIBLE.md` are only written after your explicit approval.
- **Zero dependencies:** Pure Markdown skill — no Python packages or build steps required.
- **Two-way sync with `fiction-voice`:** Exports starter `VOICE_BIBLE.md` cards for new characters **or** imports existing characters from `VOICE_BIBLE.md`/notes and merges newly discovered guardrails back losslessly.

*(See [`INSTALL.md`](INSTALL.md) for compatible Antigravity, Claude Code, and Codex discovery paths.)*

---

## Three Ways to Use It

1. **Build or Recalibrate a Character:**
   - **From scratch (3 calm turns):** Walks through how they talk, how they decide/handle people, and 4 short texture prompts (*Speech Tics*, *Stress Tell*, *The Contradiction*, *Core Motivation / Core Assumption*) without ever dumping 19 questions at once.
   - **Fast-track from a concept:** Turns a rough paragraph or vibe into a plain-English portrait and underlying 15-point profile with at most 3 follow-up questions.
   - **Import from notes or drafts:** Pulls characters out of beat sheets, `VOICE_BIBLE.md`, cast notes, or drafted chapters—building full profiles for core characters and light stubs for minor ones.
2. **Remix an Archetype:**
   - Uses 4 Reference Calibration Archetypes (`#01` Gruff Mentor, `#02` Rigid Bureaucrat, `#03` Pageant Perfectionist, `#04` Well-Meaning Official) or your own cast to run **Slider Inversion**, **Cross-Pollination**, or **Setting / Genre Reskin**.
3. **Compare Your Cast (Cast Contrast Check):**
   - Compares 2+ profiles side by side, leading with plain-English **Who Feels Too Alike** (overlap clusters within `<= 2` points) and **Who Will Clash** (`>= 5`-point friction pairs), followed by the compact Cast Contrast Matrix.

---

## Sample Output (Default Portrait-First Chat View)

```markdown
**Verdict:** 2 core characters profiled — clean friction on how they handle conflict and hold the floor, with one shared habit to watch.

### Tomas Halvorsen
A blunt, gravel-voiced chief salvage mechanic who says the hard thing first and opens corrections with *"Listen to me."* Under pressure his volume spikes and he launches into an overlong cautionary analogy that barely fits the moment. He shows care through quiet physical fixes rather than warm words, and quietly assumes nobody stays safe unless they learn to handle things themselves.
- **Core Assumption:** *"Soft words get people hurt; fixing the gear keeps them alive."*

### Mina Sato
A meticulous drydock inspector who plans every contingency on paper before stepping onto the bay floor. When cornered on a mistake she retreats behind regulations and clipped politeness rather than raising her voice. Underneath the clipboard armor, she wants to be taken seriously without having to shout for the room.
- **Core Assumption:** *"If every box is checked, nobody can blame me when something breaks."*

### Cast Contrast at a Glance
- **Who feels too alike:** Both dig in when challenged (low adaptability)—if a scene stalls, give one of them a reason to bend first.
- **Who will clash:** Tomas's zero-filter bluntness vs. Mina's diplomatic polish creates immediate scene friction whenever he cuts across her checklist.

*15-point calibration numbers are scored under the hood — say "show the numbers" to inspect or tune any scale, or "save to CHARACTERS.md" to review and save the full sheet.*
```

---

## Plain-English Chat Examples

- *"Use `fiction-character` to build a new antagonist with me step by step."*
- *"Run `fiction-character` on these story beats and gather the characters for calibration."*
- *"Show the numbers for Tomas and bump his Humor Edge up a notch."*
- *"Use `fiction-character` to cross-pollinate Archetype `#01` and `#04` into a Victorian innkeeper."*
- *"Run a `fiction-character` Cast Contrast Check on `CHARACTERS.md` to see where my cast overlaps."*
- *"Export Tomas's approved profile as a starter `VOICE_BIBLE.md` card for `fiction-voice`."*

---

## Included Files

```text
fiction-character/
├── SKILL.md                                   # Core rules, portrait-first workflow, 3 actions & checklist
├── references/
│   ├── character-profile-template.md          # Portrait-first chat layout, CHARACTERS.md template & scale guide
│   └── calibration-and-examples.md            # Calibration Matrix (#01-#04), remixes & VOICE_BIBLE handoff
├── README.md                                  # Overview, "What Makes This Different?" table & sample output
├── INSTALL.md                                 # Passive setup & agent discovery reference
├── CHANGELOG.md                               # Release history
└── LICENSE                                    # MIT License
```

## License

MIT — see [`LICENSE`](LICENSE).
