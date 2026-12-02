"""
check_r18_vocative.py — Layer 3 validator for Rule GNT-R18 (canon §3.9).

GNT-R18 three-way refined treatment (criterion: same-line 2p-element absence;
position language in informal descriptions is detection shorthand for the
underlying grammatical condition, not a positive break warrant — see canon §1
Step 0 item 3 and the 2026-04-29 (later³) §10 entry):
  DEFAULT  — vocative owns its line when no 2p element (verb or pronoun) appears
             on the same line as the vocative-plus-non-2p-finite-verb pair.
  SUBJECT-APPOSITIVE MERGE — vocative names implicit subject of a 2p finite verb.
  OBJECT-APPOSITIVE MERGE  — vocative restates an explicit 2p pronoun (σύ/ὑμεῖς).
  DISCOURSE-FRAME CLUSTER  — frame particle (Loipon etc.) + vocative co-lined: OK.

Violation (DEVIATION / STRONG-SPLIT): vocative + non-2p finite verb + no 2p element.

Usage:
  PYTHONIOENCODING=utf-8 py -3 -m 5-machinery/validators.colometry.check_r18_vocative [--book SLUG] [--chapter N] [--output PATH]
"""

from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from typing import List

from validators.common import (
    Candidate,
    emit_candidate,
    iter_v4_chapters,
    load_morphgnt_book_with_lemma,
    parse_chapter_file,
    strip_punctuation,
    is_finite_verb,
    is_2p_verb,
    is_vocative,
    is_2p_pronoun,
)
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")

RULE_ID = "GNT-R18"
ERROR_CLASS = "DEVIATION"   # Layer 3 editorial

# ─── Book slug table (matches v1.5/grk dir names) ────────────────────────

_BOOKS: list[str] = [
    "matt", "mark", "luke", "john", "acts",
    "rom", "1cor", "2cor", "gal", "eph",
    "phil", "col", "1thess", "2thess",
    "1tim", "2tim", "titus", "phlm",
    "heb", "jas", "1pet", "2pet",
    "1john", "2john", "3john", "jude", "rev",
]

# ─── Discourse-frame markers (canon §3.9 cluster rule) ───────────────────────
# Frame particle as first token on a vocative line = correctly-formed cluster.

_FRAME_LEMMAS: frozenset[str] = frozenset({
    "λοιπόν", "λοιπός",   # Loipon / To loipon / Loipon oun
    "τοῦτο",              # Tauta de patterns
    "κἀγώ",               # Kago
    "οὖν",                # Loipon oun (postpositive — guard fires only at pos 0)
})


# ─── R7-yield helpers (canon Pairwise Precedence Catalogue) ────────────────
#
# Per canon §3 catalogue: when GNT-R7 (Layer 1 multi-word vocative units
# indivisible) governs a span, GNT-R18 must defer. The case: a multi-word
# vocative is split across two lines (GNT-R7 MALFORMED). On the line-2
# fragment, GNT-R18's signature can fire (vocative + non-2p finite verb,
# no 2p element on line 2) — but the right fix is to re-merge per GNT-R7,
# not to split-fix per GNT-R18. GNT-R18 should yield to GNT-R7's pending re-merge.
#
# Detection: a vocative on the CURRENT line is part of an R7-eligible
# multi-word unit if the IMMEDIATELY PREVIOUS line's last non-punctuation
# token was also a vocative AND no clause-boundary intervenes. Existing
# `prev_line_starts_with_voc` handles the stacked-parallel case (canon
# §3.9); this extension covers the cross-line split case (GNT-R7 territory).

def _prev_line_ends_with_voc(
    prev_line_text: str | None,
    prev_line_words: list[tuple] | None,
) -> bool:
    """True if the prior line's LAST token is a vocative.

    Used as R7-yield: a vocative continuation on this line whose
    immediate prior line ended with another vocative is part of a
    multi-word voc unit GNT-R7 governs. GNT-R18 defers in that case.
    """
    if not prev_line_text or not prev_line_words:
        return False
    tokens = prev_line_text.split()
    if not tokens:
        return False
    last = strip_punctuation(tokens[-1])
    if not last:
        return False
    pool: dict[str, list] = defaultdict(list)
    for w, pos, p, lemma in prev_line_words:
        pool[w].append((pos, p, lemma))
    if last in pool and pool[last]:
        pos, p, _ = pool[last][-1]
        return is_vocative(pos, p)
    return False


