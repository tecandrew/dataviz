# Chart selection

Pick the form from the question the reader is holding, not from the dtype of the column.
The same dataframe supports a dozen legitimate charts; only a few answer the question.

## Contents

- [Comparing categories](#comparing-categories)
- [Change over time](#change-over-time)
- [Distribution](#distribution)
- [Parts of a whole](#parts-of-a-whole)
- [Relationships](#relationships)
- [Geography](#geography)
- [Flow](#flow)
- [When the answer is a table](#when-the-answer-is-a-table)
- [Selection heuristics in code](#selection-heuristics-in-code)

## Comparing categories

**Bar (horizontal).** Rankings and comparisons. The horizontal layout gives long category
names room, so reach for it whenever labels would be cramped or rotated in a vertical
chart. Rotated tick labels are a signal you picked the wrong orientation. Always sort by
value unless there is a natural order (time, size class, severity). Baseline at zero.

**Column (vertical).** Stronger visual punch because height differences read fast. Works
with short labels and few categories. Use when you want both the ranking and the specific
values to land.

**Stacked bar/column.** Tells two things at once: the total per category and its
composition. Works with a small number of subcategories where some segments are clearly
larger. Falls apart past four or five segments, and comparing a middle segment across
categories is genuinely hard because it has no common baseline. If the reader needs to
compare a specific segment, break it out or use panels instead.

**Grouped bars.** Fine when the raw levels are the story. If only the *difference* between
the groups matters, switch to variance bars or a dumbbell (see `emphasis.md`), because
grouped bars make the reader subtract in their head.

## Change over time

**Line.** The default for time series and the right answer most of the time. Best for
continuous data at regular intervals. Emphasizes trajectory and rate of change over
individual points. Keep it raw: no spline smoothing, ever. Truncating the y-axis is
acceptable here if the truncation is labeled, unlike bars.

**Area / stacked area.** Shows how components contribute to a total over time. Use when
you need both the overall trend and which parts drive it. Same segment-count discipline as
stacked bars.

**Slope chart.** Two time points only, one line per item. Strips out everything except
direction and magnitude of change, so winners and losers are immediately obvious. The right
tool for before/after and for ranking items by rate of change rather than absolute level.

**Small multiples of lines.** More than three or four series in one panel starts tangling.
See `emphasis.md`.

## Distribution

**Histogram.** The shape of one variable. Bin count matters more than anything else here:
start at `ceil(sqrt(n))` and adjust until the true structure appears. Too few bins hides
bimodality; too many turns sampling noise into apparent structure. Never accept the
library default silently.

**Box plot.** Compact comparison of several groups: median, quartiles, spread, outliers.
Use when the middle of the distribution is the question and you have multiple categories
side by side.

**Beeswarm / strip / jitter.** Every observation plotted. The right call when outliers
drive the conversation and you need the reader to see individual points rather than a
summary.

**Never show group means as bare bars when the shape matters.** Two groups can share a mean
and tell opposite stories. If distribution is relevant, show it.

## Parts of a whole

**Pie / donut.** Defensible with no more than four or five categories and one clearly
dominant slice, for a simple high-level message. Human angle comparison is poor, so anything
requiring the reader to rank similar slices should be a bar chart. Not banned, just narrow.

**Treemap.** Handles what pie cannot: many categories, nested hierarchy, area encoding
values. Good for exploring nested structure and spotting both the largest segments and
their internal composition.

**Stacked bar of one column.** Often a better "parts of a whole" than a pie, because length
comparisons beat angle comparisons.

## Relationships

**Scatter.** Two numeric variables, one point per observation. Reveals correlation,
clusters, and outliers that summary statistics hide. This is where a LOESS or best-fit
overlay belongs, unlike a time series.

**Bubble.** Scatter plus size for a third variable. Use when you need to know which points
matter most by magnitude while keeping their position in the two-dimensional relationship.
Encode by area, not radius, or you exaggerate. Cap the number of bubbles before it becomes
a soup.

## Geography

**Choropleth.** Color intensity per region. Powerful for spatial patterns and regional
differences. Normalize by population or area, since raw counts by region mostly reproduce a
population map and mislead. Use it to find clusters and hotspots, not to communicate exact
values, and pair with a table if the figures matter.

## Flow

**Sankey.** Source categories on the left, destinations on the right, ribbons sized by
volume. Two bar charts side by side never show how one thing became another; they are two
summaries sharing a label. When the question is "where did it go", the connection needs to
be the chart. Budget into spend, users into churned vs retained, traffic into conversions.

## When the answer is a table

Reach for rows and columns when:

- The audience is mixed and each person needs to look up their own line.
- Decisions depend on exact figures.
- Comparison runs both across columns and down rows.
- You need several dimensions present at once to support the point.

Tables introduce their own risks: distraction, overload, clutter. Design work in
`tables.md`.

## Selection heuristics in code

A rough programmatic guide when you have the dataframe but not yet the question. Treat it
as a prompt to think, not a decision procedure, since the takeaway sentence overrides it.

```python
def suggest_form(n_categories, has_time, n_numeric, needs_exact_values, n_series):
    if needs_exact_values:
        return "table"
    if has_time:
        if n_series > 4:
            return "small multiples of lines"
        return "line"          # raw, unsmoothed
    if n_numeric >= 2:
        return "scatter"       # bubble if a third magnitude variable matters
    if n_categories > 12:
        return "horizontal bar, sorted, or treemap if hierarchical"
    return "bar (long labels) or column (short labels)"
```

Two guardrails worth encoding as assertions in any plotting helper you write:

```python
assert not (chart_type in {"bar", "column"} and y_axis_min != 0), \
    "bar baselines must start at zero"
assert secondary_y is None, \
    "no dual axes; use panels or an indexed common scale"
```
