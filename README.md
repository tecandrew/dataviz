# present-with-data

A skill for designing and coding data visualizations that carry a message.
Library defaults optimize for the analyst exploring data; this skill optimizes for the
reader who has thirty seconds.

## What it does

When an agent writes or reviews chart code, this skill makes it:

- Write the takeaway as one sentence before any plotting code, and derive every design
  choice from it
- Enforce the credibility non-negotiables: zero-baseline bars, no dual y-axes, no line
  smoothing, full data ranges or disclosed cuts, deliberate histogram bins
- Emphasize with gray context plus one accent, direct labels instead of legends,
  annotations on anomalies, and reference anchors
- Pick the chart form from the reader's question, including recognizing when the right
  answer is a table or small multiples
- Write insight titles ("Hardware is the only unit shrinking") instead of labels
  ("Revenue by business unit")
- Render the output and look at it before handing it over

It triggers on chart building, chart review, dashboard work, palette and title questions,
and "show me / visualize this" requests.

## Layout

```
present-with-data/
├── SKILL.md                    core rules, always loaded when triggered
├── references/
│   ├── chart-selection.md      form decision guide with tradeoffs
│   ├── emphasis.md             highlighting, annotation, panel techniques
│   ├── color-type.md           palettes (hex), CVD safety, fonts
│   ├── checklist.md            21-point pre-delivery check, partly automatable
│   ├── tables.md               when and how to design tables
│   ├── titles-language.md      power words, hype substitutions, prose rules
│   ├── presentation.md         deck framing, slide purposes, pushback handling
│   └── frameworks/             adapters: plotly, matplotlib/seaborn,
│                               marimo/polars/altair, recharts/evilcharts/shadcn
├── assets/
│   ├── pwd_theme.py            palettes, gray tokens, highlight_colors(),
│   │                           plotly template, matplotlib rcParams
│   └── pwd_theme.ts            same tokens for TypeScript, recharts prop presets
└── evals/
    ├── evals.json              4 baseline evals (v1, saturated at 100%)
    └── evals-hard.json         34 hard evals across 7 axes, for gating changes
```

References load on demand; only SKILL.md enters context when the skill triggers. The
theme assets are dependency-light and safe to vendor into a project.

## Using the theme assets directly

```python
from pwd_theme import PALETTES, GRAY, ACCENT, highlight_colors, apply_mpl_style
colors = highlight_colors(labels, focal="Enterprise")   # accent + muted gray
```

```ts
import { GRAY, ACCENT, highlightColors, RECHARTS } from "./pwd_theme";
<YAxis {...RECHARTS.yAxis} />   // zero baseline, quiet ticks
```

## Benchmark status

Iteration 1 (4 evals, with-skill vs no-skill): 100% vs 76% assertion pass rate, at
roughly 2.9x wall time and 2.3x tokens. The extra cost is mostly the render-and-verify
loop, which also catches real layout bugs.

Hard-set probes (8 runs): adversarial pressure, rule conflicts, encoding traps, and
framework transfer all pass. The confirmed failing region is data-grounded traps the
skill text does not cover, such as aggregating a file with duplicate keys without
checking (eval 32: shipped a region inflated 56% by retry duplicates). Known gap, left
open deliberately so the hard set works as a gate. See
`present-with-data-workspace/probe-hard/PROBE_RESULTS.md` alongside this directory.
