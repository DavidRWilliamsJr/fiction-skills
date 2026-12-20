#!/usr/bin/env python3
"""Deterministic scanner for publisher-style word counts, descriptor repeats, clichés, and workhorse clusters."""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from pathlib import Path

BINARY_EXTS = {".docx", ".doc", ".pdf", ".rtf", ".odt", ".epub", ".zip"}


def is_binary_file(path: Path) -> bool:
    """Detect binary or Word/PDF documents before attempting UTF-8 text scanning."""
    if path.suffix.lower() in BINARY_EXTS:
        return True
    with path.open("rb") as fh:
        head = fh.read(4096)
    return b"\x00" in head or head.startswith(b"PK\x03\x04")


def strip_markdown_lines(text: str) -> list[tuple[int, str]]:
    """Return (line_number, cleaned_line) pairs with Markdown syntax stripped, keeping chapter titles and datelines."""
    cleaned: list[tuple[int, str]] = []
    in_frontmatter = False
    in_code_block = False

    for idx, raw_line in enumerate(text.splitlines(), start=1):
        stripped = raw_line.strip()

        if idx == 1 and stripped == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
            continue

        if stripped.startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue

        # Skip blank lines, horizontal rules, and HTML comments
        if not stripped or re.match(r"^[-*_]{3,}$", stripped):
            continue
        if stripped.startswith("<!--") and stripped.endswith("-->"):
            continue

        line = raw_line
        # Strip leading heading hashes but keep the heading text (publisher/MS Word style)
        line = re.sub(r"^\s*#{1,6}\s*", "", line)
        # Remove <<...>> author placeholders and HTML tags
        line = re.sub(r"<<.*?>>", " ", line)
        line = re.sub(r"<[^>]+>", " ", line)
        # Convert Markdown links [label](url) -> label
        line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
        # Strip list/quote prefixes and inline formatting symbols
        line = re.sub(r"^\s{0,3}(?:>+\s*|[-*+]\s+|\d+\.\s+)", " ", line)
        line = re.sub(r"[*_~`|]+", "", line)
        # Remove standalone em/en-dashes surrounded by spaces
        line = re.sub(r"\s+[—–-]+\s+", " ", line)

        if line.strip():
            cleaned.append((idx, line.strip()))

    return cleaned


def count_publisher_words(cleaned_lines: list[tuple[int, str]]) -> int:
    """Count body-text words the way MS Word / publishers count (whitespace tokens with alphanumerics)."""
    total = 0
    for _, line in cleaned_lines:
        for tok in line.split():
            if re.search(r"[A-Za-z0-9]", tok):
                total += 1
    return total


def extract_prose_word_tokens(cleaned_lines: list[tuple[int, str]]) -> list[tuple[int, str]]:
    """Extract normalized (line_number, word) tokens for lemma/cluster scanning."""
    tokens: list[tuple[int, str]] = []
    for idx, line in cleaned_lines:
        for match in re.finditer(r"[A-Za-z0-9]+(?:[-’'][A-Za-z0-9]+)*", line):
            word = match.group(0).strip("-’'").lower()
            if word:
                tokens.append((idx, word))
    return tokens


def split_outside_parens(text: str) -> list[str]:
    """Split on '/' only when outside parentheses so '(she/he/they)' stays intact."""
    parts: list[str] = []
    buf: list[str] = []
    depth = 0
    for ch in text:
        if ch == "(":
            depth += 1
            buf.append(ch)
        elif ch == ")":
            depth = max(0, depth - 1)
            buf.append(ch)
        elif ch == "/" and depth == 0:
            parts.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
    parts.append("".join(buf))
    return parts


def compile_phrase_regex(phrase: str) -> re.Pattern[str]:
    """Compile a watchlist phrase into a word-boundary regex supporting '(a/b/c)' option groups."""
    tokens = re.split(r"(\([^()]+\))", phrase.strip())
    regex_parts: list[str] = []
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("(") and tok.endswith(")") and "/" in tok:
            alts = [re.escape(opt.strip()) for opt in tok[1:-1].split("/") if opt.strip()]
            regex_parts.append(r"(?:" + "|".join(alts) + r")")
        else:
            # Normalize internal whitespace to \s+
            escaped = re.escape(tok)
            escaped = re.sub(r"(?:\\\s)+", r"\\s+", escaped)
            regex_parts.append(escaped)
    pattern = r"(?<!\w)" + "".join(regex_parts) + r"(?!\w)"
    return re.compile(pattern, re.IGNORECASE)


INCOMPATIBLE_GENRE_PAIRS: list[tuple[str, str, str]] = [
    (
        "childrens",
        "romance",
        "Conflicting age-band and craft rules (children's relaxes repetition/Rule of Three; romance targets adult tropes/somatic tells).",
    ),
    (
        "childrens",
        "suspense",
        "Conflicting age-band rules (children's relaxes Rule of Three and workhorse clusters; suspense targets adult dread/horror pacing).",
    ),
    (
        "childrens",
        "intrigue",
        "Conflicting age-band/register rules (children's age-band voice vs. adult institutional/bureaucratic intrigue).",
    ),
]


