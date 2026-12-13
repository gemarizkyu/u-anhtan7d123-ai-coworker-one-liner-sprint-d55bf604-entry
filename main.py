"""AI Coworker One-Liner Sprint entry (make.fun).

Writes the single judged line (109 of the allowed 120 characters)
to /output/entry.txt. Deterministic: no network, no model calls.
"""

import os

LINE = (
    "I promoted my AI coworker to manager: now it hallucinates "
    "the strategy and delegates the fact-checking to me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
