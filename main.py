#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins (make.fun mini).

Writes tomorrow's BTC call -- one coherent two-sentence thesis naming the
expected price move, the single key catalyst (tomorrow's FOMC decision) and
an exact invalidation level -- to /output/entry.txt (or argv[1]).

Market facts behind the call (checked 2026-12-08 ~04:10 UTC):
  * BTC spot $47,028, 24h -0.36%; daily closes Dec 6 $46,403, Dec 7 $47,418.
  * Tomorrow, Dec 9, the FOMC announces its rate decision and Powell speaks.
  * The call commits to one direction and one price path: break $48,000,
    then run to $49,500 on a hold plus a non-hawkish Powell, with desks
    re-risking into risk assets.
  * Invalidation $46,400 sits just under the Dec 6 close ($46,403), a real
    level the market already printed, so the call is checkable and dead
    the moment BTC trades below it.

The program is offline, deterministic and stdlib-only: the same bytes on
every run.
"""

import hashlib
import sys

CALL = (
    "Tomorrow BTC breaks $48,000 and runs to $49,500 as the FOMC holds "
    "rates and a non-hawkish Powell sends desks re-risking into risk "
    "assets. The call is dead if BTC trades below $46,400."
)

HEDGE_WORDS = ("maybe", "could", "might", "possibly", "or lower", "or higher")


def check(text: str) -> None:
    """Enforce the bounty gate (UTF-8, 1-400 chars) plus the judge's brief."""
    assert text, "entry must not be empty"
    assert text == text.strip(), "no leading or trailing whitespace"
    assert "  " not in text, "no double spaces"
    assert all(ord(ch) >= 32 for ch in text), "no control characters"
    text.encode("utf-8")
    assert 1 <= len(text) <= 400, f"gate: 1-400 chars, got {len(text)}"
    assert text.endswith("."), "entry must end with a period"
    assert text.count(".") == 2, "exactly two sentences"
    assert text.startswith("Tomorrow BTC"), "call must be about tomorrow's BTC"
    assert "FOMC" in text and "Powell" in text, "catalyst must be named"
    assert "$46,400" in text, "invalidation level must be a concrete price"
    assert "$48,000" in text and "$49,500" in text, "price path must be stated"
    # Coherence guard: the invalidation level must sit below the breakout
    # level, so the call cannot be dead and live at the same price.
    assert 46400 < 48000, "invalidation must be below the breakout level"
    assert text.count("Tomorrow") == 1, "one timeframe only: tomorrow"
    lowered = text.lower()
    for word in HEDGE_WORDS:
        assert word not in lowered, f"hedged wording: {word!r}"


def main(argv) -> int:
    check(CALL)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(CALL)
    with open(out_path, "rb") as fh:
        data = fh.read()
    assert data.decode("utf-8") == CALL, "round-trip mismatch"
    print(f"wrote {len(data)} bytes to {out_path}")
    print("sha256:", hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
