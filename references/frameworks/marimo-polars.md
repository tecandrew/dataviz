# marimo, polars, and altair

marimo's reactive cells and polars' expression API change the ergonomics but not the
principles. The main thing this combination adds is that reactivity makes it easy to build
a chart whose *message changes* when a widget moves, which quietly breaks the takeaway
sentence. Handle that explicitly.

## Contents

- [Notebook structure](#notebook-structure)
- [Polars: prepare for presentation, not exploration](#polars-prepare-for-presentation-not-exploration)
- [Altair patterns](#altair-patterns)
- [Plotly inside marimo](#plotly-inside-marimo)
- [Reactive widgets and the takeaway problem](#reactive-widgets-and-the-takeaway-problem)
- [Tables in marimo](#tables-in-marimo)
- [Layout](#layout)

## Notebook structure

marimo notebooks are Python files with a cell dependency graph, so a presentation notebook
can be structured like a deck. Put the takeaway in a markdown cell above each chart, and it
doubles as the slide headline when exported:

```python
@app.cell
def _(mo):
    mo.md(
        """
        ### Hardware is the only unit shrinking
        Revenue by business unit, FY2024. Growth is YoY % vs FY2023.
        """
    )
```

Keep one chart per cell. A cell producing three charts is a cell you cannot reorder, and
reordering is how you find the right narrative sequence.

Export with `marimo export html --no-code` when the audience is not technical. Code cells
visible to a business reader are the same failure as opening a deck with a formula.

## Polars: prepare for presentation, not exploration

Do the ordering, labeling, and formatting in polars rather than in the chart call. It makes
the intent reviewable and the plotting code boring.

```python
import polars as pl

plot_df = (
    df.group_by("business_unit")
      .agg(pl.col("revenue").sum().alias("revenue"))
      .sort("revenue", descending=True)                    # checklist item 14
      .with_columns([
          pl.when(pl.col("business_unit") == focal)
            .then(pl.lit(ACCENT))
            .otherwise(pl.lit(GRAY["muted"]))
            .alias("color"),                                # emphasis as a column
          pl.col("revenue").round(1).alias("label"),         # one precision, item 3
      ])
)
```

Carrying the color as a column is the polars-idiomatic version of `highlight_colors()`, and
it survives a filter or a re-sort without the emphasis drifting off the wrong row.

Indexing to a common baseline, which is how you avoid a dual axis:

```python
indexed = df.with_columns([
    (pl.col(c) / pl.col(c).first() * 100).alias(f"{c} (index, first period = 100)")
    for c in ("revenue", "visitors")
])
```

Long form for faceting:

```python
long = plot_df.unpivot(index="month", on=["north", "south", "west"],
                       variable_name="region", value_name="sales")
```

Note: `melt` is deprecated in recent polars; `unpivot` is the current name. Altair and plotly
express both want long form, so make the reshape an explicit step rather than something the
plotting library infers.

## Altair patterns

Altair's grammar makes most of these principles a one-liner, and its defaults are closer to
correct than plotly's.

```python
import altair as alt

base = alt.Chart(plot_df.to_pandas())     # altair needs pandas or arrow

bar = base.mark_bar().encode(
    y=alt.Y("business_unit:N", sort="-x", title=None),
    x=alt.X("revenue:Q", title="Revenue ($M)",
            scale=alt.Scale(domainMin=0)),           # zero baseline
    color=alt.Color("color:N", scale=None, legend=None),   # colors from the column
)
labels = base.mark_text(align="left", dx=4, color=GRAY["body"]).encode(
    y=alt.Y("business_unit:N", sort="-x"), x="revenue:Q", text="label:Q",
)
(bar + labels).properties(
    title=alt.TitleParams(
        text="Hardware is the only unit shrinking",
        subtitle=["Revenue by business unit, FY2024.",
                  "Source: internal finance close, 2024-Q4."],
        anchor="start", fontSize=16, subtitleColor=GRAY["axis"],
    ),
    width=560, height=300,
).configure_view(stroke=None).configure_axis(
    grid=False, domainColor=GRAY["grid"], tickColor=GRAY["grid"],
    labelColor=GRAY["axis"], titleColor=GRAY["axis"],
)
```

Altair specifics worth knowing:

- `scale=None` on a color encoding means "these are literal colors", which is how you use a
  color column.
- `sort="-x"` sorts by the encoded value, which is cleaner than pre-sorting for display only.
- Small multiples: `.facet(column="region:N", columns=3)`. Altair shares scales across facets
  by default, which is the behavior you want. `.resolve_scale(y="independent")` breaks that
  and should be a deliberate, stated decision.
- Reference line: `alt.Chart(...).mark_rule(strokeDash=[4,4]).encode(y=alt.datum(100))`.
- Shaded band: `mark_rect` with `x=alt.datum(x0), x2=alt.datum(x1)` and low opacity.
- Never `interpolate="monotone"` or `"basis"` on a time series.
- Altair caps at 5000 rows by default; `alt.data_transformers.enable("vegafusion")` rather
  than silently sampling.

## Plotly inside marimo

Plotly figures render directly, and `mo.ui.plotly` gives you selection events back as a
reactive value. Follow `python-plotly.md` for the figure itself.

```python
@app.cell
def _(mo, fig):
    chart = mo.ui.plotly(fig)
    chart
```

## Reactive widgets and the takeaway problem

This is the failure mode specific to reactive notebooks. A slider that lets the reader change
the date window, the bin count, or the metric can turn a chart that says one thing into a
chart that says the opposite. Two ways to handle it:

**Constrain the control.** If the takeaway depends on the full range, do not offer a range
slider that can crop it. Offering a control that enables cherry-picking is cherry-picking with
extra steps.

**Or make the message reactive too.** Derive the headline from the data rather than hardcoding
it, so it stays true across every widget state:

```python
@app.cell
def _(mo, filtered, focal):
    row = filtered.filter(pl.col("unit") == focal)
    direction = "shrinking" if row["growth"][0] < 0 else "growing"
    mo.md(f"### {focal} is {direction} at {row['growth'][0]:+.1f}% YoY")
```

The second option is more work and almost always the right call in a dashboard, because a
hardcoded headline over a filtered chart is a correctness bug, not a styling issue.

## Tables in marimo

`mo.ui.table` handles sorting, search, and pagination, which covers the lookup case a table
exists for. It does not carry highlighting, in-cell bars, or heat shading, so when the table
needs emphasis, render styled HTML instead:

```python
mo.Html(styled_df.to_html())     # styled_df from references/tables.md
```

Pick one. An interactive table plus a hand-styled one is two tables the reader has to
reconcile.

## Layout

```python
mo.hstack([chart, mo.md(commentary)], widths=[0.6, 0.4])   # chart left, text right
mo.vstack([headline, chart, source_note])
```

These map onto the slide layouts in `presentation.md`, so a notebook built with them exports
into a deck without a redesign.
