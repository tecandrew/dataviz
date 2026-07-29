# Recharts, evilcharts, shadcn charts, and React/SVG generally

Recharts is the base layer under evilcharts and shadcn/ui charts, so the patterns here apply
to all three. Import the theme tokens rather than inlining hex values:

```ts
import { PALETTES, GRAY, ACCENT, highlightColors } from "@/lib/pwd-theme";
```

## Contents

- [Zero baseline](#zero-baseline)
- [No smoothing](#no-smoothing)
- [No dual axis](#no-dual-axis)
- [Gray context, one accent](#gray-context-one-accent)
- [Direct labels instead of a legend](#direct-labels-instead-of-a-legend)
- [Reference lines, bands, event splits](#reference-lines-bands-event-splits)
- [Small multiples](#small-multiples)
- [Title block](#title-block)
- [Axis and grid styling](#axis-and-grid-styling)
- [evilcharts and shadcn notes](#evilcharts-and-shadcn-notes)
- [Accessibility](#accessibility)

## Zero baseline

Recharts autoscales, so state the domain:

```tsx
<YAxis domain={[0, "dataMax"]} />
// or, with headroom for outside labels:
<YAxis domain={[0, (max: number) => Math.ceil(max * 1.15)]} />
```

`domain={["dataMin", "dataMax"]}` on a bar chart is the truncated-axis bug. For line charts a
non-zero floor is allowed if you label it, which means an actual visible note, not just the
tick values.

## No smoothing

```tsx
<Line type="linear" dot={false} />   // never type="monotone" or "basis"
```

`type="monotone"` is in most Recharts examples and in the shadcn chart templates. It is the
single most common violation in React chart code. Change it.

## No dual axis

Do not use two `<YAxis yAxisId>` entries with different domains. Either index both series to
a shared baseline in the data layer, or render two `<ResponsiveContainer>` blocks stacked with
the same `<XAxis>` config, which is the small-multiples answer.

## Gray context, one accent

Bars, colored per datum with `<Cell>`:

```tsx
<Bar dataKey="revenue" radius={[0, 4, 4, 0]} isAnimationActive={false}>
  {data.map((d) => (
    <Cell key={d.unit} fill={d.unit === focal ? ACCENT : GRAY.muted} />
  ))}
</Bar>
```

Lines, mapped from the series list so the intent lives in one place:

```tsx
{series.map((s) => {
  const isFocal = s === focal;
  return (
    <Line
      key={s}
      dataKey={s}
      type="linear"
      dot={false}
      stroke={isFocal ? ACCENT : GRAY.muted}
      strokeWidth={isFocal ? 2.5 : 1.2}
      // draw focal last so it sits on top
    />
  );
})}
```

Recharts paints in child order, so sort the series array to put the focal one last. Otherwise
gray lines cover the accent.

## Direct labels instead of a legend

Drop `<Legend />`. Two mechanisms:

```tsx
// value labels on bars
<Bar dataKey="revenue">
  <LabelList dataKey="revenue" position="right" fill={GRAY.body}
             formatter={(v: number) => v.toFixed(1)} />
</Bar>

// series name at the end of a line
<Line dataKey={s} ...>
  <LabelList dataKey={s} position="right" content={({ index, x, y, value }) =>
    index === data.length - 1
      ? <text x={Number(x) + 6} y={y} fill={colorFor[s]} fontSize={12}
              dominantBaseline="middle">{s}</text>
      : null
  } />
</Line>
```

Add right margin on the container so the labels are not clipped:
`<LineChart margin={{ top: 8, right: 72, bottom: 8, left: 8 }}>`.

## Reference lines, bands, event splits

```tsx
<ReferenceLine y={100} stroke={GRAY.axis} strokeDasharray="4 4"
  label={{ value: "Plan", position: "right", fill: GRAY.axis, fontSize: 11 }} />

<ReferenceArea x1="2024-02-04" x2="2024-03-10" fill={ACCENT} fillOpacity={0.07}
  strokeOpacity={0} />

<ReferenceLine x="2024-02-04" stroke={GRAY.axis} strokeDasharray="4 4"
  label={{ value: "Bug shipped", position: "top", fill: GRAY.body, fontSize: 11 }} />

<ReferenceDot x={peakX} y={peakY} r={5} fill={ACCENT} stroke="white" strokeWidth={2} />
```

To color a line differently after an event, split the data into two keys, with `null` on the
inactive side of the split, and render two `<Line>` components:

```ts
const split = data.map((d) => ({
  ...d,
  before: d.date <= EVENT ? d.value : null,
  after:  d.date >= EVENT ? d.value : null,   // overlap by one point so it connects
}));
```

Recharts skips `null` by default, so no `connectNulls` needed, and the one-point overlap is
what prevents a visible gap.

## Small multiples

A CSS grid of small `<ResponsiveContainer>` charts, sharing an explicit domain:

```tsx
const domain: [number, number] = [0, Math.ceil(globalMax * 1.1)];

<div className="grid grid-cols-3 gap-4">
  {regions.map((r) => (
    <div key={r}>
      <p className="text-sm font-medium text-foreground">{headlines[r]}</p>
      <ResponsiveContainer width="100%" height={160}>
        <LineChart data={data} margin={{ top: 4, right: 8, bottom: 4, left: 0 }}>
          <XAxis dataKey="month" hide={r !== regions.at(-1)} />
          <YAxis domain={domain} width={36} />
          {regions.map((s) => (
            <Line key={s} dataKey={s} type="linear" dot={false}
                  stroke={s === r ? ACCENT : GRAY.grid}
                  strokeWidth={s === r ? 2.2 : 1} />
          ))}
        </LineChart>
      </ResponsiveContainer>
    </div>
  ))}
</div>
```

The shared `domain` constant is what makes it a grid rather than nine unrelated charts. Compute
it once from the full dataset.

## Title block

Recharts has no title primitive, so it is markup. That is an advantage: real HTML typography.

```tsx
<figure className="space-y-1">
  <h3 className="text-base font-semibold tracking-tight">
    Hardware is the only unit shrinking
  </h3>
  <p className="text-xs text-muted-foreground">
    Revenue by business unit, FY2024. Growth is YoY % vs FY2023.
  </p>
  <ResponsiveContainer width="100%" height={320}>{/* chart */}</ResponsiveContainer>
  <figcaption className="text-[10px] text-muted-foreground">
    Source: internal finance close, 2024-Q4
  </figcaption>
</figure>
```

## Axis and grid styling

```tsx
<CartesianGrid vertical={false} stroke={GRAY.grid} strokeWidth={0.6} />
<XAxis dataKey="month" tickLine={false} axisLine={{ stroke: GRAY.grid }}
       tick={{ fill: GRAY.axis, fontSize: 12 }} />
<YAxis tickLine={false} axisLine={false} width={44}
       tick={{ fill: GRAY.axis, fontSize: 12 }}
       tickFormatter={(v) => `$${v}M`} />
```

Horizontal gridlines only, no tick marks, no axis line on the value axis, units in the
formatter. Drop the y-axis entirely when every bar has a direct value label.

Also worth setting globally: `font-variant-numeric: tabular-nums` on the chart container so
digits keep column alignment, and `isAnimationActive={false}` on anything that will be
screenshotted for a deck.

## evilcharts and shadcn notes

Both wrap Recharts, so everything above applies to the underlying components.

- shadcn's `ChartContainer` + `ChartConfig` maps series keys to labels and CSS variables. Set
  your accent and gray as `--chart-1` and `--chart-2` rather than hardcoding, so dark mode
  works.
- shadcn chart templates ship `type="monotone"` and a `<ChartLegend>`. Both violate the rules
  above. Change the interpolation, and replace the legend with direct labels.
- Gradient fills are a signature of these libraries and are decoration on a categorical
  encoding. A subtle vertical gradient under a single area line is defensible as tone; a
  gradient distinguishing categories is not, because it makes the same category read as two
  values.
- Animated entry looks good in a product and hurts in a screenshot or a live demo where the
  reader is trying to read values. Disable it for presentation contexts.
- `ChartTooltip` is genuinely useful in an app and irrelevant in a static export. Hover is not
  a substitute for a direct label; if the value matters, it should be visible without
  interaction.

## Accessibility

Recharts supports `accessibilityLayer` for keyboard navigation. Beyond that, since color alone
cannot carry meaning: `strokeDasharray` per series, distinct `dot` shapes via a custom `dot`
renderer, and direct labels. Add `role="img"` and an `aria-label` carrying the takeaway
sentence on the figure, which is the same sentence you already wrote.