def resolve_watchlist_paths(skill_dir: Path, genre_arg: str | None, baseline: bool = False) -> list[Path]:
    """Resolve core plus preferred (always-on) or explicitly requested optional genre packs."""
    refs_dir = skill_dir / "references"
    preferred_dir = refs_dir / "preferred"
    optional_dir = refs_dir / "optional"
    paths: list[Path] = []

    core_path = refs_dir / "watchlist-core.md"
    if core_path.exists():
        paths.append(core_path)
    elif (skill_dir / "watchlist.md").exists():
        paths.append(skill_dir / "watchlist.md")

    if not refs_dir.exists() or baseline:
        return paths

    if genre_arg is None or genre_arg.strip().lower() == "all":
        # Default: load preferred/ packs (plus any legacy top-level references/genre-*.md)
        seen_names: set[str] = set()
        for folder in (preferred_dir, refs_dir):
            if folder.exists():
                for candidate in sorted(folder.glob("genre-*.md")):
                    if candidate.name not in seen_names:
                        seen_names.add(candidate.name)
                        paths.append(candidate)
    elif genre_arg.strip().lower() != "core":
        requested = [g.strip().lower() for g in genre_arg.split(",") if g.strip()]
        for genre in requested:
            fname = f"genre-{genre}.md"
            for folder in (preferred_dir, optional_dir, refs_dir):
                candidate = folder / fname
                if candidate.exists():
                    paths.append(candidate)
                    break

    return paths


def check_genre_compatibility(watchlist_paths: list[Path]) -> list[str]:
    """Return human-readable warnings if incompatible genre packs are loaded together."""
    loaded_genres = {
        p.stem.removeprefix("genre-").lower()
        for p in watchlist_paths
        if p.stem.lower().startswith("genre-")
    }
    warnings: list[str] = []
    for g1, g2, reason in INCOMPATIBLE_GENRE_PAIRS:
        if g1 in loaded_genres and g2 in loaded_genres:
            warnings.append(f"'{g1}' + '{g2}': {reason}")
    return warnings


def parse_watchlists(watchlist_paths: list[Path]) -> dict[str, list]:
    """Parse bullet items under sections 1-4 across one or more watchlist Markdown files.

    - distinctive: list of lemma families (list[str])
    - workhorse: list of lemma families (list[str])
    - cliches / ai_tics: deduplicated list of phrase strings (editorial [X]/[Y] templates skipped)
    """
    sections: dict[str, list] = {
        "distinctive": [],
        "workhorse": [],
        "cliches": [],
        "ai_tics": [],
    }
    seen_phrases: dict[str, set[str]] = {"cliches": set(), "ai_tics": set()}

    for watchlist_path in watchlist_paths:
        if not watchlist_path.exists():
            continue

        current_key: str | None = None
        for line in watchlist_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("## "):
                low = line.lower()
                if "descriptors" in low:
                    current_key = "distinctive"
                elif "workhorse words" in low:
                    current_key = "workhorse"
                elif "clichés" in low or "cliches" in low:
                    current_key = "cliches"
                elif "ai writing tics" in low:
                    current_key = "ai_tics"
                else:
                    current_key = None
                continue

            item = line.strip()
            if not (current_key and item.startswith("- ")):
                continue

            body = item[2:].strip()
            # Strip trailing editorial fix/note parentheticals like '*(Fix: ...)*'
            body = re.sub(r"\*?\(\s*(?:Fix|Note|Exception|Caution)\s*:.*?\)\*?", "", body, flags=re.IGNORECASE).strip()
            # Strip leading category label prefixes like 'Named dread:' or 'Overused shipboard defaults:'
            if ":" in body:
                body = body.split(":", 1)[1].strip()

            raw_parts = split_outside_parens(body)
            expanded_parts: list[str] = []
            for part in raw_parts:
                p = part.strip()
                # Split plain comma-separated lists (e.g. 'sterile, clinical, utilitarian') when not bracketed/quoted
                if "," in p and "[" not in p and "]" not in p and '"' not in p:
                    expanded_parts.extend(seg.strip() for seg in p.split(","))
                else:
                    expanded_parts.append(p)

            # Normalize and skip editorial-only bracket templates like '[X]' or '[noun]'
            clean_parts = [
                p.strip("*`\"' ").lower()
                for p in expanded_parts
                if p.strip("*`\"' ") and "[" not in p and "]" not in p
            ]
            if not clean_parts:
                continue

            if current_key in ("distinctive", "workhorse"):
                sections[current_key].append(clean_parts)
            else:
                for phrase in clean_parts:
                    if phrase not in seen_phrases[current_key]:
                        seen_phrases[current_key].add(phrase)
                        sections[current_key].append(phrase)

    return sections


ARTIFACT_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("escaped_punctuation", re.compile(r"\\[!|~_<>]")),
    ("bracketed_citation", re.compile(r"\[\d+(?:\s*[-–,]\s*\d+)*\](?!\()")),
    ("template_tag", re.compile(r"\{\{[A-Z_]+:[^}]*\}\}")),
]


def detect_export_artifacts(raw_text: str) -> list[dict]:
    """Detect stray Markdown/Google-Docs export escapes, leaked numeric citations, or template tags."""
    hits: list[dict] = []
    in_frontmatter = False
    in_code_block = False

    for idx, raw_line in enumerate(raw_text.splitlines(), start=1):
        stripped = raw_line.strip()
        if idx == 1 and stripped == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
            continue
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue

        # Ignore <<...>> author placeholders when checking for stray escapes
        scrubbed = re.sub(r"<<.*?>>", " ", raw_line)
        for kind, pattern in ARTIFACT_PATTERNS:
            found = pattern.findall(scrubbed)
            if found:
                hits.append({
                    "kind": kind,
                    "line": idx,
                    "tokens": found,
                    "excerpt": stripped[:140],
                })
    return hits


EM_DASH_PATTERN = re.compile(r"—|(?<!-)--(?!-)")

QUOTED_SPAN_RE = re.compile(r'"[^"]*"|\u201c[^\u201d]*\u201d')

