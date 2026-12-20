# Fiction Lint

**A lint trap for fiction drafts** that catches the stray fuzz (repeated descriptors, close word clusters, clichés, and AI tics) before it snags your reader, without touching the fabric of your manuscript.

`fiction-lint` pairs a **zero-dependency Python scanner** (`scripts/scan_prose.py`) with a **voice-aware editorial pass**, and **never modifies your manuscript files**.

**Good to Know / Limitations:**
- **Chat-based only (plain Markdown):** Runs directly inside your AI chat with no custom UI or separate app.
- **Plain text only (`.md` or `.txt`):** Rejects `.docx`, `.pdf`, and other binary formats. Export or paste one chapter as Markdown or plain text.
- **One chapter at a time (best under ~6,000 words):** Designed for single-chapter audits (plus optional adjacent chapters for cross-chapter echo checks), not full manuscripts in one shot.
- **Strictly read-only on your manuscript:** Reports issues with line numbers and grounded fix options, and never edits your draft or reference files. *(Write permission is only used if you explicitly ask to save optional `.fiction-lint.json` project defaults; the skill makes no network requests.)*
- **Requires Python 3.9+ (standard library only):** Zero external dependencies, and the deterministic scanner runs via Python.
- **Not a grammar or spellchecker:** Focuses on prose polish (word clusters, repeated descriptors, clichés, AI tics, and rhythm snags) rather than basic spelling or punctuation mechanics.
- **English prose:** Watchlists and optional genre packs are tuned for English fiction.

*(See [`INSTALL.md`](INSTALL.md) for compatible Antigravity, Claude Code, and Codex discovery paths.)*

---

## Fiction Lint vs. Generic AI Humanizers

| Capability | Generic AI Humanizer | `fiction-lint` |
|---|---|---|
| **Edits your manuscript files?** | Usually rewrites in place | **Strictly read-only** (report + grounded options only) |
| **Counts word clusters deterministically?** | No (LLM guesswork) | **Yes** (Python scanner: exact line numbers & word spacing) |
| **Protects character voice & em-dashes?** | Often bans adverbs/em-dashes | **Yes** (auto-detects your voice/style guide; clears deliberate craft) |
| **Catches cross-chapter echoes & export artifacts?** | No | **Yes** (adjacent-chapter echoes + Google Docs `\!` / `\|` escapes) |

---

## Sample Output

### 1. Deterministic Scanner (`scripts/scan_prose.py`)
```text
Watchlists Loaded: watchlist-core.md, genre-intrigue.md, genre-scifi.md, genre-suspense.md
Detected Voice / Style Guides: notes/character-voice-guide.md
------------------------------------------------------------
File: drafts/chapter_01.md
Publisher Word Count: 1750 (cluster window: 160 prose words)
Distinctive Repeats (2+): 0
Workhorse Clusters: 2
  - 'held / hold / holding' x2 within 94 prose words (lines: 60, 62)
  - 'held / hold / holding' x2 within 95 prose words (lines: 98, 106)
  - 'nodded / nod / nodding' x2 within 94 prose words (lines: 36, 46)
Cliché / AI Tic Matches: 4
  - [cliches] 'a beat.' x1 (lines: 58)
  - [ai_tics] 'measured' x1 (lines: 80)
  - [ai_tics] 'well-practiced' x1 (lines: 34)
  - [ai_tics] 'long practice' x1 (lines: 56)
Stray Export / AI Artifacts: 0
Candidate Filter Constructions (outside dialogue): 2
  - 'she noticed' (L18), 'she could hear' (L74)
Candidate '-ly' Dialogue Tags: 1
  - 'said quietly' (L44)
Sentence Cadence: 112 sentences (avg 15.6 words, stdev 7.4)
```

