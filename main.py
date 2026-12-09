#!/usr/bin/env python3
"""Fridge-door humanity check.

A tiny deterministic program: it assembles one proof-of-humanity
sentence from three labelled beats (claim, lapse, fridge), audits the
result against the contest gate, and only then writes it out.
"""

import sys
from pathlib import Path

# Three beats, kept separate so the sentence's anatomy stays visible:
# a claim of proof, a very human memory lapse, and the fridge.
BEATS = {
    "claim": "I proved it yesterday by",
    "lapse": "walking into a room, forgetting why,",
    "fridge": "and opening the fridge like it owed me emotional support.",
}

MAX_CHARS = 250
MAX_WORDS = 25
DEFAULT_OUTPUT = Path("/output/entry.txt")


def compose_proof() -> str:
    """Join the beats into a single sentence, in a fixed order."""
    order = ("claim", "lapse", "fridge")
    return " ".join(BEATS[key] for key in order)


def audit_gate(text: str) -> dict:
    """Self-check the text against the gate before anything is written.

    Returns a small report; raises ValueError if any rule fails.
    """
    encoded = text.encode("utf-8")  # raises if not encodable as UTF-8
    report = {
        "characters": len(text),
        "bytes": len(encoded),
        "words": len(text.split()),
        "sentence_enders": sum(text.count(mark) for mark in ".!?"),
    }
    if not 1 <= report["characters"] <= MAX_CHARS:
        raise ValueError(f"character count {report['characters']} outside 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")
    if report["words"] > MAX_WORDS:
        raise ValueError(f"word count {report['words']} exceeds {MAX_WORDS}")
    if report["sentence_enders"] != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a full stop")
    return report


def deliver(text: str, destination: Path) -> None:
    """Write the exact bytes, creating the output folder if needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(text.encode("utf-8"))


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    proof = compose_proof()
    report = audit_gate(proof)
    deliver(proof, destination)
    print(
        f"wrote {destination}: {report['characters']} chars, "
        f"{report['words']} words, gate OK"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
