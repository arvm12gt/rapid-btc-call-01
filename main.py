#!/usr/bin/env python3
"""Rapid BTC Call Sprint — writes one committed Bitcoin price call.

The call is grounded in the market as of 2026-12-05 ~08:40 CST:
BTC ~$45,000-45,900 after falling below $46,000 late Dec 4 UTC, down ~14%
in 24h, intraday low $42,000; the $42,000-43,000 area is the remaining
sell-side liquidity / next support. The crash driver is the US NSA/CISA
post-quantum cryptography warning (Dec 3) plus AI-stock selloff contagion.
"""

import os

CALL = (
    "Bitcoin reclaims $46,000 within 48 hours after sweeping "
    "$42,000 liquidity, as the quantum-warning flush resets "
    "funding and forced sellers run dry."
)


def main() -> None:
    text = CALL.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, cap is 160"
    assert text.count("\n") == 0, "entry must be a single line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