### 2. Voice-Aware Editorial Report (Excerpt)
```markdown
### Fiction Lint Audit — Chapter 1
**Publisher Word Count:** 1,750 words
**Clean Checks:** `0` distinctive repeats · `0` cross-chapter echoes · `0` export artifacts

### 1. Hard Flags
- **Paired "practice" AI tic (`well-practiced` + `long practice`) — L34 & L56:**
  Cut `well-practiced` on L34 ("a warm greeting with the right amount of rank") and swap
  L56 to concrete timing ("cutting in with spotless courtesy").
- **Classic pacing cliché (`A beat.`) — L58:**
  Echoes `A pause.` sixteen lines earlier (L42). Cut `A beat.` and let the physical look carry it.

### 2. Cluster Flags
- **`held / hold` ×2 (95 prose words apart) — L98 & L106:**
  Both use figurative `held` ("It held" / "Her smile held"). Swap L106 to "She kept her smile."
- **Local echo (`brisk` ×4) — L12, L22, L102, L116:**
  Works nicely as an opening/closing bookend (L12 & L116); trim L102 to keep the bookend sharp.

### 3. Dialogue & Structural Flags
- **Repeated standalone pause beat — L42 & L58:**
  `A pause.` (L42) followed by `A beat.` (L58) repeats the same shorthand rhythm. Cutting `A beat.` resolves both.

### 4. Protected / Intentionally Kept
- **`measured` (L80):** Flagged by the script, but used as a literal verb ("measured time in
  harvest cycles"), not the AI-tic adjective. Keep as-is.
- **Checklist fragments (L20, L26, L72):** Match the POV character's inspection voice in
  `notes/character-voice-guide.md`. Keep as-is.
```

---

## Key Features

