---
name: dataviz-chart-understanding
description: >
  Design and code data visualizations that carry a message, not just data. Use this
  skill whenever you are writing or reviewing chart code in any language or library
  (plotly, matplotlib, altair, vega-lite, seaborn, recharts, evilcharts, shadcn charts,
  chart.js, d3, echarts, observable plot, ggplot2), building charts inside marimo or
  Jupyter notebooks, plotting from polars or pandas dataframes, building a dashboard
  or metrics page, writing chart titles or annotations, choosing colors or palettes for
  data, deciding which chart type fits a finding, formatting a data table, or when the
  user asks you to critique, clean up, or "make presentable" an existing chart, figure,
  dashboard, or slide. Also use it when the user hands you a dataset and asks "show me"
  or "visualize" anything, even if they never say the words chart or design. Prefer this
  skill over ad-hoc plotting defaults, because library defaults optimize for exploration
  and this skill optimizes for a reader who has thirty seconds.
---

# Present With Data

Library defaults are built for the person who already knows the data. This skill is for
the reader who does not: an executive, a client, a cross-functional partner, someone
scanning a dashboard between meetings. That reader gives a chart a few seconds and then
decides whether to engage. Every rule here exists to win those seconds.

## The one thing to do first

Before writing any plotting code, write the takeaway as a single declarative sentence.

```
takeaway = "Cloud and Analytics carry the growth; Hardware is the only unit shrinking."
```

Put it in a comment, a docstring, a variable, or a markdown cell. It is not ceremony.
Every downstream choice, chart type, what gets color, what gets annotated, what the title
says, is derived from that sentence. Skip it and you produce a chart *about* the data
rather than a chart that *says* something, and there is no mechanical way to recover.

If you genuinely cannot write the sentence yet, you are exploring, not presenting. Say so,
use library defaults, move fast, and come back to this skill when you know the point.

## Three forces that set the design

Every chart is pulled by audience, detail, and tone. Resolve them explicitly, because they
conflict and the resolution is a judgment call, not a default.

**Audience.** Readers arrive with mental templates for how a story like this usually looks.
Match the template and their effort goes into the insight. Break it and their effort goes
into navigation. Technical readers want verifiable: labeled axes, standard layouts, error
bars where uncertainty is real, nothing oversimplified, because they treat the chart as a
source to interrogate. Business readers want actionable: takeaway in the title, one thing
in color, gridlines and dense legends stripped out. Same data, two legitimately different
charts. Ask which one you are building, or infer it and say which you assumed.

**Detail.** How much can this reader hold at once? Crowding is the most common failure.
When in doubt, split (see panels below) rather than layer.

**Tone.** The chart sets a mood before anyone reads a label. Bright categorical colors and
a geometric display font on a chart of disease deaths creates a clash that costs you the
room. Match the palette and typography to the weight of the subject. This is the force
people forget.

## Non-negotiables

These are the mistakes that make a reader quietly stop trusting everything else you showed
them. They cost nothing to avoid and they are cheap to check in code.

- **Bar and column baselines start at zero.** Truncating exaggerates differences and reads
  as manipulation even when the numbers are right. Line charts may truncate when the
  break is labeled. In code: set the range explicitly rather than trusting autoscale.
- **No dual y-axes.** Two independent scales in one frame manufacture a relationship that
  may not exist. Use small multiples, an indexed common scale (both series as % of a
  baseline period), or two stacked panels sharing an x-axis.
- **No line smoothing on time series.** Spline/cardinal interpolation deletes the spikes
  and dips that are usually the story. Keep the raw line. If you want a trend, add a
  LOESS or best-fit line as a separate visible series, or use a scatter with a fit.
- **Show the full range, or say what you cut.** Trimming years, dropping categories, or
  choosing a flattering window destroys trust when someone notices. If you must filter,
  state the reason and the exclusion in the subtitle.
- **Two to three colors, no gradients on categories, no 3D, ever.** Decoration competes
  with data.
