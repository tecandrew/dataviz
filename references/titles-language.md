# Titles and language

The title is the most-read element on any chart and usually the least considered. Same for
the prose around it: notebook markdown, alt text, commit messages, the summary handed back
in chat. Language is part of the analysis, not polish applied at the end.

## Contents

- [Title construction](#title-construction)
- [Power words by theme](#power-words-by-theme)
- [Subtitle and source line](#subtitle-and-source-line)
- [Five rules for the prose around the chart](#five-rules-for-the-prose-around-the-chart)
- [Hype substitutions](#hype-substitutions)

## Title construction

Three steps:

1. **Identify the goal.** Is this a trend, a comparison, or a key finding? That determines
   the theme.
2. **Select a power word.** One or two from the matching theme, enough to carry the
   direction without overselling.
3. **Combine with the key message.** Concise, immediately communicating the value.

Constraints:

- **Lead with the insight, not the label.** `Alpha and Beta command the highest car-wash
  prices` beats `Average price by brand`. The second names the axes, which the axes already
  do.
- **5-10 words.** Longer belongs in a subtitle or an annotation.
- **Never manipulate.** A creative title that overstates what the data shows is worse than
  a dull accurate one. Clarity outranks punch every time. If the power word is doing work
  the data does not support, drop the power word.

Examples of the transformation:

```
Label         → Monthly revenue by channel
Insight       → LinkedIn converts at 3.6%, nine times any other channel
Overstated    → LinkedIn obliterates every other channel      (unsupported, drop it)

Label         → Conversion rate, Jan-May 2024
Insight       → Conversion slid below target the week the bug shipped

Label         → Latency distribution by endpoint
Insight       → Search latency is bimodal; the mean hides it
```

## Power words by theme

Pick from the theme that matches the direction of the finding. 53 words across 10 themes.

| Theme | Words |
| --- | --- |
| Strength | Dominates, Leads, Outpaces, Surges, Triumphs |
| Growth | Skyrockets, Soars, Climbs, Expands, Gains, Accelerates |
| Success | Wins, Shines, Achieves, Thrives, Peaks |
| Momentum | Builds, Charges, Rockets, Powers, Boosts, Emerges |
| Stability | Holds Strong, Sustains, Maintains, Secures, Endures |
| Decline | Plunges, Crashes, Falls, Drops, Dips, Slides, Slumps |
| Weakness | Lags, Stalls, Struggles, Underperforms, Suffers |
| Loss | Fails, Collapses, Shrinks, Retreats, Bleeds |
| Volatility | Wavers, Swings, Wobbles, Fluctuates |
| Crisis | Nosedives, Implodes, Backfires, Shocks, Shatters |

Calibrate intensity to the data. `Climbs` and `Skyrockets` are not interchangeable, and
reaching for the Crisis column on a 4% dip destroys the credibility the rest of the chart
earned. The intensity ladder within each theme is roughly left to right.

## Subtitle and source line

The subtitle carries everything the title had to leave out and prevents the title from
becoming a paragraph:

```
Title:    Hardware is the only unit shrinking
Subtitle: Revenue by business unit, FY2024. YoY growth shown as % change vs FY2023.
Source:   Internal finance close, 2024-Q4. Excludes divested EMEA hardware line.
```

Exclusions belong here. Saying what you cut is how you keep the credibility that cutting
silently would cost you.

## Five rules for the prose around the chart

**1. Say the hard part first.** When results are mixed, order decides how it lands. Leading
with good news then walking it back leaves the reader on the negative. Leading with the
issue then the resolution ends on control.

```
Signups dropped midweek, but recovered by Friday.        ends on control
Signups are back up now, though they dipped earlier.     ends on uncertainty
```

Same facts, different delivery. Delivery shapes trust.

**2. Cut soft language.** Analysts hedge because they do not want to be wrong, and pad with
"might", "kind of", "somewhat likely", "maybe related". You do not need overconfidence, but
you do need to sound like you have a grip on the data. If something is unclear, say that
directly rather than burying it in maybes.

```
This trend likely came from the pricing change.
This kind of might suggest that pricing maybe had some effect.
```

Take a position, then mark the boundary of what is still unknown.

**3. Short sentences for impact.** A wandering paragraph sounds unsure. When you land on
something important, say it cleanly and stop.

```
The launch didn't move the numbers.
We thought it would.
It didn't.
```

Rhythm reads as control.

**4. Drop the hype.** Pitch-deck language makes you sound like you are trying too hard. Show
instead of sell. Table below.

**5. Lead with the insight.** Say the thing, then back it up. `Revenue rose 8 percent, driven
by repeat buyers` beats `Repeat buyers were up, contributing to overall revenue gains`. You
are building clarity, not suspense.

## Hype substitutions

| Avoid | Use instead |
| --- | --- |
| exploded | jumped from X to Y |
| massive growth | grew 14% over two weeks |
| incredible spike | sharp increase after launch |
| game-changing | a meaningful shift from previous trend |
| huge win | clear gain in the target metric |

The pattern: replace the adjective with the number. The number is more persuasive than any
adjective you could put in front of it.

## Jargon

Plain does not mean shallow. If you can say the same thing in simpler words, do it. Longer
words sound impressive and blur the message, and in a mixed room one unfamiliar term forces
some readers to translate while others move ahead, which fragments the whole audience.

Common swaps in analytics writing: `heterogeneity across segments` → `segments behave
differently`; `exacerbate decision delays` → `slow decisions down`; `obfuscatory commentary`
→ `unclear notes`; `anisotropic trends` → say what actually varies and along what dimension.
