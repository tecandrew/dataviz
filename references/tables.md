# Tables

Charts grab attention. When the audience needs to look up a value, compare across
dimensions, or quote a number precisely, a table wins. Choosing one is not a failure to
visualize; it is matching the form to the question.

## When a table is the right answer

- Mixed audience where each person needs to find their own row.
- Decisions depend on exact figures.
- Comparison runs both across columns and down rows.
- Several dimensions must be present at once to support the point.

Tables bring their own risks: distraction, overload, clutter. What starts as flexibility
becomes noise. The six techniques below are what makes a table support lookup without losing
the message.

## Six design moves

### 1. Highlight your key point

In a mixed room everyone hunts for their line. If you have a specific point to make and the
table is not built for fast lookup, people zone out or interrupt. Fill the row or column
that drives your point with a soft tint. It keeps them anchored to your message while still
letting them find their own numbers.

### 2. Reduce visual clutter

Table software defaults to heavy borders and gridlines that compete with the data. Strip
them. Keep a rule under the header and maybe above a total; drop the rest. White space is
the tool. A clean table reads as confidence.

### 3. Zebra shading

Long tables demand visual tracking, and when the eye loses its place you lose the thread.
Light gray on alternate rows (`#f7f7f7`) keeps readers locked to the right line without
adding a color to your scheme.

### 4. Sort strategically

Default sort order hides insights. Alphabetical is convenient for data entry and scatters
your high and low performers randomly. Sort by what drives the decision: alphabetical only
when lookup is the actual job, time order for trends, metric order to surface outliers.
This is one line of code and it changes what the reader notices first.

### 5. In-cell visuals

Numbers stacked row by row take effort to compare. A thin horizontal bar shows magnitude; a
sparkline shows trend. Place them *beside* the number, never instead of it. The number is
the reason someone chose a table.

### 6. Heat map shading

Scanning rows of similar values for highs and lows strains attention. Shade one numeric
column light to dark so extremes surface. Keep the digits legible: if the fill is dark
enough to fight the text, it is too dark. Shade one column, not the whole grid, unless the
grid genuinely is a matrix.

## Formatting rules that always apply

- Right-align numbers, left-align text. Decimal points should line up.
- Tabular figures (`font-variant-numeric: tabular-nums`) so digits occupy equal width.
- One precision per column. Not `3.4`, `3.42`, `3`.
- Units in the header, not repeated in every cell: `Revenue ($M)`, not `$312.7M` per row.
- Thousands separators, and K/M/B suffixes for large figures.
- Negative numbers consistently signed. Parentheses or minus, pick one.

## Implementation notes

**pandas / polars → styled HTML**

```python
(df.style
   .hide(axis="index")
   .format({"Revenue ($M)": "{:,.1f}", "YoY Growth %": "{:+.1f}%"})
   .background_gradient(subset=["Revenue ($M)"], cmap="Blues", vmin=0)
   .apply(lambda r: ["background-color: #fff4e6"] * len(r)
          if r["Business Unit"] == focal else [""] * len(r), axis=1)
   .set_table_styles([
       {"selector": "th", "props": "border:0; border-bottom:1px solid #cfcfcf; text-align:left"},
       {"selector": "td", "props": "border:0; padding:6px 10px"},
       {"selector": "tbody tr:nth-child(even)", "props": "background-color:#f7f7f7"},
   ]))
```

Polars has no styler; convert with `df.to_pandas()` at the presentation boundary only, and
keep the transformation pipeline in polars.

**Grid.js / TanStack Table / shadcn Table** — same principles: no vertical borders, a single
header rule, `even:bg-muted/40` for zebra, a `bg-accent/10` class on the focal row, and an
inline `<div>` bar whose width is `value / max * 100%` rendered next to the formatted number.

**marimo** — `mo.ui.table` gives sorting and search for free, which covers the lookup case.
When you need highlighting and in-cell bars, render styled HTML with `mo.Html` instead, since
the interactive table will not carry your emphasis.
