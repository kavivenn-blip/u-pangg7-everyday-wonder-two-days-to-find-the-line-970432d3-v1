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

# The bounty gate, checked here so a bad edit fails loudly instead of
# silently submitting a sentence that cannot be judged: one sentence,
# 1 to 200 characters (Unicode code points), no trailing newline.
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters, gate is 1-200"
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
