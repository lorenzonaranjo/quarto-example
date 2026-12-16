#!/usr/bin/env python3
"""Flag a PDF whose text layer cannot be trusted.

For each page the script takes the text that `pdftotext` extracts and computes
the share of its words that are English words. A page of clean text scores
high. A page read badly by character recognition scores low, because the
misread words are not words. A page with almost no text is a picture of a page
or a figure.

    python papers/check-text-layer.py FILE.pdf [FILE.pdf ...]

The verdict is for the file as a whole, and the script exits with status 1 if
any file fails:

    no text        at least half of the pages hold almost no text
    poorly read    the share of English words in the file is below 80%
    ok             otherwise

A file that fails is one to read from the images of its pages (see CLAUDE.md
at the top of the repository). With --pages the script also lists the
pages that score low. That list is a place to look and not a verdict: a
reference list or a table of numbers scores as low as a badly read page,
because names and abbreviations are not in the word list.

The 80% line comes from a run in December 2026. A sample of 43 modern papers
scored between 85% and 96%. Halley (1693), in this folder, scored 71% after
character recognition that misread its type.

What the score cannot see: a misread number, a misread formula, or a misread
word that happens to be another word. A page that passes can still hold these,
so a number or a formula is always checked against the image of the page. A
text in another language scores low throughout, which is a correct flag for an
English word list and not a sign of a bad scan.

The word list is the first of these that exists: /usr/share/dict/words (the
`wamerican` package) or /usr/share/hunspell/en_US.dic (stems only, so common
endings are stripped before a word is looked up).
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path

WORD_LISTS = [Path("/usr/share/dict/words"), Path("/usr/share/hunspell/en_US.dic")]
ENDINGS = ["'s", "ies", "ied", "ing", "ed", "es", "ly", "er", "est", "s", "d"]


def load_words():
    for path in WORD_LISTS:
        if path.exists():
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
            return {line.split("/")[0].strip().lower() for line in lines if line.strip()}
    sys.exit("No word list found. Install one with: sudo apt install wamerican")


def is_word(token, words):
    if token in words:
        return True
    for ending in ENDINGS:
        if token.endswith(ending) and len(token) - len(ending) >= 3:
            stem = token[: -len(ending)]
            candidates = [stem, stem + "e", stem + "y"]
            if len(stem) >= 4 and stem[-1] == stem[-2]:
                candidates.append(stem[:-1])  # stopped -> stop
            if any(c in words for c in candidates):
                return True
    return False


def page_scores(pdf, words, min_length):
    """Return (number of words, share that are English words) for each page."""
    result = subprocess.run(
        ["pdftotext", str(pdf), "-"], capture_output=True, text=True, errors="ignore"
    )
    if result.returncode != 0:
        sys.exit(f"pdftotext failed on {pdf}: {result.stderr.strip()}")
    pages = result.stdout.split("\f")
    if pages and not pages[-1].strip():
        pages.pop()
    scores = []
    for text in pages:
        text = re.sub(r"-\n\s*", "", text)  # join words hyphenated across lines
        tokens = [t.lower() for t in re.findall(r"[A-Za-z]+(?:'s)?", text)]
        tokens = [t for t in tokens if len(t) >= min_length]
        known = sum(is_word(t, words) for t in tokens)
        scores.append((len(tokens), known / len(tokens) if tokens else 0.0))
    return scores


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("pdf", nargs="+", type=Path)
    parser.add_argument("--threshold", type=float, default=0.80,
                        help="a file, or a page, is poorly read below this share of English words (default 0.80)")
    parser.add_argument("--pages", action="store_true",
                        help="also list the pages without text and the pages that score low")
    parser.add_argument("--min-words", type=int, default=40,
                        help="a page with fewer words than this counts as having no text (default 40)")
    parser.add_argument("--min-length", type=int, default=4,
                        help="ignore words shorter than this (default 4)")
    args = parser.parse_args()

    words = load_words()
    failed = False
    for pdf in args.pdf:
        scores = page_scores(pdf, words, args.min_length)
        empty = [i for i, (n, _) in enumerate(scores, 1) if n < args.min_words]
        low = [(i, n, s) for i, (n, s) in enumerate(scores, 1)
               if n >= args.min_words and s < args.threshold]
        total = sum(n for n, _ in scores)
        share = sum(n * s for n, s in scores) / total if total else 0.0
        if 2 * len(empty) >= len(scores):
            verdict = "no text"
        elif share < args.threshold:
            verdict = "poorly read"
        else:
            verdict = "ok"
        failed = failed or verdict != "ok"
        print(f"{verdict}: {pdf.name}: {len(scores)} pages, {share:.0%} English words, "
              f"{len(empty)} without text, {len(low)} scoring low")
        if args.pages:
            if empty:
                print(f"  without text: pages {', '.join(map(str, empty))}")
            for i, n, s in low:
                print(f"  page {i}: {s:.0%} of {n} words")
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