_morph_cache: dict[str, dict] = {}


def _get_morph(slug: str) -> dict:
    if slug not in _morph_cache:
        # Use the lemma-aware loader so is_2p_pronoun (lemma == "σύ") fires correctly.
        _morph_cache[slug] = load_morphgnt_book_with_lemma(slug)
    return _morph_cache[slug]


# ─── Line-level classifier ────────────────────────────────────────────────────

def _classify_line(
    text: str,
    words: list[tuple],  # (surface, pos, parsing, lemma)
) -> tuple[list, list, list, list]:
    """Return (vocs, fins_non2p, twop_verbs, twop_pronouns) as (word, lemma) lists."""
    pool: dict[str, list] = defaultdict(list)
    for w, pos, p, lemma in words:
        pool[w].append((pos, p, lemma))

    vocs: list = []
    fins_non2p: list = []
    twop_v: list = []
    twop_p: list = []

    for raw in text.split():
        c = strip_punctuation(raw)
        if c and c in pool and pool[c]:
            pos, p, lemma = pool[c].pop(0)
            if is_vocative(pos, p):
                vocs.append((c, lemma))
            if is_2p_verb(pos, p):
                twop_v.append((c, lemma))
            elif is_finite_verb(pos, p):
                fins_non2p.append((c, lemma))
            if is_2p_pronoun(pos, p, lemma, surface=c):
                twop_p.append((c, lemma))

    return vocs, fins_non2p, twop_v, twop_p


def _has_discourse_frame_prefix(text: str, words: list[tuple]) -> bool:
    """True if first token on the line is a sentence-initial discourse-frame marker."""
    tokens = text.split()
    if not tokens:
        return False
    first = strip_punctuation(tokens[0])
    pool: dict[str, list] = defaultdict(list)
    for w, pos, p, lemma in words:
        pool[w].append((pos, p, lemma))
    if first in pool and pool[first]:
        _, _, lemma = pool[first][0]
        return lemma in _FRAME_LEMMAS
    # Surface-form fallback when lemma lookup fails
    return first in {"Λοιπόν", "λοιπόν", "Λοιπός", "λοιπός", "κἀγώ"}


# ─── Chapter-level checker ────────────────────────────────────────────────────

