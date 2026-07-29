# Emphasis, direction, and panels

Techniques for making the insight land, with the reasoning for when each applies. All of
them are cheap in code and all of them are about moving work off the reader.

## Contents

- [The base moves](#the-base-moves)
- [Directing attention](#directing-attention)
- [Reframing the chart around the point](#reframing-the-chart-around-the-point)
- [Small multiples](#small-multiples)
- [Composable code pattern](#composable-code-pattern)

## The base moves

### Direct labels instead of a legend

A legend forces the reader to shuttle between key and data, decoding colors instead of
reading the insight. Put the label where the data is: at the last point of each line, or at
the end of each bar. Then turn the legend off.

Reach for a legend only when direct labels would collide, and even then consider labeling
the two or three series that matter and graying the rest without labels.

### Highlight one thing

Not everything deserves equal weight. Give the focal series or category the accent color,
push everything else to a quiet gray. You are not deleting context, you are turning down
the volume. Build the color array from a comparison rather than assigning colors manually,
so the intent is in the code and survives a data change:

```python
colors = [ACCENT if c == focal else MUTED for c in categories]
```

### Callouts and annotations

Readers do not know what they are supposed to notice. A short note on a spike or drop saves
them the guesswork. Annotate meaning, not the value: "Bug shipped, funnel broke" beats
"4.1%". Place it where the eye already is, next to the feature it explains.

**Collision is the recurring bug here.** Direct labels and annotations compete for the same
empty space, and the overlap is invisible in the code. It shows up as unreadable overlapping
text in the render, which is worse than having neither. Practical defenses: point the
annotation into the empty region of the plot (below a rising line, above a short bar, into
the margin) rather than toward the nearest gap; offset in points rather than data
coordinates so it survives a data change; give the annotation its own row of vertical space
by extending the axis limit; and put long notes on two short lines instead of one long one.
Then render it and look. Every time.

### Visual anchors

Shaded regions for a period, a bold line for a target, a marked dot on the peak. Signposts,
not decoration. The best ones are subtle enough to guide without hijacking the view.

### Context makes numbers meaningful

`$8.75M` alone cannot be judged. Add a prior-year baseline, a comparison, a reference line,
or a shaded normal band. Context answers "is this normal?" before the reader has to ask.
This applies to KPI tiles and metric cards as much as to charts, and it is the most
commonly skipped step in dashboard work.

## Directing attention

### Split the line at the event

Vertical dashed line at the moment something happened, and a different color for the
segment after it. This forces before/after thinking instead of one continuous trend.

Use it when something clearly split the timeline: launch, policy change, leadership
transition, market shock. If the causal link is still in dispute, keep one color and use a
labeled annotation instead, because recoloring the segment implies causation you have not
established. That restraint is the whole point of the technique.

### Spotlight the outlier

One point in accent with a label, the rest of the scatter in quiet gray. Right when the
exception *is* the story rather than the overall pattern. Always pair color with a label:
a lone red dot still asks the reader to work out what they are looking at.

### Show the leader, not the race

A rank chart answers "who was ahead" directly but throws away the values, hiding whether
the race was close. Better compromise: keep the line chart, mute all series to gray, and
color only the segment where each series held the lead. The reader gets the underlying
values and the era each leader owned in one read.

## Reframing the chart around the point

These change the chart itself rather than styling it, so they are the higher-leverage moves.
Choose based on whether the reader needs the levels, the gap, or both.

### Highlight around the anchor

Most charts plot raw values and leave the reader to eyeball the distance to the benchmark.
If the benchmark is the story, build the chart around it. Variants, in increasing
directness:

| Variant | What it does | Use when |
| --- | --- | --- |
| Reference line only | Plan/target drawn across plain bars | Reader mainly needs the values |
| Overage caps | Color the portion above plan; under-plan bars fade to gray | Exceeding is the story |
| Gap fill | Color the space between a short bar and the plan; over-plan bars fade | Shortfall is the story |
| Deviation bars | Plot distance from plan, zero-centered | Only the gap matters |

Coloring the gap moves the insight out of the reader's head and onto the page, so the room
aligns on the deviation without anyone arguing for it. Most of the work in a meeting is
getting everyone to see the same thing the same way.

### Show the difference instead of the numbers

- Raw numbers carry the story → grouped bars, both periods labeled.
- Only the comparison matters → variance bars from zero, color carrying direction.
- Both matter but attention belongs on the change → dumbbell: both values as dots, the
  connecting line as the focus.

### Show the distribution, not just the mean

A bar of group means is tidy and hides the shape underneath. Bimodal and skewed groups
collapse into one number each. Pick the view that matches the question: beeswarm when
outliers drive the conversation, box plot when the middle of the distribution matters,
histogram when the shape itself is the story.

### Show the flow

When the story is movement between states, use a Sankey. See `chart-selection.md`.

## Small multiples

One chart holds about one comparison. Several crowded in means the reader untangles what
your code should have handled.

**Same chart, many times.** One panel per category, identical axes and scale across the
grid, only the focal data changes. Six tangled lines become six legible ones. The gray trick
composes: in each panel, draw every series faint gray and overlay the focal one in accent,
so each panel carries both its own story and the surrounding context.

Sharing scale across panels is what makes the grid scannable. If one panel needs its own
scale, you have two charts, not a grid, and you should say so.

**One story per panel.** Each panel gets a short headline naming the takeaway rather than
leaving the reader to infer it: "Atlas: steady leader", "Borealis: late surge", "Cobalt:
slow climb", "Drift: stalled". The chart stops being a comparison and reads as a short
narrative.

**Build the story in panels.** For sequential rather than comparative stories, each panel
adds one beat: panel one sets the scene, two surfaces the surprise, three explains the
cause, four lands the conclusion. Works because people read charts the way they read text,
left to right and top to bottom. Annotations act as the sentences connecting the beats.

**Declutter reactions to one event.** One event hits every metric differently: signups
surge, conversion dips, tickets spike, active users barely move. All on one chart with a
shaded band behind, the lines crowd and the reader has to work out which did what. One
metric per panel, same shaded band and same window in each, others faint gray for context.
The reader walks the reactions one at a time.

**When to skip panels.** One striking trend, one clean ranking, one decision to act on.
Adding panels there splits the attention you wanted concentrated. Splitting is rarely the
wrong call, though. Crowding usually is.

## Composable code pattern

Emphasis decisions are data, not branching logic. Keeping them in one object makes the
intent reviewable and keeps the plotting call boring:

```python
from dataclasses import dataclass, field

@dataclass
class Emphasis:
    focal: str | None = None          # series or category to accent
    annotations: list[tuple] = field(default_factory=list)  # (x, y, "what happened")
    reference: float | None = None    # target / plan / prior-year baseline
    shade: tuple | None = None        # (x0, x1) period to band
    event: object | None = None       # x position of a timeline split
    direct_labels: bool = True
    legend: bool = False
```

Then a single `apply_emphasis(fig, emphasis)` per library, and the same call site works
whether the chart is one panel or a grid. The adapters in `frameworks/` show the concrete
implementation for plotly, matplotlib, altair/marimo, and recharts.
