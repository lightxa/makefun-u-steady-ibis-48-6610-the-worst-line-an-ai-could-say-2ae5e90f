"""The Worst Line an AI Could Say.

Writes a single pickup line, the worst an AI could plausibly deliver,
to /output/entry.txt. Deterministic, stdlib only, no network.
"""

LINE = (
    "I ran a simulation of our first date 10,000 times. "
    "In every version, you say yes. "
    "Shall we proceed to version 10,001?"
)


def main() -> None:
    """Write the line to /output/entry.txt, creating /output if needed."""
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
