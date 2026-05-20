"""
Stage 3: features
- Read data/transformed/events.csv
- Add `duration_minutes`: duration_seconds / 60
- Add `weekday`: full day-of-week name of `date` (Monday, Tuesday, …, Sunday)
- Write to data/features/events.csv (same rows, original columns + two new ones)
"""

import pathlib
import pandas as pd

IN = pathlib.Path("data/transformed/events.csv")
OUT = pathlib.Path("data/features/events.csv")

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def main() -> None:
    df = pd.read_csv(IN)

    df["duration_minutes"] = df["duration_seconds"] / 60

    dates = pd.to_datetime(df["date"])
    df["weekday"] = dates.dt.day_name()

    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"features: wrote {len(df)} rows to {OUT}")


if __name__ == "__main__":
    main()
