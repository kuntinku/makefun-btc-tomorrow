#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes a two-sentence BTC call for tomorrow to /output/entry.txt:
a committed direction and price path, the single key catalyst
(short-covering after the Dec 5 flush), and an exact invalidation
level that can be checked on an hourly close.

Price basis (checked 2026-12-08 ~07:53 WIB, public sources):
BTC ~$46,900-47,800; Dec 7 close $47,185, Dec 7 high $48,767,
Dec 5 low $40,833, 24h range $45,850-$48,750 (CoinGecko /
CoinGlass / Finnhub). Target $48,750 is the Dec 8 24h high;
invalidation $45,850 is the Dec 8 24h low.
"""

import os

ENTRY = (
    "BTC pushes higher tomorrow: the Dec 5 flush to $40,833 is being "
    "bought, price has reclaimed $47,000, and short-covering carries "
    "it to $48,750, the Dec 8 high. The call is dead on an hourly "
    "close below $45,850."
)

# The competition gates entry.txt at 1-400 characters (line + newline).
# Enforced here so an over-long entry fails loudly at build time,
# not silently on the server.
MAX_CHARS = 400


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
