#!/usr/bin/env python3
"""Read-only pacing scanner for fiction drafts (standard library only, Python 3.9+).

Reports candidate double-delivery echoes, long narration runs, stacked
inventory sentences, and oversized narration blocks, with line numbers.
Never writes or modifies any file. Findings are candidates for editorial review.
"""
import argparse
import json
import os
import re
import sys

BINARY_EXTS = {".docx", ".doc", ".pdf", ".rtf", ".odt", ".epub", ".zip"}

STOP = set("""about above after again against along also among around because before behind below
beneath beside between beyond could during either every except first from have having into itself
just might more most much must never only other over perhaps quite rather said should since some
still such than that their them then there these they this those though through under until upon
very were what when where whether which while whose will with within without would your""".split())

NUMBER_WORDS = set("""one two three four five six seven eight nine ten eleven twelve twenty thirty forty
fifty sixty hundred thousand million half dozen""".split())

INVENTORY = re.compile(
    r"^\s*(there (was|were|stood|lay|hung)|an? [\w' -]{1,40}? (sat|stood|hung|lay|rested|leaned)\b)",
    re.I,
)

DATELINE_PRONOUN_RE = re.compile(
    r"\b(?:i|he|she|we|they|you|me|him|her|us|them|my|his|our|their|your)\b",
    re.I,
)


def _is_standalone_dateline_header(stripped):
    """Return True for short standalone italicized scene-top dateline/location headers."""
    if not re.fullmatch(r"(?:\*[^*]+\*|_[^_]+_)", stripped):
        return False
    inner = stripped[1:-1].strip()
    if not inner or any(q in inner for q in ('"', "\u201c", "\u201d")) or inner.endswith(("?", "!")):
        return False
    if len(inner.split()) > 25 or DATELINE_PRONOUN_RE.search(inner):
        return False
    return True


def is_binary_file(path):
    if os.path.splitext(path)[1].lower() in BINARY_EXTS:
        return True
    with open(path, "rb") as fh:
        head = fh.read(4096)
    return b"\x00" in head or head.startswith(b"PK\x03\x04")


def detect_story_state(target_path):
    """Walk up to 4 parent directories for a valid, read-only story-state.json.

    Fails open silently (returns None) if missing, unreadable, malformed JSON,
    or an unrelated JSON file without story-state keys—so Free users without
    Plus skills never hit errors or false detections.
    """
    cur = os.path.abspath(os.path.dirname(target_path) or ".")
    for _ in range(5):
        cand = os.path.join(cur, "story-state.json")
        if os.path.isfile(cand):
            try:
                with open(cand, encoding="utf-8-sig") as fh:
                    data = json.load(fh)
                if isinstance(data, dict) and ("scenes" in data or "characters" in data):
                    return cand
            except (OSError, ValueError):
                return None
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    return None


def read_paragraphs(path):
    paras, buf, start = [], [], None
    at_scene_top = True
    with open(path, encoding="utf-8", errors="replace") as fh:
        for n, raw in enumerate(fh, 1):
            line = raw.rstrip("\n")
            s = line.strip()
            is_heading_or_rule = s.startswith("#") or bool(re.fullmatch(r"[-*_]{3,}", s))
            is_dateline = not buf and at_scene_top and _is_standalone_dateline_header(s)
            is_break = not s or is_heading_or_rule or is_dateline
            if is_heading_or_rule:
                at_scene_top = True
            if not is_break:
                if start is None:
                    start = n
                buf.append(s)
                at_scene_top = False
            elif buf:
                paras.append((start, n - 1, " ".join(buf)))
                buf, start = [], None
        if buf:
            paras.append((start, n, " ".join(buf)))
    return paras


def kind(text):
    if text.startswith(">") or "`" in text or (text.startswith("[") and "]" in text):
        return "inworld"
    if re.search(r'["\u201c][^"\u201d]{2,}["\u201d]', text):
        return "dialogue"
    t = text.lstrip("> ").lstrip()
    if t.startswith(("'", "\u2018")):
        return "dialogue"
    return "narration"


def facts(text):
    nums = set(re.findall(r"\b\d+(?:[.,]\d+)?\b", text))
    words = re.findall(r"[a-z']+", text.lower())
    nums |= {w for w in words if w in NUMBER_WORDS}
    content = {w for w in words if len(w) >= 5 and w not in STOP and w not in NUMBER_WORDS}
    return nums, content