FILTER_CONSTRUCTION_RE = re.compile(
    r"\b(?:"
    r"(?:i|he|she|they|we)\s+(?:could\s+(?:see|hear|feel|smell|taste)|saw|heard|felt|noticed|realized|watched|wondered|knew\s+that|thought\s+that)"
    r"|[A-Z][a-z]{1,20}\s+(?:could\s+(?:see|hear|feel|smell|taste)|noticed|realized|watched|wondered)"
    r")\b",
    re.IGNORECASE,
)

SPEECH_VERBS_PAT = (
    r"said|asked|replied|answered|whispered|murmured|muttered|shouted|snapped|"
    r"called|added|warned|insisted|admitted|agreed|sighed|groaned|laughed|continued"
)
ADVERB_TAG_AFTER_RE = re.compile(rf"\b({SPEECH_VERBS_PAT})\s+([a-z]{{4,}}ly)\b", re.IGNORECASE)
ADVERB_TAG_BEFORE_RE = re.compile(rf"\b([a-z]{{4,}}ly)\s+({SPEECH_VERBS_PAT})\b", re.IGNORECASE)
NON_ADVERB_LY = {
    "only", "early", "family", "reply", "belly", "ally", "bully", "holy",
    "lonely", "friendly", "likely", "unlikely", "daily", "weekly", "monthly",
    "yearly", "ugly", "silly", "chilly", "deadly", "costly", "orderly",
    "timely", "lovely", "lively", "hardly", "barely", "rarely", "nearly",
}

ABBREV_PROTECT_RE = re.compile(
    r"\b(?:Mr|Mrs|Ms|Dr|Prof|Lt|Capt|Cmdr|Col|Gen|Sgt|St|vs|etc)\.",
    re.IGNORECASE,
)

DATELINE_PRONOUN_RE = re.compile(r"\b(?:i|he|she|we|they|you|me|him|her|us|them|my|his|our|their|your)\b", re.IGNORECASE)

TIGHT_ECHO_WINDOW_WORDS = 25
TIGHT_ECHO_STOPWORDS = {
    "that", "this", "these", "those", "with", "from", "into", "onto", "upon",
    "over", "under", "after", "before", "about", "against", "between", "through",
    "during", "without", "within", "along", "across", "behind", "beyond", "around",
    "near", "down", "back", "away", "here", "there", "where", "when", "while",
    "what", "which", "who", "whom", "whose", "were", "been", "being", "have",
    "having", "does", "doing", "done", "will", "would", "shall", "should",
    "could", "might", "must", "need", "dare", "used", "they", "them", "their",
    "theirs", "themselves", "your", "yours", "yourself", "yourselves", "ours",
    "ourselves", "himself", "herself", "itself", "each", "every", "either",
    "neither", "both", "some", "any", "most", "more", "less", "many", "much",
    "such", "other", "another", "same", "only", "very", "just", "even",
    "still", "also", "then", "than", "once", "ever", "never", "always", "often",
    "again", "already", "almost", "enough", "quite", "rather", "though", "although",
    "because", "since", "unless", "until", "whether", "like", "make", "made",
    "take", "took", "taken", "come", "came", "went", "gone", "know", "knew",
    "known", "think", "thought", "said", "asked",
}


def detect_filter_candidates(cleaned_lines: list[tuple[int, str]], raw_lines: list[str]) -> list[dict]:
    """Detect candidate POV filter constructions outside quoted dialogue."""
    hits: list[dict] = []
    for ln, _ in cleaned_lines:
        raw = raw_lines[ln - 1]
        unquoted = QUOTED_SPAN_RE.sub(" ", raw)
        for m in FILTER_CONSTRUCTION_RE.finditer(unquoted):
            phrase = re.sub(r"\s+", " ", m.group(0)).strip()
            hits.append({
                "line": ln,
                "matched": phrase,
                "excerpt": raw.strip()[:140],
            })
    return hits


def detect_adverbial_dialogue_tags(cleaned_lines: list[tuple[int, str]], raw_lines: list[str]) -> list[dict]:
    """Detect '-ly' adverbial dialogue tags adjacent to quoted speech."""
    hits: list[dict] = []
    for ln, _ in cleaned_lines:
        raw = raw_lines[ln - 1]
        if not any(q in raw for q in ('"', "\u201c", "\u201d")):
            continue
        unquoted = QUOTED_SPAN_RE.sub(" ", raw)
        seen_spans: set[tuple[int, int]] = set()
        for regex, adv_group in ((ADVERB_TAG_AFTER_RE, 2), (ADVERB_TAG_BEFORE_RE, 1)):
            for m in regex.finditer(unquoted):
                adv = m.group(adv_group).lower()
                if adv in NON_ADVERB_LY or m.span() in seen_spans:
                    continue
                seen_spans.add(m.span())
                hits.append({
                    "line": ln,
                    "tag": re.sub(r"\s+", " ", m.group(0)).strip(),
                    "adverb": adv,
                    "excerpt": raw.strip()[:140],
                })
    return hits


