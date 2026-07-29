/**
 * Present With Data: palettes, gray tokens, and emphasis helpers.
 *
 * Zero dependencies. Safe to vendor into any React / SVG charting project.
 *
 *   import { PALETTES, GRAY, ACCENT, highlightColors } from "@/lib/pwd-theme";
 */

// ------------------------------------------------------------------ palettes

export const PALETTES = {
  sequential: {
    /** perceptually uniform; safe default for ordered measures */
    viridis: ["#440154", "#3b528b", "#21918c", "#5dc863", "#aadc32", "#fde725"],
    /** density and rates */
    blues: ["#f7fbff", "#deebf7", "#c6dbef", "#9ecae1", "#6baed6", "#3182bd", "#08519c"],
    /** works on dark backgrounds */
    magma: ["#000004", "#2c115f", "#721f81", "#b73779", "#f1605d", "#fe9f6d"],
    /** magnitude without hue bias */
    gray: ["#f7f7f7", "#e3e3e3", "#cfcfcf", "#b1b1b1", "#8e8e8e", "#6b6b6b", "#3b3b3b"],
    /** uniform steps, limited hue shift, CVD-safe */
    cividis: ["#00204c", "#00366e", "#365c8d", "#6599ad", "#a3d1a5", "#e9e29c"],
  },
  diverging: {
    /** deviation around a midpoint */
    rdbu: ["#2166ac", "#67a9cf", "#d1e5f0", "#f7f7f7", "#fddbc7", "#ef8a62", "#b2182b"],
    /** balanced cool and warm */
    brbg: ["#8c510a", "#d8b365", "#f6e8c3", "#f5f5f5", "#c7eae5", "#5ab4ac", "#01665e"],
    /** when red/green would confuse */
    piyg: ["#8e0152", "#c51b7d", "#fa9fb5", "#f7f7f7", "#bfd3e6", "#4daf4a", "#276419"],
    /** two-class and bivariate legends, CVD-safe */
    blor: ["#2c7bb6", "#abd9e9", "#fee090", "#fdae61", "#d73027"],
  },
  qualitative: {
    /** CVD friendly and distinct; default when the audience is unknown */
    okabeIto: [
      "#000000", "#e69f00", "#56b4e9", "#009e73",
      "#f0e442", "#0072b2", "#d55e00", "#cc79a7",
    ],
    /** strong default for many categories */
    tableau10: [
      "#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f",
      "#edc948", "#b07aa1", "#ff9da7", "#9c755f", "#bab0ac",
    ],
    /** when tone should stay calm; good for grave subjects */
    mutedNature: ["#35524a", "#627c85", "#a1b57d", "#e6c79c", "#9d5c63", "#3e4e50"],
  },
} as const;

// ------------------------------------------------------------------ tokens

export const GRAY = {
  /** context series, de-emphasized categories */
  muted: "#b1b1b1",
  /** axis titles, tick labels, source line */
  axis: "#6b6b6b",
  /** value labels, annotation text */
  body: "#3b3b3b",
  /** gridlines, faintest series inside a panel */
  grid: "#e3e3e3",
  /** alternate table rows */
  zebra: "#f7f7f7",
} as const;

/** Okabe-Ito vermillion; survives CVD simulation against gray */
export const ACCENT = "#d55e00";
/** Okabe-Ito blue, for a second focal series */
export const ACCENT_ALT = "#0072b2";
/** favourable deviation */
export const POS = "#2166ac";
/** unfavourable deviation */
export const NEG = "#b2182b";

export const FONTS = {
  default: "Inter, system-ui, sans-serif",
  accessible: "'Atkinson Hyperlegible', Inter, sans-serif",
  authoritative: "'Public Sans', 'IBM Plex Sans', sans-serif",
  dense: "'Fira Sans', 'IBM Plex Sans', sans-serif",
} as const;

// ------------------------------------------------------------------ helpers

/**
 * One accent for the focal label(s), muted gray for the rest.
 *
 * Deriving the array from a comparison rather than assigning colors by hand keeps the
 * emphasis attached to the meaning instead of an index, so it survives a re-sort or a
 * filter without highlighting the wrong row.
 */
export function highlightColors(
  labels: readonly string[],
  focal?: string | readonly string[],
  accent: string = ACCENT,
  muted: string = GRAY.muted,
): string[] {
  if (!focal) return labels.map(() => muted);
  const set = new Set(typeof focal === "string" ? [focal] : focal);
  return labels.map((l) => (set.has(l) ? accent : muted));
}

/** Starting bin count for a histogram: ceil(sqrt(n)). Adjust after looking at it. */
export function suggestBins(n: number): number {
  return Math.max(1, Math.ceil(Math.sqrt(Math.max(n, 1))));
}

/**
 * Sort a series list so the focal series renders last.
 *
 * Recharts (and raw SVG) paint in child order, so without this the muted gray lines can
 * cover the accent depending on the order the data happened to arrive in.
 */
export function focalLast<T extends string>(series: readonly T[], focal?: T): T[] {
  if (!focal) return [...series];
  return [...series.filter((s) => s !== focal), ...series.filter((s) => s === focal)];
}

/**
 * A shared y-domain with headroom, so a grid of small multiples is actually comparable.
 * Compute once from the full dataset and pass the same value to every panel.
 */
export function sharedDomain(
  values: readonly number[],
  headroom = 1.1,
  fromZero = true,
): [number, number] {
  const max = Math.max(...values);
  const min = fromZero ? 0 : Math.min(...values);
  return [min, Math.ceil(max * headroom)];
}

// ------------------------------------------------------------------ recharts tokens

/**
 * Spread these into Recharts components to get the presentation defaults:
 *
 *   <CartesianGrid {...RECHARTS.grid} />
 *   <XAxis dataKey="month" {...RECHARTS.xAxis} />
 *   <YAxis {...RECHARTS.yAxis} tickFormatter={(v) => `$${v}M`} />
 *
 * Horizontal gridlines only, no tick marks, no axis line on the value axis. Drop the
 * YAxis entirely when every bar carries a direct value label, since two encodings of the
 * same number is clutter.
 */
export const RECHARTS = {
  grid: {
    vertical: false,
    stroke: GRAY.grid,
    strokeWidth: 0.6,
  },
  xAxis: {
    tickLine: false,
    axisLine: { stroke: GRAY.grid },
    tick: { fill: GRAY.axis, fontSize: 12 },
    minTickGap: 12,
  },
  yAxis: {
    tickLine: false,
    axisLine: false as const,
    width: 44,
    tick: { fill: GRAY.axis, fontSize: 12 },
    /** zero baseline; the truncated-axis bug is domain={["dataMin", "dataMax"]} */
    domain: [0, "dataMax"] as [number, string],
  },
  /** never type="monotone" on a time series: smoothing deletes the spikes */
  line: {
    type: "linear" as const,
    dot: false as const,
    isAnimationActive: false,
  },
  referenceLine: {
    stroke: GRAY.axis,
    strokeDasharray: "4 4",
  },
  /** margin leaving room for end-of-line direct labels */
  margin: { top: 8, right: 72, bottom: 8, left: 8 },
  /** put on the chart container so digits keep column alignment */
  containerStyle: { fontVariantNumeric: "tabular-nums lining-nums" } as const,
} as const;
