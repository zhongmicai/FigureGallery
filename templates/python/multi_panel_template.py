"""Reusable publication-style multi-panel matplotlib template."""

import matplotlib.pyplot as plt
import numpy as np


OKABE_ITO = [
    "#E69F00",
    "#56B4E9",
    "#009E73",
    "#F0E442",
    "#0072B2",
    "#D55E00",
    "#CC79A7",
    "#000000",
]


def set_publication_style():
    plt.rcParams.update({
        "font.family": "Arial",
        "font.size": 8,
        "axes.labelsize": 8,
        "axes.titlesize": 9,
        "xtick.labelsize": 7,
        "ytick.labelsize": 7,
        "legend.fontsize": 7,
        "axes.linewidth": 0.8,
        "pdf.fonttype": 42,
        "svg.fonttype": "none",
    })


def main():
    set_publication_style()
    rng = np.random.default_rng(42)
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.0), constrained_layout=True)

    for i, color in enumerate(OKABE_ITO[:3]):
        x = rng.normal(loc=i, scale=0.7, size=30)
        axes[0].scatter(i + rng.normal(0, 0.06, size=x.size), x,
                        s=12, color=color, edgecolor="none", alpha=0.8)
    axes[0].set(xlabel="Group", ylabel="Measurement", xticks=[0, 1, 2])

    x = np.linspace(0, 10, 100)
    axes[1].plot(x, np.sin(x), color=OKABE_ITO[4], lw=1.5)
    axes[1].set(xlabel="Time", ylabel="Response")

    for ax, label in zip(axes, ("A", "B")):
        ax.text(-0.12, 1.08, label, transform=ax.transAxes,
                fontsize=10, fontweight="bold", va="top", ha="right")

    fig.savefig("example_multi_panel.pdf")
    fig.savefig("example_multi_panel.svg")


if __name__ == "__main__":
    main()
