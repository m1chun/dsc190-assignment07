"""
Stage 2: transform
- Read data/clean/events.csv
- Add a `date` column (YYYY-MM-DD) extracted from `timestamp`
- Write to data/transformed/events.csv
"""

import pathlib
import pandas as pd

IN = pathlib.Path("data/clean/events.csv")
OUT = pathlib.Path("data/transformed/events.csv")


def main() -> None:
    df = pd.read_csv(IN)

    # timestamp is already ISO 8601 — extract just the date portion
    df["date"] = pd.to_datetime(df["timestamp"]).dt.strftime("%Y-%m-%d")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"transform: wrote {len(df)} rows to {OUT}")


if __name__ == "__main__":
    main()
