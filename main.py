#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — deterministic entry."""
import os

ENTRY = (
    "Long ETH tomorrow: it closes at $3,247.50 after US CPI at 08:30 ET "
    "prints 2.6% YoY, below the 2.8% consensus, forcing rate-cut repricing. "
    "Invalidation: any ETH trade at $2,981.25 tomorrow proves this call wrong."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
