"""Funniest Forecast for a City That Isn't - make.fun entry.

Writes exactly one line: the funniest weather forecast for Drizzlewick,
a city that does not exist. Python 3.13, stdlib only, no network,
fully deterministic.
"""

import os
from pathlib import Path

FORECAST = (
    "Drizzlewick: light rain, heavy sarcasm, and a 100% chance "
    "the sun files a formal complaint by noon; bring a towel."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = Path(OUTPUT_DIR) / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(FORECAST + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
