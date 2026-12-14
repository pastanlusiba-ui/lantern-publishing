#!/usr/bin/env python3
"""Decodability checker for Lantern First Readers, Stage 1 (Phase 2 order).

Usage: python3 -I decodable_check.py <story-number 1-6> <text-file>
Exit code 0 = every word passes; 1 = at least one FAIL.

Sequence: grapheme ORDER of Letters and Sounds Phase 2 (DfES 2007), sets 1-5.
Only the order of sounds is used, no text from that document.
A pass here is necessary, not sufficient: a person must still read every
story aloud (the script cannot hear a word like "put" or "son").
No network, no files written.
"""
import re
import sys

SETS = [
    ["s", "a", "t", "p"],
    ["i", "n", "m", "d"],
    ["g", "o", "c", "k"],
    ["ck", "e", "u", "r"],
    ["h", "b", "f", "ff", "l", "ll", "ss"],
]
# Story n may use these sets (cumulative) and these tricky words (cumulative).
STORY_SETS = {1: 2, 2: 3, 3: 4, 4: 5, 5: 5, 6: 5}
STORY_TRICKY = {1: [], 2: ["the"], 3: ["the", "to"], 4: ["the", "to", "i", "no"],
                5: ["the", "to", "i", "no", "go", "into"],
                6: ["the", "to", "i", "no", "go", "into"]}
# Taught as decodable in Phase 2 although not strictly CVC.
SPECIAL = {"a": 1, "and": 2, "is": 2, "as": 1, "his": 5, "has": 5}
NAMES = {"tam": 2, "dad": 2, "nan": 2, "peg": 4, "ken": 4}
# Spelled with taught letters but NOT regular: always fail.
IRREGULAR = {"put", "pull", "full", "push", "son", "ton", "of", "was", "me",
             "he", "we", "be", "she", "my", "you", "her", "all", "are", "do"}
VOWELS = {"a", "e", "i", "o", "u"}


def segment(word, graphemes):
    """Split a word into taught graphemes, longest first. None if impossible."""
    out, i = [], 0
    while i < len(word):
        for size in (2, 1):
            g = word[i:i + size]
            if len(g) == size and g in graphemes:
                out.append(g)
                i += size
                break
        else:
            return None
    return out


def shape_ok(gs):
    """Phase 2 shapes: VC, CVC, CVC+s, or two CVC syllables (warned)."""
    pat = "".join("V" if g in VOWELS else "C" for g in gs)
    if pat in ("VC", "CVC", "VCC", "CVCC") and (pat in ("VC", "CVC") or gs[-1] == "s"):
        return "ok"
    if pat == "CVCCVC":
        return "warn"
    return None


def check(story, text):
    n_sets = STORY_SETS[story]
    graphemes = {g for s in SETS[:n_sets] for g in s}
    tricky = set(STORY_TRICKY[story])
    fails, warns, words = [], [], re.findall(r"[A-Za-z']+", text)
    for raw in words:
        w = raw.lower()
        if w in IRREGULAR:
            fails.append((raw, "irregular word"))
        elif w in tricky:
            continue
        elif w in SPECIAL:
            if SPECIAL[w] > n_sets:
                fails.append((raw, "special word not yet taught"))
        elif w in NAMES:
            if NAMES[w] > n_sets:
                fails.append((raw, "name not yet decodable"))
        else:
            gs = segment(w, graphemes)
            if gs is None:
                fails.append((raw, "untaught letter or grapheme"))
            elif shape_ok(gs) is None:
                fails.append((raw, "word shape beyond Phase 2 (" + "-".join(gs) + ")"))
            elif shape_ok(gs) == "warn":
                warns.append((raw, "two-syllable word, check by ear"))
    return words, fails, warns


def main():
    if len(sys.argv) != 3 or not sys.argv[1].isdigit() or int(sys.argv[1]) not in STORY_SETS:
        sys.exit(__doc__)
    story = int(sys.argv[1])
    with open(sys.argv[2], encoding="utf-8") as f:
        words, fails, warns = check(story, f.read())
    print(f"Story {story}: {len(words)} words, {len(set(w.lower() for w in words))} different")
    for w, why in fails:
        print(f"FAIL  {w}: {why}")
    for w, why in warns:
        print(f"WARN  {w}: {why}")
    print("RESULT:", "FAIL" if fails else "PASS (now read it aloud)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
