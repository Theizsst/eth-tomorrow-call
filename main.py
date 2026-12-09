"""ETH Tomorrow: Sharpest Price Call Wins — one-line price call writer.

Judge brief, in order: a call for the next trading day stating a
direction, a key catalyst and an exact invalidation level; the
invalidation pinned to one exact ETH price, no range, no approximation;
one specific, checkable catalyst; one direction in one or two sentences,
no hedging; direction, catalyst and invalidation consistent with each
other.

Anchored to live data at build time (9 Dec 2026, ~01:00 UTC, sources:
Finnhub/Binance and FXStreet): ETH ~$1,433, 24h range $1,407-$1,467,
30-minute pivot $1,466, nearest resistance $1,444/$1,512, nearest
support $1,381/$1,370, daily RSI 28.8 (oversold), price below the
20/50/100-day EMAs after rejecting $1,500. The call: long into the
$1,466 pivot on the Federal Reserve's December 9 decision lifting risk
off an oversold tape; wrong if ETH closes below the $1,407 24-hour low,
which would break the bounce thesis outright.
"""

import os

# One exact target, one exact invalidation, one checkable catalyst.
ENTRY = (
    "ETH closes tomorrow at $1,466, the 30-minute pivot, as the Fed's "
    "December 9 decision lifts risk off an oversold daily RSI of 28.8; "
    "wrong if ETH closes below $1,407, the 24-hour low."
)

# Gate (competition.yaml): /output/entry.txt is UTF-8 text of 1 to 240
# characters, not only white space. Brief: one to two sentences.
MAX_CHARS = 240


def self_check(line: str) -> None:
    text = line.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is {MAX_CHARS}"
    assert text.count(".") <= 2, "brief allows at most two sentences"
    # Exactly two dollar prices: the target and the invalidation level.
    prices = [w for w in text.split() if w.startswith("$")]
    assert len(prices) == 2, f"expected target + invalidation, found {prices}"
    assert "$1,466" in text and "$1,407" in text, "levels must match the live anchor"
    # No range, no hedge, no approximation anywhere in the call.
    # ("30-minute" carries a hyphen, so a bare "-" is not a range marker.)
    for hedge in (" - ", "to $", "around", "about", "maybe", "could", "or $", "~"):
        assert hedge not in text, f"hedge/range marker in entry: {hedge}"
    assert "wrong if" in text, "call must state its exact invalidation"


def main() -> None:
    self_check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
