"""A tiny, dependency-free checker for claims against a reference text.

This is a lexical screening heuristic, not a semantic entailment model. See
README.md for its limitations and intended use.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path


STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "could",
    "for", "from", "get", "give", "in", "into", "is", "it", "may", "of",
    "on", "or", "our", "the", "their", "this", "to", "we", "will",
    "within", "with", "you", "your",
}


@dataclass(frozen=True)
class ClaimVerdict:
    claim: str
    verdict: str
    score: float
    closest_reference: str | None


def split_sentences(text: str) -> list[str]:
    """Split plain text on sentence-ending punctuation or line breaks."""
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+|\n+", text) if part.strip()]


def keywords(text: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {word for word in words if word not in STOP_WORDS and len(word) > 1}


def check_answer(reference: str, answer: str) -> list[ClaimVerdict]:
    """Return one coarse support verdict for each sentence in ``answer``.

    Score is the fraction of the claim's keywords present in its most similar
    single reference sentence. Thresholds are intentionally conservative and
    exposed here so the behavior is easy to inspect and tune.
    """
    reference_sentences = split_sentences(reference)
    ref_keywords = [(sentence, keywords(sentence)) for sentence in reference_sentences]
    verdicts: list[ClaimVerdict] = []

    for claim in split_sentences(answer):
        claim_words = keywords(claim)
        if not claim_words or not ref_keywords:
            verdicts.append(ClaimVerdict(claim, "unsupported", 0.0, None))
            continue

        best_sentence: str | None = None
        best_score = 0.0
        for sentence, sentence_words in ref_keywords:
            score = len(claim_words & sentence_words) / len(claim_words)
            if score > best_score:
                best_score = score
                best_sentence = sentence

        if best_score >= 0.75:
            verdict = "supported"
        elif best_score <= 0.30:
            verdict = "unsupported"
        else:
            verdict = "unclear"
        verdicts.append(ClaimVerdict(claim, verdict, round(best_score, 2), best_sentence))

    return verdicts


def main() -> int:
    parser = argparse.ArgumentParser(description="Check answer claims against a reference document.")
    parser.add_argument("--reference-file", type=Path, help="Path to the reference text file")
    parser.add_argument("--reference", help="Reference text (use --reference-file for longer text)")
    parser.add_argument("--answer", help="Answer to check; if omitted, read from stdin")
    args = parser.parse_args()

    if bool(args.reference_file) == bool(args.reference):
        parser.error("provide exactly one of --reference-file or --reference")
    try:
        reference = args.reference_file.read_text(encoding="utf-8") if args.reference_file else args.reference
    except OSError as exc:
        parser.error(str(exc))
    answer = args.answer if args.answer is not None else sys.stdin.read()
    results = check_answer(reference, answer)
    for result in results:
        print(f"[{result.verdict.upper()}] {result.claim} (keyword coverage: {result.score:.0%})")
        if result.closest_reference:
            print(f"  closest reference: {result.closest_reference}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