def check_book_chapter(book: str, chapter: int) -> List[Candidate]:
    """Return GNT-R18 DEVIATION candidates for one chapter."""
    morph = _get_morph(book)

    # Locate the chapter file via iter_v4_chapters
    chapter_path: str | None = None
    for slug, ch_num, fp in iter_v4_chapters():
        if slug == book and ch_num == chapter:
            chapter_path = fp
            break
    if chapter_path is None:
        raise FileNotFoundError(
            f"v1.5/grk chapter not found: book={book!r} chapter={chapter}"
        )

    verses = parse_chapter_file(chapter_path)
    candidates: List[Candidate] = []
    global_line_index = 0  # track 0-based line index across the chapter

    # Stacked-parallel-vocative tracking: True if the previous line's first
    # token was a vocative (canon §3.9 boundary: τεκνία / πατέρες / νεανίσκοι).
    prev_line_starts_with_voc: bool = False
    # R7-yield tracking: True if the previous line's LAST token was a vocative
    # (multi-word voc unit potentially split across lines — GNT-R7 territory).
    prev_line_ends_with_voc: bool = False
    prev_line_text: str | None = None
    prev_line_words: list[tuple] | None = None

    for verse in verses:
        ch_num = verse["ch"]
        vs_num = verse["vs"]
        verse_words = morph.get((ch_num, vs_num), [])
        normalized_words: list[tuple] = []
        for entry in verse_words:
            if len(entry) >= 4:
                w, pos, p, lemma = entry[0], entry[1], entry[2], entry[3]
            elif len(entry) == 3:
                w, pos, p = entry; lemma = ""
            else:
                continue
            normalized_words.append((strip_punctuation(w), pos, p, lemma))

        if not normalized_words:
            global_line_index += len(verse["lines"])
            prev_line_starts_with_voc = False
            continue

        for line in verse["lines"]:
            vocs, fins, twop_v, twop_p = _classify_line(line, normalized_words)

            # Check whether this line's first token is a vocative (for stacked-stack tracking).
            line_first_token_is_voc = bool(vocs) and bool(line.split()) and \
                strip_punctuation(line.split()[0]) in {w for w, _ in vocs}

            if vocs and fins and not twop_v and not twop_p:
                # Guard 1: discourse-frame cluster (Loipon + vocative).
                # Guard 2: stacked parallel vocatives — if prior line started with a
                #           vocative, this line is part of an address stack; do not flag.
                # Guard 3 (R7-yield): if prior line ENDED with a vocative AND this
                #           line STARTS with a vocative, the two-token span is a
                #           multi-word voc unit GNT-R7 governs (Layer 1, Tier 1 per canon
                #           Pairwise Precedence Catalogue). GNT-R18 defers; GNT-R7's re-merge
                #           will eliminate the apparent GNT-R18 violation.
                line_first_is_voc_now = (bool(vocs) and bool(line.split())
                    and strip_punctuation(line.split()[0]) in {w for w, _ in vocs})
                r7_yield = prev_line_ends_with_voc and line_first_is_voc_now

                if (not _has_discourse_frame_prefix(line, normalized_words)
                        and not prev_line_starts_with_voc
                        and not r7_yield):
                    voc_str = ", ".join(f"{w}({l})" for w, l in vocs)
                    fin_str = ", ".join(f"{w}({l})" for w, l in fins)
                    book_cap = book[0].upper() + book[1:]
                    verse_ref = f"{book_cap} {ch_num}:{vs_num}"
                    candidates.append(
                        emit_candidate(
                            verse_ref=verse_ref,
                            line_index=global_line_index,
                            line_text=line.strip(),
                            rule=RULE_ID,
                            tag="STRONG-SPLIT",
                            error_class=ERROR_CLASS,
                            rationale=(
                                f"GNT-R18 default violated: vocative [{voc_str}] shares line "
                                f"with non-2p finite verb [{fin_str}] but has no 2p element "
                                f"(verb or pronoun) that would justify subject-appositive or "
                                f"object-appositive merge (canon §3.9)."
                            ),
                        )
                    )

            prev_line_starts_with_voc = line_first_token_is_voc
            prev_line_ends_with_voc = _prev_line_ends_with_voc(line, normalized_words)
            prev_line_text = line
            prev_line_words = normalized_words
            global_line_index += 1

    return candidates


# ─── Report formatter ─────────────────────────────────────────────────────────

def _format_report(all_candidates: List[Candidate]) -> str:
    if not all_candidates:
        return "## GNT-R18 vocative candidates\n\nNo violations found.\n"
    lines = [
        "## GNT-R18 vocative candidates\n",
        f"{len(all_candidates)} STRONG-SPLIT candidate(s) — vocative + non-2p verb, no 2p element:\n",
    ]
    for c in all_candidates:
        lines.append(f"**{c.verse_ref}** (line {c.line_index}) [{c.tag}]")
        lines.append(f"  > {c.line_text}")
        lines.append(f"  {c.rationale}")
        lines.append("")
    return "\n".join(lines)


# ─── CLI entry point ──────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="GNT-R18 validator: vocative must own its line unless appositive merge applies."
    )
    parser.add_argument("--book", help="Restrict to one book slug (e.g. 'mark', '1cor')")
    parser.add_argument(
        "--chapter", type=int, help="Restrict to one chapter (requires --book)"
    )
    parser.add_argument("--output", help="Write markdown report to this file path")
    args = parser.parse_args()

    if args.chapter and not args.book:
        parser.error("--chapter requires --book")

    books_to_run = [args.book] if args.book else _BOOKS
    all_candidates: List[Candidate] = []

    for book in books_to_run:
        chapters_to_run = [args.chapter] if args.chapter else list(range(1, 200))
        for ch in chapters_to_run:
            try:
                candidates = check_book_chapter(book, ch)
                all_candidates.extend(candidates)
            except FileNotFoundError:
                break  # chapter doesn't exist — move on
            except Exception as exc:  # noqa: BLE001
                print(
                    f"[GNT-R18] WARNING: {book} ch.{ch} skipped — {exc}",
                    file=sys.stderr,
                )

    report = _format_report(all_candidates)

    if args.output:
        import os
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8") as fh:
            fh.write(report)
        print(f"[GNT-R18] Report written to {args.output} ({len(all_candidates)} candidates)")
    else:
        print(report)
        print(f"[GNT-R18] Total: {len(all_candidates)} candidate(s)")


if __name__ == "__main__":
    main()
