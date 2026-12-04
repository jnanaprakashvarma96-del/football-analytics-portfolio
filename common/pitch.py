"""Pitch drawing on a 0-100 x 0-100 grid (Wyscout / Respovision convention).

The attacking direction is left to right (towards x = 100). Box and circle sizes
are approximate, because the grid is not to scale.
"""
from __future__ import annotations

import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle, Rectangle

GRASS = "#3f995b"
LINE_LIGHT = "white"
LINE_DARK = "#222222"


def draw_pitch(ax=None, grass: bool = True, thirds: bool = True, lanes: bool = False, half: bool = False):
    """Draw a full (or attacking-half) pitch and return the axis."""
    if ax is None:
        _, ax = plt.subplots(figsize=(8, 5.6))
    line = LINE_LIGHT if grass else LINE_DARK
    if grass:  # a patch rather than the axes facecolor, which ax.axis("off") would hide
        ax.add_patch(Rectangle((-3, -3), 106, 106, color=GRASS, zorder=0))

    kw = dict(fill=False, edgecolor=line, lw=1.4, zorder=1)
    ax.add_patch(Rectangle((0, 0), 100, 100, **kw))
    ax.plot([50, 50], [0, 100], color=line, lw=1.2, zorder=1)

    # Penalty areas, six-yard boxes and goals
    ax.add_patch(Rectangle((0, 18), 16.5, 64, **kw))
    ax.add_patch(Rectangle((83.5, 18), 16.5, 64, **kw))
    ax.add_patch(Rectangle((0, 36), 5.5, 28, **kw))
    ax.add_patch(Rectangle((94.5, 36), 5.5, 28, **kw))
    ax.add_patch(Rectangle((-1.5, 44), 1.5, 12, **kw))
    ax.add_patch(Rectangle((100, 44), 1.5, 12, **kw))

    # Centre circle, spots and penalty arcs
    ax.add_patch(Circle((50, 50), 9.15, **kw))
    for spot in [(50, 50), (11, 50), (89, 50)]:
        ax.add_patch(Circle(spot, 0.6, color=line, zorder=1))
    ax.add_patch(Arc((11, 50), 18.3, 18.3, theta1=-53, theta2=53, edgecolor=line, lw=1.4))
    ax.add_patch(Arc((89, 50), 18.3, 18.3, theta1=127, theta2=233, edgecolor=line, lw=1.4))

    guide = dict(color=line, lw=0.9, ls="--", alpha=0.45, zorder=1)
    if thirds:
        for x in (100 / 3, 200 / 3):
            ax.plot([x, x], [0, 100], **guide)
    if lanes:
        for y in (100 / 3, 200 / 3):
            ax.plot([0, 100], [y, y], **guide)

    ax.set_xlim(48 if half else -3, 103)
    ax.set_ylim(-3, 103)
    ax.set_aspect("equal")
    ax.axis("off")
    return ax
