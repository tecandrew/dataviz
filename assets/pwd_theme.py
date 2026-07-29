"""Present With Data: palettes, gray tokens, and emphasis helpers.

Dependency-light and safe to vendor. Only the plotly and matplotlib helpers need those
libraries, and they import lazily so the constants work anywhere.

    from pwd_theme import PALETTES, GRAY, ACCENT, highlight_colors
"""

from __future__ import annotations

import math
from typing import Iterable, Sequence

__all__ = [
    "PALETTES", "GRAY", "ACCENT", "ACCENT_ALT", "POS", "NEG", "FONTS",
    "highlight_colors", "suggest_bins", "register_plotly_template",
    "label_line_ends", "title_block", "apply_mpl_style", "simulate_cvd",
]

# --------------------------------------------------------------------------- palettes

PALETTES: dict[str, dict[str, list[str]]] = {
    "sequential": {
        # perceptually uniform; the safe default for ordered measures
        "viridis": ["#440154", "#3b528b", "#21918c", "#5dc863", "#aadc32", "#fde725"],
        # density and rates
        "blues": ["#f7fbff", "#deebf7", "#c6dbef", "#9ecae1", "#6baed6", "#3182bd", "#08519c"],
        # works on dark backgrounds
        "magma": ["#000004", "#2c115f", "#721f81", "#b73779", "#f1605d", "#fe9f6d"],
        # magnitude without hue bias
        "gray": ["#f7f7f7", "#e3e3e3", "#cfcfcf", "#b1b1b1", "#8e8e8e", "#6b6b6b", "#3b3b3b"],
        # uniform steps, limited hue shift, CVD-safe
        "cividis": ["#00204c", "#00366e", "#365c8d", "#6599ad", "#a3d1a5", "#e9e29c"],
    },
    "diverging": {
        # deviation around a midpoint
        "rdbu": ["#2166ac", "#67a9cf", "#d1e5f0", "#f7f7f7", "#fddbc7", "#ef8a62", "#b2182b"],
        # balanced cool and warm
        "brbg": ["#8c510a", "#d8b365", "#f6e8c3", "#f5f5f5", "#c7eae5", "#5ab4ac", "#01665e"],
        # when red/green would confuse
        "piyg": ["#8e0152", "#c51b7d", "#fa9fb5", "#f7f7f7", "#bfd3e6", "#4daf4a", "#276419"],
        # two-class and bivariate legends, CVD-safe
        "blor": ["#2c7bb6", "#abd9e9", "#fee090", "#fdae61", "#d73027"],
    },
    "qualitative": {
        # CVD friendly and distinct; the default when the audience is unknown
        "okabe_ito": ["#000000", "#e69f00", "#56b4e9", "#009e73",
                      "#f0e442", "#0072b2", "#d55e00", "#cc79a7"],
        # strong default for many categories
        "tableau10": ["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f",
                      "#edc948", "#b07aa1", "#ff9da7", "#9c755f", "#bab0ac"],
        # when tone should stay calm; good for grave subjects
        "muted_nature": ["#35524a", "#627c85", "#a1b57d", "#e6c79c", "#9d5c63", "#3e4e50"],
    },
}

# --------------------------------------------------------------------------- tokens

GRAY: dict[str, str] = {
    "muted": "#b1b1b1",   # context series, de-emphasized categories
    "axis": "#6b6b6b",    # axis titles, tick labels, source line
    "body": "#3b3b3b",    # value labels, annotation text
    "grid": "#e3e3e3",    # gridlines, faintest series in a panel
    "zebra": "#f7f7f7",   # alternate table rows
}

ACCENT = "#d55e00"        # Okabe-Ito vermillion; survives CVD simulation
ACCENT_ALT = "#0072b2"    # Okabe-Ito blue, for a second focal series
POS = "#2166ac"           # favourable deviation
NEG = "#b2182b"           # unfavourable deviation

FONTS: dict[str, str] = {
    "default": "Inter, system-ui, sans-serif",
    "accessible": "Atkinson Hyperlegible, Inter, sans-serif",
    "authoritative": "Public Sans, IBM Plex Sans, sans-serif",
    "dense": "Fira Sans, IBM Plex Sans, sans-serif",
}

# --------------------------------------------------------------------------- helpers


def highlight_colors(
    labels: Sequence[str],
    focal: str | Iterable[str] | None = None,
    accent: str = ACCENT,
    muted: str = GRAY["muted"],
) -> list[str]:
    """One accent for the focal label(s), muted gray for the rest.

    Deriving the array from a comparison rather than assigning colors by hand keeps the
    emphasis attached to the *meaning* instead of a position, so it survives a re-sort or
    a filter.
    """
    if focal is None:
        return [muted] * len(labels)
    focal_set = {focal} if isinstance(focal, str) else set(focal)
    return [accent if lab in focal_set else muted for lab in labels]


