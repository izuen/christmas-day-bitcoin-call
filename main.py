#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: writes a tight BTC outlook to /output/entry.txt.
Entry is a single fixed text; the program only writes it out."""
import os

ENTRY = (
    "Bitcoin trades near $47,900 on 7 December, up 6.8% in 24 hours after a "
    "7-day swing from $41,300 to $61,200: a positioning market, not a trend "
    "market. Spot ETF flows are the first driver: inflows returned with the "
    "bounce, and a second week of net selling would break the recovery. Second "
    "is funding: perpetual funding reset from frothy to flat in the sell-off, "
    "so longs no longer pay to stay crowded. Third is macro liquidity: year-end "
    "window-dressing keeps risk bid into Christmas, but a hot CPI print or a "
    "hawkish Fed speaker can reverse it in a day. Halving supply is a slow "
    "tailwind, not a December catalyst. "
    "Call: Bitcoin closes Christmas Day 2026 at $52,000, range $44,000-$58,000, "
    "confidence 55%. Wrong if: spot ETFs print net outflows for five "
    "sessions, or BTC loses $44,000 on a daily close."
)

def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, len(text)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars")

if __name__ == "__main__":
    main()
