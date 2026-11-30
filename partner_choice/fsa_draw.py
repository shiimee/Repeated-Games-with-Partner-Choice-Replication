"""
Draw FSAs for visualizations purposes. 

  - one circle per state, laid out left to right; play starts in the
    leftmost state (state 0)
  - colour shows the state's output: D red, C blue, L (leave) black
  - each arrow is labelled with the partner's action that triggers it
    ("C", "D", or "C,D" when both go to the same state)
  - LEAVE states have no outgoing arrows: the partnership is over

Only matplotlib is needed. Usage:
    from partner_choice.fsa_draw import draw, draw_row
    draw(tft, path="tft.png")
    draw_row([g1, dc, alld], path="fig6_left.png")
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch

from partner_choice.game import LEAVE, C, D

COLOURS = {D: "#d7301f", C: "#2b6cb0", LEAVE: "#111111"}
LETTERS = {D: "D", C: "C", LEAVE: "L"}
R = 0.32          # circle radius
GAP = 1.7         # distance between neighbouring states
SCALE = 0.85      # inches per unit, so every diagram uses the same circle size


def _arc_height(s, t):
    """Height of the arc from state s to state t: above (+) for forward
    jumps, below (-) for backward ones. Longer jumps get taller arcs, and
    forward arcs clear the self-loops of the states they pass over."""
    k = abs(t - s)
    return 1.15 + 0.3 * (k - 2) if t > s else -(0.55 + 0.3 * (k - 1))


def _extent(fsa):
    """(bottom, top) y-limits needed to fit all arcs and labels."""
    hs = [_arc_height(s, t) for s, t, _ in _edges(fsa) if s != t and t != s + 1]
    top = max([1.25] + [h + 0.4 for h in hs if h > 0])
    bottom = min([-0.6] + [h - 0.4 for h in hs if h < 0])
    return bottom, top


def _xlim(fsa):
    return -R - 0.3, (fsa.n_states() - 1) * GAP + R + 0.3


def _edges(fsa):
    """List of (from, to, label) arrows, merging C and D when they agree."""
    edges = []
    for s in range(fsa.n_states()):
        a = fsa.action(s)
        if a == LEAVE:
            continue
        on_c = fsa.next_state(s, a, C)
        on_d = fsa.next_state(s, a, D)
        if on_c == on_d:
            edges.append((s, on_c, "C,D"))
        else:
            edges.append((s, on_c, "C"))
            edges.append((s, on_d, "D"))
    return edges


def _boundary(p, toward):
    """Point on the circle around p, in the direction of `toward`."""
    v = np.asarray(toward) - np.asarray(p)
    return np.asarray(p) + R * v / np.linalg.norm(v)


def _arrow(ax, start, end, rad):
    ax.add_patch(FancyArrowPatch(start, end, connectionstyle=f"arc3,rad={rad}",
                                 arrowstyle="-|>", mutation_scale=14,
                                 lw=1.4, color="#333333", shrinkA=0, shrinkB=0))


def draw(fsa, ax=None, path=None, title=None, ylim=None):
    """Draw one FSA. Returns the matplotlib Axes.

    ax    : draw into an existing Axes (used by draw_row); otherwise a new figure
    path  : if given, save the figure there (png, pdf, svg...)
    title : text above the diagram; defaults to fsa.name
    ylim  : shared (bottom, top) limits, so diagrams in a row match in size
    """
    n = fsa.n_states()
    pos = {s: np.array([s * GAP, 0.0]) for s in range(n)}
    own_fig = ax is None
    x0, x1 = _xlim(fsa)
    y0, y1 = _extent(fsa) if ylim is None else ylim
    if own_fig:
        fig, ax = plt.subplots(figsize=((x1 - x0) * SCALE, (y1 - y0) * SCALE + 0.4))

    # arrows
    loops_above = {s: 0 for s in range(n)}
    for s, t, label in _edges(fsa):
        p, q = pos[s], pos[t]
        if s == t:                                   # self-loop above the state
            a1, a2 = np.radians(120), np.radians(60)
            start = p + R * np.array([np.cos(a1), np.sin(a1)])
            end = p + R * np.array([np.cos(a2), np.sin(a2)])
            _arrow(ax, start, end, -2.2)
            ax.text(p[0], p[1] + R + 0.42, label, ha="center", va="bottom", fontsize=11)
            loops_above[s] = 1
        elif t == s + 1:                             # neighbour on the right
            _arrow(ax, _boundary(p, q), _boundary(q, p), 0.0)
            ax.text((p[0] + q[0]) / 2, 0.08, label, ha="center", va="bottom", fontsize=11)
        else:                                        # longer jump or backward
            h = _arc_height(s, t)
            dist = abs(q[0] - p[0])
            rad = -2 * h / dist if t > s else 2 * h / dist
            ctrl = (p + q) / 2 + np.array([0.0, 2 * h])
            _arrow(ax, _boundary(p, ctrl), _boundary(q, ctrl), rad)
            va = "bottom" if h > 0 else "top"
            ax.text((p[0] + q[0]) / 2, h + (0.14 if h > 0 else -0.14), label,
                    ha="center", va=va, fontsize=11)

    # states
    for s in range(n):
        a = fsa.action(s)
        ax.add_patch(Circle(pos[s], R, color=COLOURS[a], zorder=3))
        ax.text(*pos[s], LETTERS[a], color="white", ha="center", va="center",
                fontsize=12, fontweight="bold", zorder=4)

    # framing
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_aspect("equal")
    ax.axis("off")
    text = fsa.name if title is None else title
    if text:
        ax.set_title(text, fontsize=13)

    if own_fig:
        fig.tight_layout()
        if path:
            fig.savefig(path, dpi=180, bbox_inches="tight")
    return ax


def draw_row(fsas, path=None, titles=None):
    """Draw several FSAs side by side (as in Figs 2, 3, 4 and 6)."""
    # same y-limits for all, and widths proportional to x-range,
    # so every circle and arrow is drawn at the same size
    ext = [_extent(f) for f in fsas]
    ylim = (min(e[0] for e in ext), max(e[1] for e in ext))
    widths = [_xlim(f)[1] - _xlim(f)[0] for f in fsas]
    fig, axes = plt.subplots(1, len(fsas),
                             figsize=(sum(widths) * SCALE + 0.3 * len(fsas),
                                      (ylim[1] - ylim[0]) * SCALE + 0.4),
                             gridspec_kw={"width_ratios": widths})
    axes = np.atleast_1d(axes)
    for i, (f, ax) in enumerate(zip(fsas, axes)):
        draw(f, ax=ax, title=None if titles is None else titles[i], ylim=ylim)
    fig.tight_layout()
    if path:
        fig.savefig(path, dpi=180, bbox_inches="tight")
    return fig