- **Label it.** Units, axis titles, a source line, correct spelling, consistent decimal
  places. Mixed precision (`10.0% / 15% / 3.456%`) reads as careless.
- **Bin histograms deliberately.** Start at `ceil(sqrt(n))` bins, then adjust until the
  real shape appears. Too few hides structure, too many manufactures noise. Never leave
  it to the default.

Before you hand anything over, run `references/checklist.md` (21 points). It catches the
boring failures that cost more credibility than any design choice.

## Emphasis: the reader should not have to hunt

A clean chart is table stakes. Making the insight unmissable is the job.

**Gray is the baseline, not a fallback.** Build the color array by comparing each series
or category against the focal one, rather than assigning colors by hand. This is the single
highest-leverage pattern in this skill and it generalizes across every library:

```python
colors = [ACCENT if label == focal else MUTED_GRAY for label in labels]
```

Context stays visible, volume turns down on everything that is not the point.

**Direct labels beat legends.** A legend makes the reader shuttle between key and data,
spending attention on the interface. Label the series at its last point, or the value at
the end of the bar, and delete the legend. Reach for a legend only when direct labels
would collide.

**Annotate the anomaly.** A spike with no note is a question you left for the reader. Put
a short phrase at the point, saying what happened, not what the value is.

**Anchor to a reference.** A target line, a shaded period, a marked peak, a prior-year
baseline. Anchors answer "is this normal?" without anyone asking. When the gap to the
benchmark *is* the story, color the gap itself rather than plotting raw values and leaving
the subtraction to the reader.

**Never ship a naked number.** `$8.75M` alone is unreadable, good or bad is unknowable.
Pair it with a comparison, a trend, or a band.

For the specific techniques (event splits, outlier spotlights, leader segments, variance
bars, dumbbells, distribution views, Sankeys) read `references/emphasis.md`.

## Split rather than crowd

One chart holds about one comparison. Several categories competing on one axis, or several
periods crowded into one panel, means the reader is doing untangling work that the code
should have done. Small multiples fix this: same axes, same scale, same layout across the
grid, only the focal series changes. Six tangled lines become six legible ones.

The gray trick composes with panels: in every panel draw all series faint gray, overlay
one in the accent. Focal story and context in a single read.

Panels can also carry a narrative, one headline per panel naming the takeaway, read left
to right and top to bottom. Splitting is rarely the wrong call. Crowding usually is.
Skip panels when one chart carries the whole point; adding them splits attention you
wanted concentrated. Details in `references/emphasis.md`.

## Choosing the form

Pick from the question, not the data type. Full decision guide with the tradeoffs of each
form in `references/chart-selection.md`. The short version:

| Question the reader has | Form |
| --- | --- |
| Which is bigger / how do these rank? | Bar (long labels) or column (short labels, few categories) |
| How did it change over time? | Line. Raw, unsmoothed |
| What made up the total, over time? | Stacked area |
| Who moved most between two points? | Slope chart |
| How is it spread / where are the outliers? | Histogram, box plot, or beeswarm |
| What share of the whole? | Pie only with ≤4-5 parts and one dominant; treemap when many or nested |
| Are these two things related? | Scatter; bubble for a third variable |
| Where, geographically? | Choropleth, normalized by population or area |
| Where did the volume go? | Sankey |
| What is the exact figure? | A table. This is a real answer, not a failure |

**Tables are a legitimate deliverable.** Use one when decisions depend on exact figures,
when a mixed room needs to look up their own line, or when the comparison runs both across
columns and down rows. Then design it: highlight the row that carries your point, strip
default borders and gridlines, zebra-shade long grids, sort by what drives the decision
rather than alphabetically, add in-cell bars or sparklines *beside* numbers never instead
of them, heat-shade a numeric column without drowning the digits. See
`references/tables.md`.

## Color and type

Decide the role of color before picking a palette: highlight one thing, group related
things, order a magnitude, or contrast two poles. Then the palette type follows: sequential
for ordered measures, diverging for deviation around a reference with a pale neutral
midpoint and symmetric arms, qualitative for unordered categories with equal visual weight.