def analyze_sentence_cadence(raw_text: str) -> dict:
    """Measure sentence-length variance and detect monotone or staccato runs."""
    sentences: list[tuple[int, int, bool]] = []  # (line_no, word_count, has_dialogue)
    in_frontmatter = False
    in_code_block = False

    for idx, raw_line in enumerate(raw_text.splitlines(), start=1):
        stripped = raw_line.strip()
        if idx == 1 and stripped == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
            continue
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            continue
        if (
            in_code_block
            or not stripped
            or stripped.startswith("#")
            or re.match(r"^[-*_]{3,}$", stripped)
            or (stripped.startswith("<!--") and stripped.endswith("-->"))
        ):
            continue

        has_quote = any(q in stripped for q in ('"', "\u201c", "\u201d"))
        scrubbed = ABBREV_PROTECT_RE.sub(lambda m: m.group(0)[:-1] + "<DOT>", stripped)
        scrubbed = re.sub(r"[*_~`|]+", "", scrubbed)
        parts = re.split(r"(?<=[.!?])[\"\u201d')]*\s+", scrubbed)
        for part in parts:
            words = [tok for tok in part.split() if re.search(r"[A-Za-z0-9]", tok)]
            if words:
                sentences.append((idx, len(words), has_quote))

    if not sentences:
        return {
            "sentence_count": 0,
            "avg_words": 0.0,
            "stdev_words": 0.0,
            "monotone_runs": [],
            "staccato_runs": [],
        }

    lengths = [wc for _, wc, _ in sentences]
    avg = sum(lengths) / len(lengths)
    variance = sum((wc - avg) ** 2 for wc in lengths) / len(lengths)
    stdev = math.sqrt(variance)

    # Staccato runs: 4+ consecutive very short sentences (<= 5 words each) outside dialogue lines
    staccato_runs: list[dict] = []
    i = 0
    while i < len(sentences):
        if sentences[i][1] <= 5 and not sentences[i][2]:
            j = i + 1
            while j < len(sentences) and sentences[j][1] <= 5 and not sentences[j][2]:
                j += 1
            if j - i >= 4:
                staccato_runs.append({
                    "sentence_count": j - i,
                    "lines": [sentences[i][0], sentences[j - 1][0]],
                    "lengths": [sentences[k][1] for k in range(i, j)],
                })
            i = j
        else:
            i += 1

    # Monotone runs: 5+ consecutive non-dialogue sentences (>= 7 words) all within a tight <= 3-word spread
    monotone_runs: list[dict] = []
    i = 0
    while i < len(sentences):
        if sentences[i][1] >= 7 and not sentences[i][2]:
            j = i + 1
            window_lens = [sentences[i][1]]
            while j < len(sentences) and sentences[j][1] >= 7 and not sentences[j][2]:
                cand_lens = window_lens + [sentences[j][1]]
                if max(cand_lens) - min(cand_lens) <= 3:
                    window_lens = cand_lens
                    j += 1
                else:
                    break
            if j - i >= 5:
                monotone_runs.append({
                    "sentence_count": j - i,
                    "lines": [sentences[i][0], sentences[j - 1][0]],
                    "lengths": window_lens,
                })
            i = j if j - i >= 5 else i + 1
        else:
            i += 1

    return {
        "sentence_count": len(sentences),
        "avg_words": round(avg, 1),
        "stdev_words": round(stdev, 1),
        "monotone_runs": monotone_runs,
        "staccato_runs": staccato_runs,
    }


def _is_standalone_dateline_header(stripped: str) -> bool:
    """Return True for short standalone italicized location/dateline headers (e.g. '*Aboard Ark 04 — Ganymede*')."""
    if not re.match(r"^(?:\*[^*]+\*|_[^_]+_)$", stripped):
        return False
    inner = stripped[1:-1].strip()
    if not inner or any(q in inner for q in ('"', "\u201c", "\u201d")) or inner.endswith(("?", "!")):
        return False
    words = inner.split()
    if len(words) > 25 or DATELINE_PRONOUN_RE.search(inner):
        return False
    return True


def detect_em_dashes(raw_text: str) -> list[dict]:
    """Detect every em-dash ('—') or double-hyphen dash ('--') outside frontmatter, code blocks, headings, and scene datelines."""
    hits: list[dict] = []
    in_frontmatter = False
    in_code_block = False
    at_scene_top = True

    for idx, raw_line in enumerate(raw_text.splitlines(), start=1):
        stripped = raw_line.strip()
        if idx == 1 and stripped == "---":
            in_frontmatter = True
            continue
        if in_frontmatter:
            if stripped == "---":
                in_frontmatter = False
                at_scene_top = True
            continue
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block or not stripped:
            continue
        if stripped.startswith("<!--") and stripped.endswith("-->"):
            continue
        if stripped.startswith("#") or re.match(r"^[-*_]{3,}$", stripped):
            at_scene_top = True
            continue
        if at_scene_top and _is_standalone_dateline_header(stripped):
            continue
        at_scene_top = False

        found = EM_DASH_PATTERN.findall(raw_line)
        if found:
            hits.append({
                "line": idx,
                "count": len(found),
                "excerpt": stripped[:140],
            })
    return hits


