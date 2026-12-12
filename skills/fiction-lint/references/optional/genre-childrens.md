# Fiction Lint — Genre Pack: Children's & Middle Grade

Load this pack when auditing picture books, early readers, chapter books, or middle-grade fiction.
*(Note: When scanning with `scan_prose.py`, pass `--genre childrens` and consider a tighter `--cluster-window 80` to avoid flagging age-appropriate vocabulary repetition.)*

## 1. Distinctive Descriptors (Flag at 2+ in a chapter, or any cross-chapter echo)
- magical
- whimsical
- mischievous
- sparkling
- wondrous
- enchanted

## 3. Classic Genre Clichés
- little did (he/she/they) know
- the best day ever
- an adventure of a lifetime
- eyes wide with wonder
- a twinkle in (his/her/their) eye

## 4. AI Writing Tics (Children's)
- Preachy fable closers: "from that day on" / "the real magic was" / "learned that true" *(Fix: cut the moralizing wrap-up; end on an image, joke, or small action that proves the character changed)*
- Performative whimsy: "oh, how silly" / "what an adventure" *(Fix: play the absurdity straight—kids laugh harder when the narrator keeps a straight face)*

## 5. Genre-Specific Protections & Core Overrides (Do Not Flag)
- **Override — Rule of Three & Repetition:** Intentional Rule-of-Three setups, rhythmic refrains, and repeated catchphrases are core read-aloud craft in children's fiction—do **not** flag them unless accidental.
- **Override — Simple Workhorse Verbs:** Relax cluster flags for plain high-frequency verbs (`looked`, `turned`, `held`) in early-reader and chapter-book prose where vocabulary level is intentionally controlled.
- **Protect — Onomatopoeia & Sound Play:** Deliberate sound words and playful alliteration.

## 6. Genre Structural & Grounding Snags (Editorial Pass)
- **Adult-Solved Problems:** A parent, teacher, or wise mentor stepping in to fix the central crisis. *(Fix: give the kid protagonist the decisive idea, mistake, or risk—even if it is messy).*
- **Over-Decorated Dialogue Tags:** Swapping plain `said` for `exclaimed`, `giggled`, `chirped`, `declared`, or `protested` every line. *(Fix: default to plain `said` or a concrete action beat).*
- **Age-Band Drift:** Vocabulary, sentence length, or emotional stakes swinging between picture-book simplicity and YA/adult abstraction in the same chapter. *(Fix: lock to one target age band and keep explanations concrete).*
- **Explaining the Joke:** Adding a narrator line explaining why something is funny right after the punchline. *(Fix: cut the explanation).*