- **Zero-Dependency Python Scanner:** Requires only **Python 3.9+** (standard library only—no `pip install`). Computes publisher/MS-Word body-text word counts, exact line numbers, lemma-grouped workhorse clusters, candidate POV filter constructions, `-ly` adverbial dialogue tags, sentence-length variance & monotone/staccato runs, cross-chapter echoes, and stray Markdown/Google-Docs export artifacts.
- **Automatic Voice & Style Guide Discovery:** Automatically finds project voice, style, or character guides regardless of naming convention (while skipping archives, drafts, and spoiler/vault folders), and falls back cleanly when none exists.
- **Persistent Project Config (`.fiction-lint.json`):** Set your preferred genres, `--no-em-dash`, `--cluster-window`, and `--voice-guide` once per book (by asking *"Set up `fiction-lint`"* in chat or running `--init`) so you never have to remember flags between sessions. See [Usage & Options](#usage--options) below for details.
- **Preferred & Optional Genre Library:** Out of the box, `scan_prose.py` loads only `references/watchlist-core.md` plus any packs placed in `references/preferred/`. Six full genre packs live in `references/optional/` (`scifi`, `suspense`, `intrigue`, `fantasy`, `childrens`, `romance`) so unrelated genres never collide.

---

## Preferred & Optional Genre Packs

```text
references/
├── watchlist-core.md         # Always loaded (universal baseline)
├── examples.md               # Always available for editorial pass
├── preferred/                # Your always-on genre pack(s) (empty by default)
└── optional/                 # Inactive library (load via --genre or move to preferred/)
    ├── genre-scifi.md
    ├── genre-suspense.md
    ├── genre-intrigue.md
    ├── genre-fantasy.md
    ├── genre-childrens.md
    └── genre-romance.md
```

- **Set permanent project genres:** List your genres in `.fiction-lint.json` (e.g. `"genre": "scifi,suspense"` via `--init`), or keep active `genre-*.md` packs in `references/preferred/`.
- **Temporarily ignore `preferred/`:** Pass `--baseline` to scan with `watchlist-core.md` only.
- **Load any optional pack on the fly:** Pass `--genre fantasy` (or `--genre scifi,suspense`).

### Included Genre Packs & Core Overrides

| Genre Pack | Best For | Core Watchlist Protections / Overrides |
|---|---|---|
| `scifi` | Hard sci-fi, space opera, technical thrillers | Protects literal `clinical`, `static`, `cold`, & telemetry/checklists |
| `suspense` | Suspense, mystery, anomalies, light horror | Protects literal temperature, pressure, & acoustic drops |
| `intrigue` | Council scenes, faction politics, bureaucracy | Protects formal on-the-record register & procedural terms |
| `fantasy` | High/low fantasy, portal fantasy, isekai | Protects transported-protagonist slang & consistent UI brackets |
| `romance` | Romance & romantic subplots | Relaxes the 1-per-chapter somatic tell cap unless stacked |
| `childrens` | Picture books, chapter books, middle grade | Overrides Rule-of-Three & simple-verb cluster limits *(best with `--cluster-window 80`)* |

**Combining packs:** All five adult/YA packs (`scifi`, `suspense`, `intrigue`, `fantasy`, `romance`) stack freely in any combination. Because `childrens` relaxes core repetition rules for younger age bands, `scan_prose.py` prints a compatibility warning only if `childrens` is paired with adult-register packs (`romance`, `intrigue`, `suspense`), while still allowing kid-friendly crossovers like `childrens,fantasy` or `childrens,scifi`.

---

## Usage & Options

### Options Reference (Chat & CLI)

| Option / CLI Flag | What It Does | How to Ask in Chat (No Terminal Needed) |
|---|---|---|
| `--init` / `--init --force` | Create or reset `.fiction-lint.json` project defaults | *"Set up `fiction-lint` for this project"* / *"Reset `fiction-lint` settings"* |
| `--genre <names>` | Load specific pack(s) from `preferred/` or `optional/` | *"Lint Chapter 2 using the `fantasy` pack."* |
| `--baseline` | Temporarily ignore `preferred/` and scan `watchlist-core.md` only | *"Run `fiction-lint` baseline-only on Chapter 4."* |
| `--no-em-dash` | Flag every `—` / `--` and keep all suggested fixes dash-free | *"Lint Chapter 1 and flag every em-dash."* |
| `--cluster-window <N>` | Max prose-word gap for workhorse clusters (default `160`; `80` for children's) | *"Lint Chapter 3 with an 80-word cluster window."* |
| `--voice-guide <path>` | Point explicitly to a character voice or style guide | *"Lint Chapter 1 using `notes/cast.md` as the voice guide."* |
| `--json` | Output machine-readable JSON for scripts/automation | *(CLI / automation only)* |

### Saving Permanent Project Defaults (`.fiction-lint.json`)

So you never have to repeat flags across sessions, save a `.fiction-lint.json` file in your project root—either by asking **"Set up `fiction-lint`"** in chat (a 3-question guided setup) or running `python .agents/skills/fiction-lint/scripts/scan_prose.py --init`:

```json
{
  "genre": "scifi,suspense,intrigue",
  "baseline": false,
  "no_em_dash": true,
  "cluster_window": 160,
  "voice_guide": "notes/character-voice-guide.md"
}
```
*(Precedence: CLI flags override `.fiction-lint.json`, which overrides built-in defaults. If `.fiction-lint.json` ever has a syntax typo, `scan_prose.py` prints a friendly warning and falls back to defaults instead of crashing—say `"reset fiction-lint"` or run `--init --force` to restore a clean file.)*

### Direct CLI Scanner (Optional)
```bash
# Create or reset permanent project defaults (.fiction-lint.json)
python .agents/skills/fiction-lint/scripts/scan_prose.py --init --no-em-dash --genre scifi,suspense
python .agents/skills/fiction-lint/scripts/scan_prose.py --init --force

# Scan a single chapter (loads .fiction-lint.json if present, else watchlist-core.md + preferred/)
python .agents/skills/fiction-lint/scripts/scan_prose.py path/to/chapter-01.md

# Scan multiple chapters together for cross-chapter descriptor echoes
python .agents/skills/fiction-lint/scripts/scan_prose.py path/to/prologue.md path/to/chapter-01.md

# One-off overrides: baseline only, optional genre pack, cluster window, or strict zero-em-dash
python .agents/skills/fiction-lint/scripts/scan_prose.py --baseline path/to/chapter-01.md
python .agents/skills/fiction-lint/scripts/scan_prose.py --genre fantasy path/to/chapter-01.md
python .agents/skills/fiction-lint/scripts/scan_prose.py --voice-guide notes/cast-voices.md --cluster-window 80 path/to/chapter-01.md
python .agents/skills/fiction-lint/scripts/scan_prose.py --no-em-dash path/to/chapter-01.md
```

---

## Custom Genre Packs

`scan_prose.py` discovers any `genre-<name>.md` file present in `references/preferred/` (always-on) or `references/optional/` (on-demand via `--genre <name>`) using `## 1. Distinctive Descriptors`, `## 3. Classic Genre Clichés`, and `## 4. AI Writing Tics` for deterministic scanning, plus `## 5.` / `## 6.` for editorial protections and snags.

## License

MIT — see [`LICENSE`](LICENSE).
