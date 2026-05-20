import marimo

__generated_with = "0.13.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    return mo, pd


@app.cell
def _(pd):
    df = pd.read_csv("data/features/events.csv")
    df
    return (df,)


@app.cell
def _(df, mo):
    mo.md(f"## Event Duration Distribution\n\nLoaded **{len(df)}** events from the features pipeline.")
    return


@app.cell
def _(df, mo):
    chart = mo.ui.altair_chart if hasattr(mo.ui, "altair_chart") else None

    # Build a histogram using marimo's built-in plotting support
    import altair as alt

    hist = (
        alt.Chart(df)
        .mark_bar()
        .encode(
            x=alt.X(
                "duration_minutes:Q",
                bin=alt.Bin(maxbins=30),
                title="Duration (minutes)",
            ),
            y=alt.Y("count()", title="Number of Events"),
            tooltip=["count()"],
        )
        .properties(
            title="Distribution of Event Durations",
            width=600,
            height=350,
        )
    )

    mo.ui.altair_chart(hist)
    return alt, chart, hist


if __name__ == "__main__":
    app.run()
