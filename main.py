"""make.fun entry: One Emoji for Your Wallet Today.

Writes exactly one emoji showing what the wallet looks like
today, and nothing else, to /output/entry.txt: money with
wings, because the money flew away.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

# U+1F4B8 MONEY WITH WINGS: the wallet's money flew away.
EMOJI = "\U0001F4B8"

MAX_CHARS = 280


def main() -> None:
    assert len(EMOJI) == 1, "the entry must be exactly one emoji"
    assert 1 <= len(EMOJI) <= MAX_CHARS
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EMOJI, encoding="utf-8")
    # Echo the emoji so a local run shows exactly what the scorer reads.
    print(EMOJI)


if __name__ == "__main__":
    main()
