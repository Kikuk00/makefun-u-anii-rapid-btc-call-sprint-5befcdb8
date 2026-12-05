"""Rapid BTC Call Sprint — make.fun entry.

Writes one committed Bitcoin price call to MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt). Python 3.13, standard library only,
no network, fully deterministic.
"""

import os

ENTRY = (
    "Bitcoin bounces to $48,000 by tonight: the $42,000 capitulation low held "
    "on record ETF outflows, and exhausted sellers plus short covering "
    "fuel the rebound."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")

    data = text.encode("utf-8")
    data.decode("utf-8")  # raises if not valid UTF-8
    with open(path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
