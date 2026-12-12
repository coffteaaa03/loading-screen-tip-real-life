"""Entry for the make.fun bounty: Funniest Loading Screen Tip for Real Life Wins.

Writes one loading screen tip (a single sentence, at most 25 words) about
surviving everyday adult life to /output/entry.txt.
"""
import os

ENTRY = "Tip: Wash the one pan tonight, or by Friday 14 dishes will form a sink guild and charge you rent in fruit flies."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
