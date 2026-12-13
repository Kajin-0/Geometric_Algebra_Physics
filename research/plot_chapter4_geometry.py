#!/usr/bin/env python3
"""Draw the exact local two-field geometry used in Chapter 4.

Run from any directory.  The SVG is written relative to this repository;
an optional --preview PATH also writes a PNG for visual inspection.
The drawing uses x to the right and z upward, so +y points into the page.
All arrows are local vectors, not depictions of extended beams.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Arc, FancyArrowPatch
import numpy as np


INK = "#25313D"
GRAY = "#A9B2BA"
BLUE = "#346C98"
ORANGE = "#BB7030"
GREEN = "#287669"


def vector(ax, endpoint, color, *, dashed=False, width=2.4, zorder=4):
    """Draw a local vector from the common origin to its exact endpoint."""
    arrow = FancyArrowPatch(
        (0.0, 0.0),
        tuple(endpoint),
        arrowstyle="-|>",
        mutation_scale=17,
        linewidth=width,
        linestyle=(0, (4.2, 2.5)) if dashed else "-",
        color=color,
        shrinkA=0,
        shrinkB=0,
        zorder=zorder,
    )
    ax.add_patch(arrow)


def coordinate_axes(ax):
    """Use the same observer coordinates and scale in both panels."""
    ax.set_xlim(-1.05, 1.45)
    ax.set_ylim(-1.06, 1.23)
    ax.set_aspect("equal", adjustable="box")
    ax.set_axis_off()
    for start, end in [((-0.82, 0.0), (1.25, 0.0)),
                       ((0.0, -0.20), (0.0, 1.16))]:
        ax.add_patch(FancyArrowPatch(
            start, end, arrowstyle="->", mutation_scale=10,
            linewidth=0.85, color=GRAY, zorder=0,
        ))
    ax.text(1.32, -0.015, r"$x$", color=GRAY, fontsize=11,
            ha="center", va="center")
    ax.text(0.055, 1.16, r"$z$", color=GRAY, fontsize=11,
            ha="left", va="center")
    ax.plot(0, 0, "o", markersize=3.6, color=INK, zorder=8)


def build_figure():
    """Return the figure; check its exact geometry before drawing it."""
    phi = np.pi / 3.0
    s, c = np.sin(phi), np.cos(phi)
    n1 = np.array([0.0, 1.0])
    n2 = np.array([s, c])
    e1 = np.array([1.0, 0.0])
    e2 = np.array([c, -s])
    E1, E2 = e1, -e2
    E = E1 + E2

    # The tuples above are (x, z), not the usual (x, y) plotting plane.
    assert np.allclose([n1 @ e1, n2 @ e2], 0.0)
    assert np.allclose([np.linalg.norm(a) for a in (n1, n2, e1, e2)], 1.0)
    assert np.allclose(n1 @ n2, 0.5)
    assert np.allclose(E, [0.5, np.sqrt(3.0) / 2.0])
    assert np.allclose(E @ E, 1.0)
    # In right-handed (x, y, z), n_i cross E_i gives c B_i / E_0.
    embed = lambda a: np.array([a[0], 0.0, a[1]])
    b1 = np.cross(embed(n1), embed(E1))
    b2 = np.cross(embed(n2), embed(E2))
    assert np.allclose(b1, [0.0, 1.0, 0.0])
    assert np.allclose(b2, [0.0, -1.0, 0.0])
    assert np.allclose(b1 + b2, 0.0)

    fig = plt.figure(figsize=(10.4, 5.4), facecolor="white")
    left = fig.add_axes([0.025, 0.20, 0.46, 0.67])
    right = fig.add_axes([0.515, 0.20, 0.46, 0.67])
    for ax in (left, right):
        coordinate_axes(ax)

    fig.text(0.255, 0.955, "A   Propagation and polarization",
             ha="center", va="center", fontsize=14, fontweight="semibold",
             color=INK)
    fig.text(0.745, 0.955, "B   Fields at one event",
             ha="center", va="center", fontsize=14, fontweight="semibold",
             color=INK)
    fig.text(0.255, 0.904, "Unit propagation directions and transverse bases",
             ha="center", va="center", fontsize=10.7, color=INK)
    fig.text(0.745, 0.904,
             r"$\theta_1=0,\quad\theta_2=\pi$; equal amplitudes $E_0$",
             ha="center", va="center", fontsize=11.3, color=INK)

    vector(left, n1, BLUE, dashed=True)
    vector(left, n2, BLUE, dashed=True)
    vector(left, e1, ORANGE)
    vector(left, e2, ORANGE)
    left.text(-0.12, 1.02, r"$\mathbf{n}_1=\hat{\mathbf{z}}$",
              color=BLUE, fontsize=13.5, ha="right", va="center")
    left.text(0.95, 0.55, r"$\mathbf{n}_2$",
              color=BLUE, fontsize=14, ha="left", va="center")
    left.text(0.82, -0.17, r"$\mathbf{e}_1=\hat{\mathbf{x}}$",
              color=ORANGE, fontsize=13.5, ha="center", va="center")
    left.text(0.57, -0.90, r"$\mathbf{e}_2$",
              color=ORANGE, fontsize=14, ha="left", va="center")
    left.add_patch(Arc((0, 0), 1.0, 1.0, theta1=30, theta2=90,
                       linewidth=1.15, color=BLUE, zorder=2))
    left.text(0.37, 0.64, r"$\varphi=60^\circ$", color=BLUE,
              fontsize=12.5, ha="center", va="center")
    left.legend(
        handles=[
            Line2D([0], [0], color=BLUE, linewidth=2,
                   linestyle=(0, (4.2, 2.5)), label="Propagation"),
            Line2D([0], [0], color=ORANGE, linewidth=2,
                   label="Transverse basis"),
        ],
        loc="lower left", bbox_to_anchor=(0.005, 0.055),
        frameon=False, fontsize=10.3, labelcolor=INK,
        handlelength=2.0, handletextpad=0.7, borderaxespad=0,
        labelspacing=0.65,
    )

    # Thin construction lines complete the vector-addition parallelogram.
    right.plot([E1[0], E[0]], [E1[1], E[1]],
               color=GRAY, linewidth=1.0, linestyle=(0, (3, 3)), zorder=1)
    right.plot([E2[0], E[0]], [E2[1], E[1]],
               color=GRAY, linewidth=1.0, linestyle=(0, (3, 3)), zorder=1)
    vector(right, E1, ORANGE)
    vector(right, E2, ORANGE)
    vector(right, E, GREEN, width=2.8, zorder=5)
    right.text(0.92, -0.16, r"$\mathbf{E}_1/E_0$", color=ORANGE,
               fontsize=13.5, ha="center", va="center")
    right.text(-0.55, 1.025, r"$\mathbf{E}_2/E_0=-\mathbf{e}_2$",
               color=ORANGE, fontsize=12.5, ha="center", va="center")
    right.text(0.61, 1.025, r"$\mathbf{E}/E_0$", color=GREEN,
               fontsize=14, ha="center", va="center")

    right.text(-0.81, -0.49, r"$\otimes$", fontsize=24,
               ha="center", va="center", color=BLUE)
    right.text(-0.61, -0.49, r"$c\mathbf{B}_1/E_0=+\hat{\mathbf{y}}$",
               fontsize=11.7, ha="left", va="center", color=BLUE)
    right.text(-0.81, -0.79, r"$\odot$", fontsize=24,
               ha="center", va="center", color=BLUE)
    right.text(-0.61, -0.79, r"$c\mathbf{B}_2/E_0=-\hat{\mathbf{y}}$",
               fontsize=11.7, ha="left", va="center", color=BLUE)
    right.text(0.94, -0.64, r"$\mathbf{B}=\mathbf{0}$", fontsize=13.5,
               ha="center", va="center", color=GREEN)

    fig.text(0.5, 0.155,
             r"Shown in the $x$–$z$ plane:  $\otimes\ +y$ into the page;"
             r"  $\odot\ -y$ out of the page.",
             ha="center", va="center", fontsize=10.8, color=INK)
    fig.text(0.5, 0.067,
             r"At one event: $u_1=u_2=u_0;\quad"
             r"u=\chi=u_0/2;\quad\mathbf{S}=\mathbf{0}$",
             ha="center", va="center", fontsize=13.5, color=INK)
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path,
                        help="also write a PNG preview to this path")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    output = root / "text" / "figures" / "04-crossing-fields.svg"
    output.parent.mkdir(parents=True, exist_ok=True)

    # Stable path IDs and absent timestamps make repeat SVG builds identical.
    with plt.rc_context({
        "font.family": "DejaVu Sans",
        "mathtext.fontset": "dejavusans",
        "text.usetex": False,
        "svg.fonttype": "path",
        "svg.hashsalt": "geometric-algebra-physics-chapter-4",
        "savefig.facecolor": "white",
    }):
        fig = build_figure()
        fig.savefig(output, format="svg", metadata={
            "Date": None,
            "Creator": "Geometric Algebra Physics",
            "Title": "Crossing null fields at one event",
            "Description": (
                "Two local fields at a 60-degree crossing angle. "
                "In the x-z drawing plane, +y points into the page. "
                "At duality phases 0 and pi the magnetic fields cancel; "
                "the total electric field has magnitude E0."
            ),
        })
        if args.preview is not None:
            args.preview.parent.mkdir(parents=True, exist_ok=True)
            fig.savefig(args.preview, format="png", dpi=170)
        plt.close(fig)
    print(output.relative_to(root))
    if args.preview is not None:
        print(f"Preview: {args.preview}")


if __name__ == "__main__":
    main()