Around 9.5% of people have a color vision difference, so color alone cannot be the only
channel. Add markers, patterns, direct labels, or position. Default to Okabe-Ito or Cividis
when the audience is unknown.

Type: a clean sans with lining and tabular figures so digits align in columns, 12px floor,
bold reserved for titles, key values, and totals.

Palette hex values, CVD-safe sets, and the font shortlist are in `references/color-type.md`.
Ready-to-import theme modules are in `assets/` (see below) so you are not retyping hex
codes.

## Titles do the arguing

The title is the most-read element and usually the most wasted. Make it carry the finding.

- Insight, not label. `Alpha and Beta command the highest prices` beats `Average price by brand`.
- 5-10 words. Overflow goes to a subtitle.
- Subtitle carries context: period, metric definition, units, exclusions, source.
- One strong verb, drawn from the power-word themes in `references/titles-language.md`.
- Clarity outranks punch. A vivid title that overstates the data is worse than a dull one.

The same discipline applies to any prose you generate around the chart, commit messages,
notebook markdown, alt text, the summary you hand back in chat: lead with the finding, cut
hedges, say the hard part first so the sentence ends on control, drop hype verbs in favor
of the actual numbers (`grew 14% over two weeks`, not `massive growth`). Rules and
substitution table in `references/titles-language.md`.

## Framework adapters

The principles are library-agnostic; the mechanics are not. Read the adapter for whatever
you are actually writing, it has the concrete calls for muting, direct labels, annotations,
zero baselines, panels, and theming:

- `references/frameworks/python-plotly.md` — plotly, plotly express, templates
- `references/frameworks/python-matplotlib.md` — matplotlib, seaborn
- `references/frameworks/marimo-polars.md` — marimo notebooks, polars pipelines, altair
- `references/frameworks/js-recharts.md` — recharts, evilcharts, shadcn charts, and the
  general React/SVG pattern

If the target library is not covered, apply the principles directly. Every one of them maps
to features every charting library has: per-point color arrays, text annotations, explicit
axis ranges, faceting or a grid of small charts, and turning the legend off.

## Bundled theme assets

Do not retype palettes or re-derive the muting helper on every task. Copy or import:

- `assets/pwd_theme.py` — palettes, gray tokens, `highlight_colors()`, a registered plotly
  template, matplotlib rcParams, direct-label and title-block helpers.
- `assets/pwd_theme.ts` — the same palettes and `highlightColors()` as typed exports, plus
  recharts-shaped tokens for axis, grid, and tooltip styling.

Both are dependency-light and safe to vendor into a project.

## Working process

1. Write the takeaway sentence.
2. Name the audience, the detail budget, and the tone.
3. Pick the form from the reader's question. Consider whether a table or panels serve better.
4. Build it: zero baseline, raw lines, gray context, one accent, direct labels, annotation
   on the thing that matters, reference anchor if there is one.
5. Write the insight title and the context subtitle with a source.
6. **Render it and actually look at the image.** Annotations collide with value labels,
   tight layouts crop figure text, long category names get clipped, and none of that is
   visible from the code. If you can view the output, view it. If you cannot, say so rather
   than implying you verified it.
7. Run the 21-point checklist. Fix what it catches.
8. Test it out of context: would a stranger get the point with no narration? If not, the
   chart is not done, and the usual fix is a better title or one more annotation.

When you are reviewing someone else's chart rather than building one, run the same steps
as a diff: state what you infer the takeaway to be, then name where the chart fights it.
Lead with the credibility issues, since those cost the most, then emphasis, then polish.

## Deck and delivery context

When the chart is going into a deck or a meeting rather than a notebook or an app, the
framing around it matters as much as the chart. Slide purposes, alignment structures,
storyboarding, layout patterns, handling pushback, and audience recovery are in
`references/presentation.md`. Read it when the deliverable is a presentation.