def detect_tight_echo_candidates(
    cleaned_lines: list[tuple[int, str]],
    raw_lines: list[str],
    excluded_terms: set[str],
    window_words: int = TIGHT_ECHO_WINDOW_WORDS,
) -> list[dict]:
    """Detect non-stopword content words (>=4 chars) repeated within a tight narration window outside dialogue."""
    narration_tokens: list[tuple[int, str]] = []
    has_lowercase: set[str] = set()
    has_midsentence_cap: set[str] = set()

    for ln, _ in cleaned_lines:
        raw = raw_lines[ln - 1]
        if raw.lstrip().startswith("#"):
            continue
        unquoted = QUOTED_SPAN_RE.sub(" ", raw)
        unquoted = re.sub(r"<<.*?>>|<[^>]+>", " ", unquoted)
        unquoted = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", unquoted)
        unquoted = re.sub(r"[*_~`|]+", " ", unquoted)

        for m in re.finditer(r"[A-Za-z0-9]+(?:[-’'][A-Za-z0-9]+)*", unquoted):
            surface = m.group(0).strip("-’'")
            if not surface:
                continue
            low = surface.lower()
            if surface[0].islower():
                has_lowercase.add(low)
            elif surface[0].isupper():
                prefix = unquoted[: m.start()].rstrip()
                if prefix and not prefix.endswith((".", "!", "?", ":", "—", "-")):
                    has_midsentence_cap.add(low)
            narration_tokens.append((ln, low))

    proper_nouns = has_midsentence_cap - has_lowercase
    positions_by_word: dict[str, list[tuple[int, int]]] = {}
    for idx, (ln, word) in enumerate(narration_tokens):
        if (
            len(word) < 4
            or word.isdigit()
            or word in TIGHT_ECHO_STOPWORDS
            or word in excluded_terms
            or word in proper_nouns
        ):
            continue
        positions_by_word.setdefault(word, []).append((idx, ln))

    candidates: list[dict] = []
    for word, occ in positions_by_word.items():
        if len(occ) < 2:
            continue
        i = 0
        while i < len(occ):
            group = [occ[i]]
            j = i + 1
            while j < len(occ) and (occ[j][0] - group[-1][0]) <= window_words:
                group.append(occ[j])
                j += 1
            if len(group) >= 2:
                candidates.append({
                    "word": word,
                    "count": len(group),
                    "prose_word_span": group[-1][0] - group[0][0],
                    "lines": [ln for _, ln in group],
                })
            i = j if len(group) >= 2 else i + 1

    candidates.sort(key=lambda c: (c["lines"][0], c["prose_word_span"], c["word"]))
    return candidates


def analyze_file(
    file_path: Path,
    watchlist: dict[str, list],
    cluster_window: int = 160,
    no_em_dash: bool = False,
) -> dict:
    raw_text = file_path.read_text(encoding="utf-8")
    lines = raw_text.splitlines()
    cleaned_lines = strip_markdown_lines(raw_text)
    publisher_wc = count_publisher_words(cleaned_lines)
    prose_tokens = extract_prose_word_tokens(cleaned_lines)

    # Map normalized word -> list of (prose_token_idx, line_no)
    positions_by_word: dict[str, list[tuple[int, int]]] = {}
    for token_idx, (line_no, word) in enumerate(prose_tokens):
        positions_by_word.setdefault(word, []).append((token_idx, line_no))

    # Distinctive descriptors (track ALL occurrences for cross-chapter comparison; flag 2+ within file)
    distinctive_all: dict[str, list[dict]] = {}
    distinctive_repeats = []
    for family in watchlist["distinctive"]:
        label = " / ".join(family)
        matches = []
        seen_lines: set[int] = set()
        for term in family:
            pattern = compile_phrase_regex(term)
            for ln, txt in cleaned_lines:
                if pattern.search(txt) and ln not in seen_lines:
                    seen_lines.add(ln)
                    matches.append({"line": ln, "matched": term, "excerpt": lines[ln - 1].strip()[:140]})
        matches.sort(key=lambda m: m["line"])
        if matches:
            distinctive_all[label] = matches
        if len(matches) >= 2:
            distinctive_repeats.append({"term": label, "count": len(matches), "matches": matches})

    # Workhorse clusters (grouped by lemma family so e.g. 'held' + 'holding' cluster together)
    cluster_hits = []
    for family in watchlist["workhorse"]:
        label = " / ".join(family)
        occ: list[tuple[int, int]] = []
        for term in family:
            occ.extend(positions_by_word.get(term, []))
        occ.sort(key=lambda x: x[0])
        if len(occ) < 2:
            continue

        clusters = []
        i = 0
        while i < len(occ):
            group = [occ[i]]
            j = i + 1
            while j < len(occ) and (occ[j][0] - group[-1][0]) <= cluster_window:
                group.append(occ[j])
                j += 1
            if len(group) >= 2:
                span_words = group[-1][0] - group[0][0]
                clusters.append({
                    "count": len(group),
                    "prose_word_span": span_words,
                    "lines": [ln for _, ln in group],
                    "excerpts": [lines[ln - 1].strip()[:120] for _, ln in group],
                })
            i = j if len(group) >= 2 else i + 1
        if clusters:
            cluster_hits.append({"term": label, "total_count": len(occ), "clusters": clusters})

    # Cliché and AI tic phrase matches (word-boundary regex with pronoun group support)
    phrase_hits = []
    for category in ("cliches", "ai_tics"):
        for phrase in watchlist[category]:
            pattern = compile_phrase_regex(phrase)
            found_lines = []
            for ln, txt in cleaned_lines:
                if pattern.search(txt):
                    found_lines.append({"line": ln, "excerpt": lines[ln - 1].strip()[:140]})
            if found_lines:
                phrase_hits.append({
                    "category": category,
                    "phrase": phrase,
                    "count": len(found_lines),
                    "matches": found_lines,
                })

    watchlist_single_terms = {
        term
        for key in ("distinctive", "workhorse")
        for family in watchlist[key]
        for term in family
        if " " not in term
    }
    artifact_hits = detect_export_artifacts(raw_text)
    em_dash_hits = detect_em_dashes(raw_text) if no_em_dash else []
    tight_echo_hits = detect_tight_echo_candidates(cleaned_lines, lines, watchlist_single_terms)
    filter_hits = detect_filter_candidates(cleaned_lines, lines)
    adverb_tag_hits = detect_adverbial_dialogue_tags(cleaned_lines, lines)
    cadence_stats = analyze_sentence_cadence(raw_text)

    result = {
        "file": str(file_path),
        "publisher_word_count": publisher_wc,
        "cluster_window_words": cluster_window,
        "distinctive_repeats": distinctive_repeats,
        "distinctive_all": distinctive_all,
        "workhorse_clusters": cluster_hits,
        "tight_echo_candidates": tight_echo_hits,
        "phrase_matches": phrase_hits,
        "filter_candidates": filter_hits,
        "adverbial_dialogue_tags": adverb_tag_hits,
        "sentence_cadence": cadence_stats,
        "export_artifacts": artifact_hits,
    }
    if no_em_dash:
        result["em_dash_hits"] = em_dash_hits
    return result


