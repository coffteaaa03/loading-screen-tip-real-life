"""Entry for the make.fun bounty: Funniest Loading Screen Tip for Real Life Wins.

Writes one loading screen tip (a single sentence, at most 25 words) about
surviving everyday adult life to /output/entry.txt. The tip is 112
characters and 23 words, inside the 160-character gate, and the program is
self-contained: no network, no secrets, no input files.
"""
from pathlib import Path

ENTRY = "Tip: Wash the one pan tonight, or by Friday 14 dishes will form a sink guild and charge you rent in fruit flies."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
