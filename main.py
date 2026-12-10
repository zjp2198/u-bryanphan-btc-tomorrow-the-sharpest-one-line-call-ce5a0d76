#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt (or argv[1] when given):
an exact BTC/USD close call for tomorrow (Friday 2026-12-11) plus the
single macro catalyst behind it.

Market context, re-verified 2026-12-10 ~01:04 UTC, after the opening:
- BTC ~$50,000-$50,225 (Binance ~$50,001; CoinGecko ~$50,225),
  up ~6% in 24h after the Fed's Dec 9 decision, holding $50,000.
- Dec 9 close ~$50,433 (+6.56%); 24h range $46,831-$51,100.
- The Fed hiked 25bp to 4.00%-4.25% on Dec 9 and signalled two
  more hikes in 2027; BTC dipped to $49,123 on the hawkish dots,
  then climbed back above $50,000.
- Next wall above spot: the $51,570 realized price (average on-chain
  cost basis) -- the level bulls must reclaim to turn the bounce
  into a reversal.
- November CPI lands today, Thu Dec 10, 13:30 UTC (8:30 ET);
  economists forecast -0.1% month-on-month, i.e. cooling inflation
  one day after the Fed decision.

Call: a cooling CPI print extends the post-Fed rally through the
$51,570 realized-price wall, and BTC closes tomorrow at $52,000.
The line is 137 characters, inside the 1-160 gate, one sentence,
exact price, one named catalyst, no hedge.
"""

import os
import sys

ENTRY = (
    "BTC closes tomorrow at $52,000 as November CPI's forecast -0.1% "
    "print extends the post-Fed rally through the $51,570 "
    "realized-price wall."
)


def main() -> None:
    # Gate self-check: /output/entry.txt must be 1-160 UTF-8 characters,
    # and not only white space (mirrors the sealed gate).
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only white space"
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n", "written entry does not match"


if __name__ == "__main__":
    main()