EXCLUDED_GUIDE_DIRS = {
    "node_modules",
    "archive",
    "archives",
    "backup",
    "backups",
    "inbox",
    "trash",
    "tmp",
    "temp",
    "draft",
    "drafts",
    "final",
    "finals",
    "outline",
    "outlines",
    "chapter",
    "chapters",
    "manuscript",
    "scenes",
    "scripts",
    "venv",
    "env",
}
TIER1_GUIDE_TOKENS = {"voice", "voices", "style", "tone", "register", "dialogue", "lexicon"}
TIER2_GUIDE_TOKENS = {"character", "characters", "cast", "persona", "personas", "dramatis"}
SKIP_GUIDE_STEMS = {"readme", "changelog", "license", "install", "agents", "claude", "gemini", "skill"}


def find_project_root(targets: list[Path]) -> Path:
    """Locate the active project root from target paths or CWD without climbing into Path.home()."""
    cwd = Path.cwd().resolve()
    home = Path.home().resolve()
    start_dir = cwd
    for t in targets:
        resolved = t.resolve()
        if resolved.exists():
            start_dir = resolved if resolved.is_dir() else resolved.parent
            break

    for candidate in (start_dir, *start_dir.parents):
        if candidate == home or candidate.parent == candidate:
            break
        if any((candidate / marker).exists() for marker in (".git", ".agents", "AGENTS.md", "CLAUDE.md", ".fiction-lint.json")):
            return candidate
        if candidate == cwd:
            return cwd
    return start_dir


def discover_voice_guides(project_root: Path, explicit_guides: list[Path] | None = None) -> list[str]:
    """Auto-detect project character voice / style guides without assuming any naming prefix."""
    if explicit_guides:
        out: list[str] = []
        for g in explicit_guides:
            resolved = g.resolve()
            if resolved.exists():
                try:
                    out.append(resolved.relative_to(project_root).as_posix())
                except ValueError:
                    out.append(resolved.as_posix())
        return out

    tier1: list[str] = []
    tier2: list[str] = []

    for root, dirs, files in os.walk(project_root):
        # Prune hidden, manuscript, archive, inbox, and spoiler/vault folders in-place
        dirs[:] = [
            d
            for d in dirs
            if not d.startswith((".", "_"))
            and d.lower() not in EXCLUDED_GUIDE_DIRS
            and not any(tok in d.lower() for tok in ("spoiler", "future", "vault"))
        ]

        for fname in files:
            fpath = Path(root) / fname
            if fpath.suffix.lower() not in (".md", ".txt"):
                continue
            stem_low = fpath.stem.lower()
            if stem_low in SKIP_GUIDE_STEMS or any(tok in stem_low for tok in ("state_log", "triage", "audit")):
                continue
            tokens = set(re.split(r"[^a-z0-9]+", stem_low))
            rel = fpath.resolve().relative_to(project_root).as_posix()
            if tokens & TIER1_GUIDE_TOKENS:
                tier1.append(rel)
            elif tokens & TIER2_GUIDE_TOKENS:
                tier2.append(rel)

    if tier1:
        return sorted(tier1)[:4]
    return sorted(tier2)[:3]


def find_cross_chapter_echoes(results: list[dict]) -> list[dict]:
    """Return distinctive descriptor families appearing in 2+ scanned files."""
    if len(results) < 2:
        return []
    by_term: dict[str, list[dict]] = {}
    for res in results:
        for term, matches in res["distinctive_all"].items():
            by_term.setdefault(term, []).append({
                "file": res["file"],
                "lines": [m["line"] for m in matches],
            })
    echoes = []
    for term, occurrences in sorted(by_term.items()):
        if len(occurrences) >= 2:
            echoes.append({"term": term, "files": occurrences})
    return echoes


CONFIG_FILENAME = ".fiction-lint.json"


