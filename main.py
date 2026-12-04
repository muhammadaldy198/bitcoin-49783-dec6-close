"""Write a short Bitcoin price forecast to /output/entry.txt."""

import os

FORECAST = (
    "BTC closes Dec 6 at $49,783: a one-third retrace of Friday's "
    "$54,349-to-$47,500 leg. That wick undercut the $48,100 "
    "long-term-holder cost basis after Dec 3's record ~$4B realized "
    "losses and $716M ETF outflow flushed sellers. Wrong below "
    "$47,500; room to $50,925."
)


def main() -> None:
    # The forecast must stay within the 1-280 character limit.
    assert 1 <= len(FORECAST) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(FORECAST)


if __name__ == "__main__":
    main()
