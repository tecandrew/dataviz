# Plotly

Plotly's defaults are built for interactive exploration: a legend, hover tooltips, a full
color cycle, autoscaled axes. Every one of those works against a reader who has thirty
seconds. Here is how each principle translates.

Import the bundled theme first so you are not retyping hex values:

```python
import sys; sys.path.insert(0, "path/to/present-with-data/assets")
from pwd_theme import PALETTES, GRAY, ACCENT, highlight_colors, register_plotly_template

register_plotly_template()          # registers "pwd" and makes it the default
```

## Zero baseline

Autoscale on a bar chart will happily start at 60. Set it explicitly:

```python
fig.update_yaxes(rangemode="tozero")            # simplest guard
fig.update_yaxes(range=[0, df["value"].max() * 1.15])   # explicit, leaves label headroom
```

For line charts, truncation is allowed but must be visible. Add a note rather than letting
the axis quietly mislead:

```python
fig.update_yaxes(range=[60, 100])
fig.add_annotation(text="Axis starts at 60", xref="paper", yref="paper",
                   x=0, y=-0.16, showarrow=False, font=dict(size=10, color=GRAY["axis"]))
```

## No smoothing

```python
fig.update_traces(line_shape="linear")     # never "spline"
```

`px.line(..., line_shape="spline")` is the trap. If you want a trend, add it as a separate
trace, or use `px.scatter(..., trendline="lowess")` which puts the fit where it belongs.

## No dual axis

Do not use `secondary_y`. Two alternatives:

```python
# Option A: index both series to a common baseline
idx = df.with_columns([
    (pl.col("revenue") / pl.col("revenue").first() * 100).alias("Revenue (index)"),
    (pl.col("visitors") / pl.col("visitors").first() * 100).alias("Visitors (index)"),
])

# Option B: stacked panels sharing the x-axis
from plotly.subplots import make_subplots
fig = make_subplots(rows=2, cols=1, shared_xaxes=True, vertical_spacing=0.08,
                    subplot_titles=("Revenue ($K)", "Visitors (K)"))
```

## Gray context, one accent

```python
labels = df["business_unit"].to_list()
fig = go.Figure(go.Bar(
    x=df["revenue"], y=labels, orientation="h",
    marker_color=highlight_colors(labels, focal="Hardware"),
    text=[f"{v:,.1f}" for v in df["revenue"]],
    textposition="outside",
))
fig.update_layout(showlegend=False)
```

For multi-line charts, mute in the trace loop rather than post-hoc:

```python
for name, sub in grouped:
    is_focal = name == focal
    fig.add_scatter(
        x=sub["date"], y=sub["value"], name=name, mode="lines",
        line=dict(color=ACCENT if is_focal else GRAY["muted"],
                  width=2.5 if is_focal else 1.2),
        hoverinfo="skip" if not is_focal else None,
    )
```

## Direct labels instead of a legend

```python
def label_line_ends(fig, x_pad=0.01):
    for tr in fig.data:
        if tr.mode and "lines" in tr.mode and len(tr.x):
            fig.add_annotation(
                x=tr.x[-1], y=tr.y[-1], text=f"  {tr.name}",
                showarrow=False, xanchor="left", yanchor="middle",
                font=dict(color=tr.line.color, size=12),
            )
    fig.update_layout(showlegend=False)
    fig.update_xaxes(domain=[0, 0.86])   # room for the labels
    return fig
```

`assets/pwd_theme.py` ships this as `label_line_ends`.

## Annotations, reference lines, shaded bands

```python
# a note on the thing that matters, describing meaning not value
fig.add_annotation(x="2024-02-04", y=3.1, text="Landing page bug<br>broke the funnel",
                   arrowhead=2, ax=40, ay=-45, align="left",
                   font=dict(size=11, color=GRAY["body"]))

# reference / target line
fig.add_hline(y=100, line_dash="dash", line_color=GRAY["axis"], line_width=1,
              annotation_text="Plan = 100", annotation_position="right")

# shaded period
fig.add_vrect(x0="2024-02-04", x1="2024-03-10", fillcolor=ACCENT, opacity=0.07,
              line_width=0, layer="below")

# timeline split at an event
fig.add_vline(x="2024-02-04", line_dash="dash", line_color=GRAY["axis"])
```

To color the segment after an event differently, split the series into two traces at the
event index rather than trying to style one trace conditionally.

## Coloring the gap to a benchmark

```python
plan = 100
over = [max(v - plan, 0) for v in vals]
under = [max(plan - v, 0) for v in vals]

fig = go.Figure()
fig.add_bar(x=cats, y=[min(v, plan) for v in vals], marker_color=GRAY["muted"],
            hoverinfo="skip")
fig.add_bar(x=cats, y=over,  marker_color="#b2182b", name="Over plan")
fig.add_bar(x=cats, y=under, marker_color="#2166ac", name="Under plan",
            base=[min(v, plan) for v in vals])
fig.update_layout(barmode="stack", showlegend=False)
fig.add_hline(y=plan, line_dash="dash", line_color=GRAY["body"])
```

## Small multiples

`facet_col` with a wrap is the fast path, and it shares scales by default, which is what you
want:

```python
fig = px.line(df, x="month", y="sales", facet_col="region", facet_col_wrap=3,
              facet_row_spacing=0.12, height=520)
fig.for_each_annotation(lambda a: a.update(text=a.text.split("=")[-1]))  # clean facet titles
fig.update_yaxes(matches="y")     # explicit: same scale everywhere
```

For the gray-context-plus-focal pattern inside each panel, use `make_subplots` and add all
series gray to every panel, then overlay the focal one:

```python
fig = make_subplots(rows=2, cols=3, shared_xaxes=True, shared_yaxes=True,
                    subplot_titles=regions)
for i, focal in enumerate(regions):
    r, c = divmod(i, 3); r += 1; c += 1
    for name, sub in grouped:
        focal_here = name == focal
        fig.add_scatter(x=sub["month"], y=sub["sales"], row=r, col=c, mode="lines",
                        line=dict(color=ACCENT if focal_here else GRAY["grid"],
                                  width=2.5 if focal_here else 1),
                        showlegend=False)
```

Per-panel headlines go in `subplot_titles`, and this is where you name the takeaway
("Atlas: steady leader") rather than repeating the category name.

## Title block

Plotly has no native subtitle. Use HTML in the title and a paper-anchored source line:

```python
fig.update_layout(
    title=dict(
        text=("<b>Hardware is the only unit shrinking</b>"
              "<br><span style='font-size:12px;color:#6b6b6b'>"
              "Revenue by business unit, FY2024. Growth is YoY % vs FY2023.</span>"),
        x=0, xanchor="left", y=0.95,
    ),
    margin=dict(t=90, l=10, r=10, b=60),
)
fig.add_annotation(text="Source: internal finance close, 2024-Q4",
                   xref="paper", yref="paper", x=0, y=-0.14,
                   showarrow=False, font=dict(size=10, color=GRAY["axis"]))
```

`assets/pwd_theme.py` ships this as `title_block(fig, headline, subtitle, source)`.

## Histogram bins

```python
import math
nbins = math.ceil(math.sqrt(len(values)))
fig = px.histogram(df, x="value", nbins=nbins)
```

Then look at the render and adjust. Never leave `nbins` unset.

## Static export

`fig.write_image()` needs `kaleido`. Charts destined for slides or PDFs should be exported at
`scale=2` and checked at final size, since item 5 of the checklist (text large enough) fails
silently at 1x.

```python
fig.write_image("chart.png", width=1000, height=560, scale=2)
```
