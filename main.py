"""BTC Tomorrow: Sharpest Price Call Wins.

Deterministic, offline entry. Writes one committed BTC call for tomorrow
(9 Dec 2026) to /output/entry.txt.

Thesis (researched 8 Dec 2026, ~07:50 WIB):
- BTC ~$47,500, rebounding +16% off the $40,844 low of 5 Dec after the
  OpenAI/Anthropic statement eased quantum-cryptography fears.
- The Fed decides rates tomorrow, 9 Dec: a 25bp hike to 4.00-4.25% is
  fully priced (100% odds), so the surprise asymmetry favours the
  uncertainty premium unwinding, not fresh selling.
- US spot BTC ETFs still bled $1.8B last week, so the call is capped at
  the $50,000 round number, not a full V-recovery.
- Invalidation: a daily close below $45,000 (the published bearish
  trigger) kills the call.
- Gate check: the call is one sentence, well under 400 characters.
"""

CALL = (
    "Tomorrow BTC pushes to $50,000 as the Fed delivers its fully-priced "
    "25bp hike to 4.00-4.25% and the uncertainty premium built up since "
    "the $40,844 quantum-scare low unwinds into the round-number magnet; "
    "a daily close below $45,000 kills the call."
)


def main() -> None:
    import os

    text = CALL
    assert 1 <= len(text) <= 400, f"call length {len(text)} out of gate range"
    assert text.strip(), "call must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
