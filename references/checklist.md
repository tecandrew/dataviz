# The 21-point chart check

Run this before handing a chart over. Most of these are boring, and that is the point:
boring failures cost more credibility than design choices do, and they are all mechanically
checkable.

## Sourcing and accuracy

1. **Source stated on or near the chart.** Citing lets viewers verify or explore further,
   and its absence reads as something to hide.
2. **Labels spelled correctly, units indicated.** Missing `$`, `%`, `kg` confuses or misleads.
3. **Consistent decimal places and rounding.** `10.0% / 15% / 3.456%` reads as careless.
4. **Transparent about what is shown.** No cherry-picked window, no silently dropped
   categories, no omission that would change the conclusion.

## Readability

5. **Text large enough on every target screen.** Test at presentation and mobile size.
6. **Redundant text removed.** Repeated labels dilute the message.
7. **Decorative elements gone.** No 3D, no gradients on categories, no flashy backgrounds.
8. **Labels, ticks, and gridlines sized and spaced without overlap.**
9. **Balanced spacing.** Neither cramped nor sparse; margins matter.

## Titles and framing

10. **Title clear and impactful,** whether descriptive or a power title.
11. **Subtitle or caption where context is needed:** period, metric definition, exclusions.

## Guiding the reader

12. **Legend questioned.** Could you label the data directly instead?
13. **Notable spikes, dips, and outliers labeled,** tying the data to real events.
14. **Data ordered intentionally:** largest to smallest, chronological, or grouped by
    relationship. Not whatever the groupby returned.

## Encoding integrity

15. **Axes scaled meaningfully and not misleadingly.** Non-zero baselines or compressed
    scales are clearly labeled or explained.
16. **Color scheme intentional,** used to highlight, differentiate, and direct attention.
    Not a default palette applied because it was there.
17. **Contrast checked, including for color vision differences.** Shapes, patterns, or direct
    labels back up color.
18. **Chart type is the best fit** for the relationship or trend being shown.

## Fit and final pass

19. **Style guidelines followed consistently** for branding, colors, and fonts.
20. **Design tailored to the audience's knowledge level.** More detail and nuance for
    technical readers, plain language and fewer elements for non-technical ones.
21. **Tested out of context.** Imagine fresh eyes with no narration. Would they get the main
    point, or need guidance? If they would need guidance, the usual fix is a sharper title or
    one more annotation.

## Automating the mechanical checks

Several items can be asserted rather than eyeballed. Worth adding to a plotting helper or a
test in any repo that ships charts:

```python
def audit(fig_spec) -> list[str]:
    """fig_spec: dict of the chart's semantic properties, not the rendered figure."""
    issues = []
    if not fig_spec.get("source"):
        issues.append("1: no data source stated")
    if not fig_spec.get("y_unit"):
        issues.append("2: y axis has no unit")
    if fig_spec["kind"] in {"bar", "column"} and fig_spec.get("y_min") != 0:
        issues.append("15: bar baseline is not zero")
    if fig_spec.get("secondary_y"):
        issues.append("15: dual axis present")
    if fig_spec.get("line_shape") in {"spline", "cardinal", "basis"}:
        issues.append("18: time series is smoothed")
    if fig_spec.get("legend") and fig_spec.get("n_series", 0) <= 4:
        issues.append("12: legend used where direct labels would fit")
    if len(set(fig_spec.get("colors", []))) > 3 and not fig_spec.get("ordered_scale"):
        issues.append("16: more than three categorical colors")
    if not fig_spec.get("title") or len(fig_spec["title"].split()) < 4:
        issues.append("10: title is a label, not an insight")
    if fig_spec.get("kind") == "histogram" and fig_spec.get("nbins") is None:
        issues.append("bin count left to the library default")
    return issues
```

Items 5, 8, 9, 17, 20, and 21 need human judgment. Render the chart, look at it, and say
what you see rather than asserting it passed.
