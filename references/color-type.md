# Color and typography

Color is a channel for meaning, not decoration. Used well it cuts cognitive load; used
carelessly it introduces bias and noise. Same for type: the font either keeps digits
aligned and readable or quietly makes the chart harder to trust.

## Contents

- [Decide the role first](#decide-the-role-first)
- [Palette types](#palette-types)
- [Palette values](#palette-values)
- [Accessibility](#accessibility)
- [Gray tokens](#gray-tokens)
- [Typography](#typography)
- [Tone matching](#tone-matching)
- [Tools](#tools)

## Decide the role first

Ask what color is doing before you pick any hex value:

- **Highlight** — one accent, everything else neutral.
- **Group** — a shared hue per group, varying lightness within the hue for subseries.
- **Order** — a monotonic ramp so larger values read darker or more intense.
- **Contrast** — complementary hues, only when the message genuinely involves conflict or
  balance between two poles.

Then the palette type follows mechanically. Skipping this step is how charts end up with a
rainbow qualitative palette encoding an ordered measure, which invents structure that is
not in the data.

**Start with gray.** Gray is the baseline that carries structure without competing with the
message. Avoid grays with a heavy warm or cool cast unless the theme calls for it.

## Palette types

**Sequential.** Ordered measures: rates, counts, intensity. Perceived steps should be
uniform, which is why Viridis and Cividis beat hand-rolled ramps. Avoid ramps that shift
hue in a way that implies category boundaries the data does not have.

**Diverging.** Deviation around a reference: zero, target, average. The two arms must be
symmetric in lightness and saturation so equal distance from center reads as equal
magnitude. Keep the midpoint a pale neutral so the reference is visible. Set the color
scale midpoint to the reference value explicitly; letting it default to the data midpoint
is a common and misleading bug.

**Qualitative.** Unordered categories. Each color should carry roughly equal visual weight,
which is what makes Okabe-Ito and Tableau 10 work and what makes saturated primaries fail.
Past eight or so categories, stop adding colors and reach for panels or a "top N + other"
grouping.

## Palette values

Sequential:

```
Viridis         #440154 #3b528b #21918c #5dc863 #aadc32 #fde725   perceptually uniform
Blues           #f7fbff #deebf7 #c6dbef #9ecae1 #6baed6 #3182bd #08519c   density, rates
Magma           #000004 #2c115f #721f81 #b73779 #f1605d #fe9f6d   works on dark backgrounds
Neutral gray    #f7f7f7 #e3e3e3 #cfcfcf #b1b1b1 #8e8e8e #6b6b6b #3b3b3b   magnitude without hue bias
Cividis         #00204c #00366e #365c8d #6599ad #a3d1a5 #e9e29c   uniform, CVD-safe
```

Diverging:

```
RdBu   #2166ac #67a9cf #d1e5f0 #f7f7f7 #fddbc7 #ef8a62 #b2182b   deviation around a midpoint
BrBG   #8c510a #d8b365 #f6e8c3 #f5f5f5 #c7eae5 #5ab4ac #01665e   balanced cool/warm
PiYG   #8e0152 #c51b7d #fa9fb5 #f7f7f7 #bfd3e6 #4daf4a #276419   when red/green would confuse
BlOr   #2c7bb6 #abd9e9 #fee090 #fdae61 #d73027   two-class and bivariate legends, CVD-safe
```

Qualitative:

```
Okabe-Ito (8)     #000000 #e69f00 #56b4e9 #009e73 #f0e442 #0072b2 #d55e00 #cc79a7
Tableau 10        #4e79a7 #f28e2b #e15759 #76b7b2 #59a14f #edc948 #b07aa1 #ff9da7 #9c755f #bab0ac
Muted Nature (6)  #35524a #627c85 #a1b57d #e6c79c #9d5c63 #3e4e50   when tone should stay calm
```

Available as importable constants in `../assets/pwd_theme.py` and `../assets/pwd_theme.ts`.

## Accessibility

Around 9.5% of people globally have a color vision difference, most commonly green weakness
(deuteranomaly), red weakness (protanomaly), and absent green (deuteranopia). That is enough
of any real audience that color alone cannot be your only encoding channel.

- Default to Okabe-Ito (categorical) or Cividis / Blue-Orange (ordered) when the audience is
  unknown or mixed.
- Add a second channel: markers, dash patterns, hatching, direct labels, or position.
- Keep text contrast strong. Verify rather than eyeball it.
- Simulate before you present. Programmatic check with `colorspacious`:

```python
from colorspacious import cspace_convert
import numpy as np

def simulate_cvd(hex_colors, kind="deuteranomaly", severity=100):
    space = {"name": "sRGB1+CVD", "cvd_type": kind, "severity": severity}
    rgb = np.array([[int(h[i:i+2], 16) / 255 for i in (1, 3, 5)] for h in hex_colors])
    out = np.clip(cspace_convert(rgb, space, "sRGB1"), 0, 1)
    return ["#%02x%02x%02x" % tuple((c * 255).astype(int)) for c in out]
```

If two simulated colors land close together, the encoding fails for that reader. Fix the
palette rather than adding a caveat.

Simulations catch obvious problems, not everything. For high-stakes or mixed audiences,
high-contrast choices are the safer bet regardless of what a simulator says.

## Gray tokens

```
Muted series / context   #b1b1b1
Axis and tick labels     #6b6b6b
Body and value labels    #3b3b3b
Gridlines                #e3e3e3
Zebra row fill           #f7f7f7
```

Accent picks up from the palette in use. A single warm accent (`#d55e00` from Okabe-Ito, or
`#e15759` from Tableau 10) against gray context is the default highlight pairing, and it
survives CVD simulation.

## Typography

Rules:

- **Clarity first.** Clean sans-serif families.
- **Align the numbers.** Choose fonts with lining and tabular figures so digits line up in
  charts and tables. In CSS: `font-variant-numeric: tabular-nums lining-nums`.
- **Weight with purpose.** Bold is for titles, key values, and totals. Nothing else.
- **Legibility floor.** 12px minimum, high-contrast colors.

Shortlist, all Google Fonts, with what each is actually for:

| Font | Use it for |
| --- | --- |
| Inter | Reliable default for dashboards and interfaces |
| Atkinson Hyperlegible | Accessibility-first, distinctive letterforms, still professional |
| Public Sans | US government's choice; authoritative without being dull |
| IBM Plex Sans | Corporate credibility, designed with data in mind |
| Fira Sans | Precise and clear when the chart is data-heavy |
| Lato | Readable at any size, good for dashboards and mobile |
| Work Sans, DM Sans, Manrope, Outfit, Plus Jakarta Sans | Clean with a bit of character |
| Roboto | Proven readability, maximum familiarity |
| Raleway, Montserrat | Elegant/branded presentation decks |
| Nunito, Rubik | Approachable, rounded, softer tone |

## Tone matching

Typography and palette set a mood before any label is read. Bright categorical colors and a
playful geometric font on a chart of disease deaths creates an emotional clash that costs
the message its weight. Match the design to the seriousness of the subject:

- Grave subjects: restrained palette (Muted Nature, gray with one desaturated accent),
  neutral sans, no rounded or display faces.
- Growth and momentum: a single confident accent is enough; hype belongs in neither the
  palette nor the title.
- Executive and technical decks: dark canvas with restrained accents works, as long as
  contrast is checked on the projector or screen it will actually appear on.

## Tools

- Viz Palette — preview a palette across chart types before presenting.
- IBM Carbon Design System — professional palettes with copyable hex codes.
- Datawrapper Academy — color rules specifically for business charts.
- Coolors Contrast Checker — text contrast verification.