def suggest_bins(n: int) -> int:
    """Starting bin count for a histogram: ceil(sqrt(n)). Adjust after looking at it."""
    return max(1, math.ceil(math.sqrt(max(n, 1))))


def simulate_cvd(hex_colors: Sequence[str], kind: str = "deuteranomaly",
                 severity: int = 100) -> list[str]:
    """Simulate how a palette reads with a colour vision difference.

    Requires `colorspacious`. If two returned colours are close together, the palette is
    encoding meaning that some readers cannot recover. Fix the palette rather than adding
    a caveat.
    """
    import numpy as np
    from colorspacious import cspace_convert

    space = {"name": "sRGB1+CVD", "cvd_type": kind, "severity": severity}
    rgb = np.array([[int(h.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
                    for h in hex_colors])
    out = np.clip(cspace_convert(rgb, space, "sRGB1"), 0, 1)
    return ["#%02x%02x%02x" % tuple((c * 255).astype(int)) for c in out]


# --------------------------------------------------------------------------- plotly


def register_plotly_template(name: str = "pwd", set_default: bool = True):
    """Register a plotly template with the presentation defaults baked in."""
    import plotly.graph_objects as go
    import plotly.io as pio

    tpl = go.layout.Template(
        layout=dict(
            font=dict(family=FONTS["default"], size=12, color=GRAY["body"]),
            paper_bgcolor="white",
            plot_bgcolor="white",
            colorway=PALETTES["qualitative"]["okabe_ito"][1:],
            title=dict(x=0, xanchor="left", font=dict(size=16, color="#1a1a1a")),
            margin=dict(t=90, l=10, r=10, b=60),
            showlegend=False,          # direct labels are the default
            hovermode="x unified",
            xaxis=dict(showgrid=False, zeroline=False, ticks="",
                       linecolor=GRAY["grid"],
                       title=dict(font=dict(color=GRAY["axis"])),
                       tickfont=dict(color=GRAY["axis"])),
            yaxis=dict(gridcolor=GRAY["grid"], gridwidth=0.6, zeroline=False,
                       ticks="", showline=False,
                       title=dict(font=dict(color=GRAY["axis"])),
                       tickfont=dict(color=GRAY["axis"])),
        )
    )
    pio.templates[name] = tpl
    if set_default:
        pio.templates.default = name
    return tpl


def label_line_ends(fig, pad: str = "  ", domain_right: float = 0.86):
    """Replace the legend with a label at the end of each line."""
    for tr in fig.data:
        mode = getattr(tr, "mode", "") or ""
        if "lines" in mode and getattr(tr, "x", None) is not None and len(tr.x):
            color = getattr(getattr(tr, "line", None), "color", None) or GRAY["body"]
            fig.add_annotation(
                x=tr.x[-1], y=tr.y[-1], text=f"{pad}{tr.name}", showarrow=False,
                xanchor="left", yanchor="middle", font=dict(color=color, size=12),
            )
    fig.update_layout(showlegend=False)
    fig.update_xaxes(domain=[0, domain_right])
    return fig


def title_block(fig, headline: str, subtitle: str = "", source: str = ""):
    """Insight headline, context subtitle, and a source line.

    The headline states the finding; the subtitle carries period, units, definitions, and
    any exclusion; the source line is checklist item 1.
    """
    text = f"<b>{headline}</b>"
    if subtitle:
        text += (f"<br><span style='font-size:12px;color:{GRAY['axis']}'>"
                 f"{subtitle}</span>")
    fig.update_layout(title=dict(text=text, x=0, xanchor="left", y=0.95),
                      margin=dict(t=90, l=10, r=10, b=60))
    if source:
        fig.add_annotation(text=source, xref="paper", yref="paper", x=0, y=-0.14,
                           showarrow=False, xanchor="left",
                           font=dict(size=10, color=GRAY["axis"]))
    return fig


# --------------------------------------------------------------------------- matplotlib


def apply_mpl_style():
    """Presentation rcParams: no top/right spines, faint horizontal grid, gray ticks."""
    import matplotlib as mpl

    mpl.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "font.family": "sans-serif",
        "font.sans-serif": ["Inter", "Public Sans", "DejaVu Sans"],
        "font.size": 11,
        "axes.titlesize": 12,
        "axes.titlelocation": "left",
        "axes.titlecolor": GRAY["body"],
        "axes.labelcolor": GRAY["axis"],
        "axes.edgecolor": GRAY["grid"],
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "axes.axisbelow": True,
        "grid.color": GRAY["grid"],
        "grid.linewidth": 0.6,
        "xtick.color": GRAY["axis"],
        "ytick.color": GRAY["axis"],
        "xtick.direction": "out",
        "ytick.direction": "out",
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "legend.frameon": False,
        "savefig.bbox": "tight",
        "savefig.dpi": 200,
        "axes.prop_cycle": mpl.cycler(
            color=PALETTES["qualitative"]["okabe_ito"][1:]
        ),
    })
