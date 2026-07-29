# Matplotlib and seaborn

Matplotlib gives you full control and no opinions, so every principle here is something you
must add. Start from the bundled rcParams so the boring parts are already handled:

```python
import sys; sys.path.insert(0, "path/to/present-with-data/assets")
from pwd_theme import PALETTES, GRAY, ACCENT, highlight_colors, apply_mpl_style
apply_mpl_style()      # spines, gridlines, fonts, tick colors, tabular figures
```

## Zero baseline and spines

```python
ax.set_ylim(0, values.max() * 1.15)
ax.spines[["top", "right"]].set_visible(False)
ax.spines["left"].set_color(GRAY["grid"])
ax.grid(axis="y", color=GRAY["grid"], linewidth=0.6)
ax.set_axisbelow(True)
```

Drop the y-axis entirely when you have direct value labels on the bars. Two encodings of the
same number is clutter.

## Gray context, one accent

```python
ax.barh(labels, values, color=highlight_colors(labels, focal="Hardware"))
```

Multi-line:

```python
for name, sub in grouped:
    focal = name == series_of_interest
    ax.plot(sub["date"], sub["value"],
            color=ACCENT if focal else GRAY["muted"],
            linewidth=2.4 if focal else 1.0,
            zorder=3 if focal else 1)
```

`zorder` matters: without it the gray lines draw over the accent depending on iteration order.

## Direct labels

```python
# bar value labels
ax.bar_label(ax.containers[0], fmt="%.1f", padding=4, color=GRAY["body"], fontsize=11)

# line end labels
for name, sub in grouped:
    ax.annotate(f" {name}", xy=(sub["date"].iloc[-1], sub["value"].iloc[-1]),
                va="center", ha="left", color=color_for[name], fontsize=11,
                annotation_clip=False)
ax.margins(x=0.12)          # room for the labels
ax.legend().remove() if ax.get_legend() else None
```

## Annotations, reference lines, bands

```python
ax.annotate("Landing page bug\nbroke the funnel",
            xy=(event_x, event_y), xytext=(20, -40), textcoords="offset points",
            fontsize=10, color=GRAY["body"], ha="left",
            arrowprops=dict(arrowstyle="->", color=GRAY["axis"], lw=0.9))

ax.axhline(100, ls="--", lw=1, color=GRAY["axis"])
ax.text(ax.get_xlim()[1], 100, " Plan", va="center", fontsize=10, color=GRAY["axis"])

ax.axvspan(x0, x1, color=ACCENT, alpha=0.07, zorder=0)
ax.axvline(event_x, ls="--", lw=1, color=GRAY["axis"], zorder=2)
```

## Coloring the gap to a benchmark

```python
ax.bar(cats, [min(v, plan) for v in vals], color=GRAY["muted"])
ax.bar(cats, [max(v - plan, 0) for v in vals], bottom=plan, color="#b2182b")
ax.bar(cats, [max(plan - v, 0) for v in vals], bottom=[min(v, plan) for v in vals],
       color="#2166ac")
ax.axhline(plan, ls="--", lw=1, color=GRAY["body"])
```

## Variance bars and dumbbells

```python
# variance bars, color carrying direction
delta = curr - prev
ax.barh(regions, delta, color=["#2166ac" if d >= 0 else "#b2182b" for d in delta])
ax.axvline(0, color=GRAY["body"], lw=1)

# dumbbell
ax.hlines(regions, prev, curr, color=GRAY["muted"], lw=2, zorder=1)
ax.scatter(prev, regions, color=GRAY["muted"], s=60, zorder=2, label="2023")
ax.scatter(curr, regions, color=ACCENT, s=60, zorder=3, label="2024")
```

## Small multiples

```python
fig, axes = plt.subplots(2, 3, figsize=(12, 6), sharex=True, sharey=True)
for ax, focal in zip(axes.flat, regions):
    for name, sub in grouped:
        here = name == focal
        ax.plot(sub["month"], sub["sales"],
                color=ACCENT if here else GRAY["grid"],
                lw=2.2 if here else 0.9, zorder=3 if here else 1)
    ax.set_title(headlines[focal], loc="left", fontsize=11, color=GRAY["body"])
    ax.spines[["top", "right"]].set_visible(False)
fig.supylabel("Sales ($M)", fontsize=11, color=GRAY["axis"])
fig.tight_layout()
```

`sharex`/`sharey` is what makes the grid scannable. Turning it off means you have six charts
that look like a grid, which is worse than six separate charts.

## Title block

```python
fig.text(0.01, 0.98, "Hardware is the only unit shrinking",
         fontsize=15, fontweight="bold", color="#1a1a1a", va="top")
fig.text(0.01, 0.925, "Revenue by business unit, FY2024. Growth is YoY % vs FY2023.",
         fontsize=11, color=GRAY["axis"], va="top")
fig.text(0.01, 0.02, "Source: internal finance close, 2024-Q4",
         fontsize=9, color=GRAY["axis"])
fig.subplots_adjust(top=0.84, bottom=0.12)
```

Do not use `ax.set_title()` for the headline. Figure-level text left-aligns to the figure
rather than the axes, which reads as a headline instead of a caption.

## Histogram bins

```python
import math
ax.hist(values, bins=math.ceil(math.sqrt(len(values))), color=GRAY["muted"],
        edgecolor="white", linewidth=0.6)
```

## Seaborn notes

Seaborn's defaults conflict with several rules here, so override deliberately:

```python
sns.set_theme(style="whitegrid")
apply_mpl_style()        # call after set_theme; order matters
```

- `sns.barplot` adds error bars by default (`errorbar=None` to remove when they are not
  meaningful, keep them when uncertainty is real and the audience is technical).
- `sns.lineplot` aggregates and draws a confidence band. Pass `estimator=None` when plotting
  a single observed series, or you are showing a summary you did not intend.
- `sns.FacetGrid` and `relplot` handle small multiples well; pass `col_wrap` and let it share
  axes.
- The default palette is a qualitative cycle. Replace with `highlight_colors()` output or an
  explicit palette from `PALETTES`.

## Export

```python
fig.savefig("chart.png", dpi=200, bbox_inches="tight", facecolor="white")
```

`bbox_inches="tight"` will crop figure-level text if the margins are wrong. Check the output,
do not assume it saved what you saw.
