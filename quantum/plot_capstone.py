#!/usr/bin/env python3
"""Plot two exact comparisons from the integrated ring capstone.

Run from the repository root:
    python quantum/plot_capstone.py

The default SVG is an editable source figure. The edition builder calls
save_figure with a PDF path to retain vector artwork in the reading PDF.
Curves evaluate the closed formulas, without numerical dynamics or fitting.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[1]
INK = "#173642"
TEAL = "#247D80"
OCHRE = "#9A651F"
GRID = "#D7E0E3"


def build_figure():
    """Return a self-contained two-panel comparison of exact dimensionless laws."""
    theta = np.linspace(0, np.pi, 401)
    alpha = np.linspace(0, 1, 401)
    with plt.rc_context({
        "font.family": "DejaVu Sans", "font.size": 9,
        "mathtext.fontset": "dejavusans", "axes.labelcolor": INK,
        "text.color": INK, "axes.edgecolor": "#94A7AE",
        "xtick.color": INK, "ytick.color": INK, "axes.spines.top": False,
        "axes.spines.right": False, "svg.hashsalt": "ga-qm-capstone-v1",
        "svg.fonttype": "none",
    }):
        fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.7), layout="constrained")
        left, right = axes
        left.plot(theta / np.pi, np.full_like(theta, .25), color=INK, lw=2.1,
                  label=r"total $\langle H\rangle/E_*$")
        left.plot(theta / np.pi, .25 * np.cos(theta)**2, color=OCHRE, lw=2,
                  ls="--", label=r"mean momentum term")
        left.plot(theta / np.pi, .25 * np.sin(theta)**2, color=TEAL, lw=2.3,
                  label=r"metric term $W_{\rm geom}/E_*$")
        left.set(xlim=(0, 1), ylim=(-.008, .31), xlabel=r"spin angle $\theta/\pi$",
                 ylabel=r"energy in units of $E_*$")
        left.set_xticks([0, .25, .5, .75, 1], ["0", "1/4", "1/2", "3/4", "1"])
        left.set_yticks([0, .125, .25], ["0", "1/8", "1/4"])
        left.set_title(r"A  Energy split: $\alpha=1/2$", loc="left",
                       fontweight="bold", fontsize=10, pad=11)
        left.text(.5, .279, r"$n=0,\ w=1$: stationary for every $\theta$",
                  ha="center", fontsize=8.2)
        left.legend(loc="upper center", bbox_to_anchor=(.5, -.24),
                    frameon=False, fontsize=8.5)
        right.axhline(0, color="#91A4AB", lw=.9)
        right.axvline(.25, color=TEAL, lw=1, ls=":")
        right.axvline(.5, color=OCHRE, lw=1, ls=":")
        right.plot(alpha, .25 - alpha, color=TEAL, lw=2.3,
                   label=r"current $I/I_* = 1/4-\alpha$")
        right.plot(alpha, 1 - 2 * alpha, color=OCHRE, lw=2, ls="--",
                   label=r"mode gap $\Delta E/E_* = 1-2\alpha$")
        right.plot(.25, 0, marker="o", color=TEAL, markersize=5)
        right.plot(.5, 0, marker="s", color=OCHRE, markersize=4.7)
        right.annotate("zero current", (.25, 0), xytext=(.08, -.35),
                       textcoords="data", color=TEAL, fontsize=8.5,
                       arrowprops={"arrowstyle": "-", "color": TEAL, "lw": .8})
        right.annotate("stationary ray", (.5, 0), xytext=(.56, .2),
                       textcoords="data", color=OCHRE, fontsize=8.5,
                       arrowprops={"arrowstyle": "-", "color": OCHRE, "lw": .8})
        right.set(xlim=(0, 1), ylim=(-1.05, 1.1), xlabel=r"flux parameter $\alpha$",
                  ylabel="dimensionless current / mode gap")
        right.set_xticks([0, .25, .5, .75, 1], ["0", "1/4", "1/2", "3/4", "1"])
        right.set_yticks([-1, -.5, 0, .5, 1])
        right.set_title(r"B  Different zeroes: $\theta=\pi/3$", loc="left",
                        fontweight="bold", fontsize=10, pad=11)
        right.legend(loc="upper center", bbox_to_anchor=(.5, -.24),
                     frameon=False, fontsize=8.5)
        for ax in axes:
            ax.grid(axis="y", color=GRID, lw=.6, alpha=.65)
            ax.set_axisbelow(True)
            ax.tick_params(labelsize=8.5)
        return fig


def save_figure(path: Path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig = build_figure()
    metadata = {"Date": None} if path.suffix.lower() == ".svg" else {
        "CreationDate": None, "ModDate": None
    }
    with plt.rc_context({"svg.fonttype": "none", "svg.hashsalt": "ga-qm-capstone-v1"}):
        fig.savefig(path, metadata=metadata, facecolor="white")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=ROOT / "quantum/figures/capstone-energy-and-current.svg")
    args = parser.parse_args()
    save_figure(args.output)
    print(args.output)


if __name__ == "__main__":
    main()
