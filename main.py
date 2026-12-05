#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason — make.fun entry.

Writes one exact Bitcoin price call to /output/entry.txt. Fully
deterministic: a single constant, no clock, no randomness, no network.

Target: Binance BTC/USDT daily close at 00:00 UTC on 7 Dec 2026.
Built 5 Dec 2026, BTC ~$42,388 (CoinGecko fresh at build time).
"""

import os
import sys

ENTRY = "Bitcoin closes at $46,500 on 7 Dec 00:00 UTC: the NSA post-quantum warning that triggered the crash is now priced in, buyers defend the $41,679 low, and relief buying lifts price to $46,500; a daily close under $41,679 voids it."


def main() -> int:
    # Gate: the sealed scorer only accepts 1-280 chars, not whitespace-only.
    # Fail loudly here instead of shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        print(f"entry invalid: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