def load_project_config(project_root: Path, skill_dir: Path) -> tuple[dict, str | None, str | None]:
    """Load optional .fiction-lint.json from project root (or config.json in skill_dir) without crashing on syntax typos."""
    candidates = [project_root / CONFIG_FILENAME, skill_dir / "config.json"]
    for cfg_path in candidates:
        if not cfg_path.exists():
            continue
        try:
            data = json.loads(cfg_path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                return (
                    {},
                    None,
                    f"{cfg_path.name} must contain a JSON object ({{...}}) — using built-in defaults. Run --init --force to reset.",
                )
            try:
                label = cfg_path.resolve().relative_to(project_root).as_posix()
            except ValueError:
                label = cfg_path.as_posix()
            return data, label, None
        except json.JSONDecodeError as exc:
            return (
                {},
                None,
                f"Could not parse {cfg_path.name} ({exc.msg} at line {exc.lineno}) — using built-in defaults. Run --init --force to reset.",
            )
        except OSError as exc:
            return ({}, None, f"Could not read {cfg_path.name} ({exc}) — using built-in defaults.")
    return {}, None, None


def write_starter_config(
    project_root: Path,
    skill_dir: Path,
    args: argparse.Namespace,
    force: bool = False,
) -> tuple[bool, Path, str]:
    """Create or reset <project_root>/.fiction-lint.json non-interactively."""
    cfg_path = project_root / CONFIG_FILENAME
    if cfg_path.exists() and not force:
        return (
            False,
            cfg_path,
            f"Config already exists at {cfg_path} (pass --init --force to overwrite/reset).",
        )

    discovered_guides = discover_voice_guides(project_root, args.voice_guide)
    preferred_dir = skill_dir / "references" / "preferred"
    preferred_packs = (
        [p.stem.removeprefix("genre-") for p in sorted(preferred_dir.glob("genre-*.md"))]
        if preferred_dir.exists()
        else []
    )

    default_genre = args.genre if args.genre is not None else (",".join(preferred_packs) if preferred_packs else "all")
    if len(discovered_guides) == 1:
        default_guide: str | list[str] | None = discovered_guides[0]
    elif len(discovered_guides) > 1:
        default_guide = discovered_guides
    else:
        default_guide = None

    starter = {
        "genre": default_genre,
        "baseline": bool(args.baseline),
        "no_em_dash": bool(args.no_em_dash),
        "cluster_window": args.cluster_window if args.cluster_window is not None else 160,
        "voice_guide": default_guide,
    }
    cfg_path.write_text(json.dumps(starter, indent=2) + "\n", encoding="utf-8")
    return True, cfg_path, f"Initialized {CONFIG_FILENAME} at {cfg_path}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan Markdown fiction drafts for word counts, clusters, clichés, and AI tics.")
    parser.add_argument("targets", nargs="*", type=Path, help="One or more .md files or directories of .md files")
    parser.add_argument("--cluster-window", type=int, default=None, help="Prose-word window for workhorse clusters (default: 160)")
    parser.add_argument(
        "--genre",
        type=str,
        default=None,
        help="Genre packs to load: 'all' (default: references/preferred/), 'core' (baseline only), or comma-separated names (e.g. 'scifi,suspense')",
    )
    parser.add_argument(
        "--baseline",
        action="store_true",
        help="Temporarily ignore references/preferred/ and scan using watchlist-core.md only",
    )
    parser.add_argument(
        "--voice-guide",
        action="append",
        type=Path,
        default=None,
        help="Explicit path to a character voice or style guide (overrides auto-discovery; repeatable)",
    )
    parser.add_argument(
        "--no-em-dash",
        action="store_true",
        help="Strict mode: flag every em-dash ('—') or double-hyphen dash ('--') with exact line numbers",
    )
    parser.add_argument(
        "--init",
        action="store_true",
        help="Create a starter .fiction-lint.json in the project root (combine with flags like --no-em-dash or --genre to pre-populate)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Used with --init to overwrite/reset an existing .fiction-lint.json",
    )
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    skill_dir = Path(__file__).resolve().parent.parent
    project_root = find_project_root(args.targets)

    if args.init:
        _, _, msg = write_starter_config(project_root, skill_dir, args, force=args.force)
        if not args.json:
            print(msg)
        if not args.targets:
            if args.json:
                print(json.dumps({"init_message": msg}, indent=2))
            return 0

    if not args.targets:
        parser.error("the following arguments are required: targets (or pass --init to create .fiction-lint.json)")

    cfg, cfg_label, cfg_warning = load_project_config(project_root, skill_dir)

    # Precedence: CLI flag > .fiction-lint.json > built-in defaults
    raw_cfg_genre = cfg.get("genre")
    if isinstance(raw_cfg_genre, list):
        cfg_genre = ",".join(str(x).strip() for x in raw_cfg_genre if str(x).strip())
    elif isinstance(raw_cfg_genre, str) and raw_cfg_genre.strip():
        cfg_genre = raw_cfg_genre.strip()
    else:
        cfg_genre = "all"
    effective_genre = args.genre if args.genre is not None else cfg_genre

    effective_baseline = args.baseline or (args.genre is None and bool(cfg.get("baseline", False)))
    effective_no_em_dash = args.no_em_dash or bool(cfg.get("no_em_dash", False))

    cfg_window = cfg.get("cluster_window", 160)
    try:
        parsed_cfg_window = int(cfg_window)
    except (TypeError, ValueError):
        parsed_cfg_window = 160
    effective_window = args.cluster_window if args.cluster_window is not None else parsed_cfg_window

    effective_guide_args: list[Path] | None = args.voice_guide
    if effective_guide_args is None and cfg.get("voice_guide"):
        raw_vg = cfg["voice_guide"]
        vg_list = raw_vg if isinstance(raw_vg, list) else [raw_vg]
        effective_guide_args = [
            (Path(p) if Path(p).is_absolute() else project_root / str(p))
            for p in vg_list
            if str(p).strip()
        ]

    watchlist_paths = resolve_watchlist_paths(skill_dir, effective_genre, effective_baseline)
    genre_warnings = check_genre_compatibility(watchlist_paths)
    watchlist = parse_watchlists(watchlist_paths)
    voice_guides = discover_voice_guides(project_root, effective_guide_args)

    files: list[Path] = []
    for target in args.targets:
        if target.is_file():
            files.append(target)
        elif target.is_dir():
            files.extend(sorted(target.rglob("*.md")))

    for f in files:
        if f.exists() and is_binary_file(f):
            print(
                f"Error: '{f}' is a binary or Word document, not plain text or Markdown. "
                "Export or paste one chapter at a time as .md or .txt before scanning.",
                file=sys.stderr,
            )
            return 2

    results = [analyze_file(f, watchlist, effective_window, effective_no_em_dash) for f in files if f.exists()]
    cross_echoes = find_cross_chapter_echoes(results)

    if args.json:
        print(
            json.dumps(
                {
                    "config_loaded": cfg_label,
                    "config_warning": cfg_warning,
                    "active_options": {
                        "genre": effective_genre,
                        "baseline": effective_baseline,
                        "no_em_dash": effective_no_em_dash,
                        "cluster_window": effective_window,
                    },
                    "watchlists_loaded": [p.name for p in watchlist_paths],
                    "genre_warnings": genre_warnings,
                    "detected_voice_guides": voice_guides,
                    "files": results,
                    "cross_chapter_echoes": cross_echoes,
                },
                indent=2,
            )
        )
        return 0

    if cfg_warning:
        print(f"Config Warning: {cfg_warning}")
    if cfg_label:
        print(
            f"Config Loaded: {cfg_label} "
            f"(genre={effective_genre}, cluster_window={effective_window}, no_em_dash={effective_no_em_dash})"
        )
    else:
        print("Config Loaded: none (defaults active; pass --init or ask to 'set up fiction-lint' to save project defaults)")
    print(f"Watchlists Loaded: {', '.join(p.name for p in watchlist_paths)}")
    for warn in genre_warnings:
        print(f"Genre Compatibility Warning: {warn}")
    guides_label = ", ".join(voice_guides) if voice_guides else "none (infer character voice from draft text)"
    print(f"Detected Voice / Style Guides: {guides_label}")
    print("-" * 60)

    for res in results:
        print(f"File: {res['file']}")
        print(f"Publisher Word Count: {res['publisher_word_count']} (cluster window: {res['cluster_window_words']} prose words)")
        if res["publisher_word_count"] > 6000:
            print(
                f"Warning: {res['publisher_word_count']:,} words detected. "
                "For best results, audit one chapter (1,000-5,000 words) at a time."
            )
        print(f"Distinctive Repeats (2+): {len(res['distinctive_repeats'])}")
        for item in res["distinctive_repeats"]:
            lns = ", ".join(str(m["line"]) for m in item["matches"])
            print(f"  - '{item['term']}' x{item['count']} (lines: {lns})")
        print(f"Workhorse Clusters: {len(res['workhorse_clusters'])}")
        for item in res["workhorse_clusters"]:
            for cl in item["clusters"]:
                print(
                    f"  - '{item['term']}' x{cl['count']} within {cl['prose_word_span']} prose words "
                    f"(lines: {', '.join(str(x) for x in cl['lines'])})"
                )
        echo_hits = res.get("tight_echo_candidates", [])
        print(f"Candidate Tight-Window Echoes (<={TIGHT_ECHO_WINDOW_WORDS} prose words, outside dialogue): {len(echo_hits)}")
        if echo_hits:
            preview = ", ".join(
                f"'{h['word']}' x{h['count']} ({h['prose_word_span']}w, L{', L'.join(str(x) for x in dict.fromkeys(h['lines']))})"
                for h in echo_hits[:15]
            )
            suffix = f" ... (+{len(echo_hits) - 15} more)" if len(echo_hits) > 15 else ""
            print(f"  - {preview}{suffix}")
        print(f"Cliché / AI Tic Matches: {len(res['phrase_matches'])}")
        for item in res["phrase_matches"]:
            lns = ", ".join(str(m["line"]) for m in item["matches"])
            print(f"  - [{item['category']}] '{item['phrase']}' x{item['count']} (lines: {lns})")
        print(f"Stray Export / AI Artifacts: {len(res['export_artifacts'])}")
        for item in res["export_artifacts"]:
            toks = ", ".join(item["tokens"])
            print(f"  - [{item['kind']}] {toks} (line: {item['line']})")
        f_hits = res.get("filter_candidates", [])
        print(f"Candidate Filter Constructions (outside dialogue): {len(f_hits)}")
        if f_hits:
            preview = ", ".join(f"'{h['matched']}' (L{h['line']})" for h in f_hits[:12])
            suffix = f" ... (+{len(f_hits) - 12} more)" if len(f_hits) > 12 else ""
            print(f"  - {preview}{suffix}")
        adv_hits = res.get("adverbial_dialogue_tags", [])
        print(f"Candidate '-ly' Dialogue Tags: {len(adv_hits)}")
        if adv_hits:
            preview = ", ".join(f"'{h['tag']}' (L{h['line']})" for h in adv_hits[:12])
            suffix = f" ... (+{len(adv_hits) - 12} more)" if len(adv_hits) > 12 else ""
            print(f"  - {preview}{suffix}")
        cad = res.get("sentence_cadence", {})
        print(
            f"Sentence Cadence: {cad.get('sentence_count', 0)} sentences "
            f"(avg {cad.get('avg_words', 0.0)} words, stdev {cad.get('stdev_words', 0.0)})"
        )
        for run in cad.get("monotone_runs", []):
            print(
                f"  - [monotone_run] {run['sentence_count']} consecutive similar-length narration sentences "
                f"(L{run['lines'][0]}-L{run['lines'][1]}, word counts: {run['lengths']})"
            )
        for run in cad.get("staccato_runs", []):
            print(
                f"  - [staccato_run] {run['sentence_count']} consecutive <=5-word narration sentences "
                f"(L{run['lines'][0]}-L{run['lines'][1]}, word counts: {run['lengths']})"
            )
        if effective_no_em_dash:
            em_hits = res.get("em_dash_hits", [])
            total_em = sum(item["count"] for item in em_hits)
            print(f"Em-Dash Hits (--no-em-dash): {total_em}")
            for item in em_hits:
                print(f"  - x{item['count']} (line: {item['line']})")
        print("-" * 60)

    if len(results) >= 2:
        print(f"Cross-Chapter Distinctive Echoes: {len(cross_echoes)}")
        for echo in cross_echoes:
            summary = "; ".join(f"{Path(f['file']).name} (L{', '.join(map(str, f['lines']))})" for f in echo["files"])
            print(f"  - '{echo['term']}': {summary}")
        print("-" * 60)

    return 0


if __name__ == "__main__":
    sys.exit(main())
