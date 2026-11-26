"""Everyday Wonder, Two Days to Find the Line — make.fun entry V1.

Writes one sentence to /output/entry.txt: a small everyday moment
(a parking meter with time left on it) made strange and new.
UTF-8, no BOM, no trailing newline. No network, no dependencies.
"""

import os

ENTRY = (
    "The parking meter still had eleven minutes on it when I arrived, "
    "paid for by a stranger who had already forgiven me."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