def scan(path, window, run_len, min_run_words, big):
    paras = read_paragraphs(path)
    kinds = [kind(p[2]) for p in paras]
    total_words = sum(len(p[2].split()) for p in paras)
    out = {
        "file": path, "paragraphs": len(paras), "words": total_words,
        "detected_story_state": detect_story_state(path),
        "echoes": [], "runs": [], "inventories": [], "blocks": [],
    }

    for i, (s, e, text) in enumerate(paras):
        if kinds[i] == "narration":
            continue
        n1, c1 = facts(text)
        for j in range(i + 1, min(i + 1 + window, len(paras))):
            if kinds[j] != "narration":
                continue
            n2, c2 = facts(paras[j][2])
            shared_n, shared_c = n1 & n2, c1 & c2
            if (shared_n and len(shared_c) >= 2) or len(shared_c) >= 4:
                out["echoes"].append({
                    "source_lines": [s, e], "source_mode": kinds[i],
                    "echo_lines": [paras[j][0], paras[j][1]],
                    "shared_numbers": sorted(shared_n), "shared_terms": sorted(shared_c)[:8],
                    "signal": "strong" if shared_n and len(shared_c) >= 3 else "moderate",
                })
                break

    i = 0
    while i < len(paras):
        if kinds[i] == "narration":
            j = i
            while j + 1 < len(paras) and kinds[j + 1] == "narration":
                j += 1
            if j - i + 1 >= run_len:
                words = sum(len(paras[k][2].split()) for k in range(i, j + 1))
                if words >= min_run_words:
                    out["runs"].append({"lines": [paras[i][0], paras[j][1]], "paragraphs": j - i + 1, "words": words})
            i = j + 1
        else:
            i += 1

    for i, (s, e, text) in enumerate(paras):
        if kinds[i] != "narration":
            continue
        words = len(text.split())
        if words >= big:
            out["blocks"].append({"lines": [s, e], "words": words})
        sents = re.split(r"(?<=[.!?])\s+", text)
        hits = sum(1 for x in sents if INVENTORY.match(x))
        if hits >= 3:
            out["inventories"].append({"lines": [s, e], "inventory_sentences": hits})
    return out


def main():
    ap = argparse.ArgumentParser(description="Read-only pacing scanner (never modifies files).")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--echo-window", type=int, default=2, help="paragraphs to look ahead for echoes (default 2)")
    ap.add_argument("--run-length", type=int, default=4, help="min consecutive narration paragraphs to report (default 4)")
    ap.add_argument("--min-run-words", type=int, default=120, help="min words for a narration run to report (default 120)")
    ap.add_argument("--big-block", type=int, default=150, help="narration paragraph word count to report (default 150)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    for f in a.files:
        if is_binary_file(f):
            print(
                f"Error: '{f}' is a binary or Word document, not plain text or Markdown. "
                "Export or paste one chapter at a time as .md or .txt before scanning.",
                file=sys.stderr,
            )
            return 2

    results = [scan(f, a.echo_window, a.run_length, a.min_run_words, a.big_block) for f in a.files]
    if a.json:
        print(json.dumps(results, indent=2))
        return 0
    for r in results:
        print("-" * 60)
        print(f"File: {r['file']}  (paragraphs: {r['paragraphs']}, words: {r['words']})")
        print(f"Detected Story State: {r['detected_story_state'] or 'none'}")
        if r["words"] > 6000:
            print(
                f"Warning: {r['words']:,} words detected. "
                "For best results, audit one chapter (1,000-5,000 words) at a time."
            )
        print(f"Candidate Echoes: {len(r['echoes'])}")
        for x in r["echoes"]:
            print(f"  - [{x['signal']}] {x['source_mode']} L{x['source_lines'][0]}-{x['source_lines'][1]}"
                  f" -> narration L{x['echo_lines'][0]}-{x['echo_lines'][1]}"
                  f" | numbers: {', '.join(x['shared_numbers']) or 'none'} | terms: {', '.join(x['shared_terms'])}")
        print(f"Long Narration Runs ({a.run_length}+ paragraphs, {a.min_run_words}+ words): {len(r['runs'])}")
        for x in r["runs"]:
            print(f"  - L{x['lines'][0]}-{x['lines'][1]}: {x['paragraphs']} paragraphs, {x['words']} words")
        print(f"Oversized Narration Blocks ({a.big_block}+ words): {len(r['blocks'])}")
        for x in r["blocks"]:
            print(f"  - L{x['lines'][0]}-{x['lines'][1]}: {x['words']} words")
        print(f"Stacked Inventory Sentences: {len(r['inventories'])}")
        for x in r["inventories"]:
            print(f"  - L{x['lines'][0]}-{x['lines'][1]}: {x['inventory_sentences']} inventory-style sentences")
    return 0


if __name__ == "__main__":
    sys.exit(main())
