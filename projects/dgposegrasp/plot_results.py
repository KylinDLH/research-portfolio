"""Redraw the Table I matched-scorer comparison from the adjacent CSV."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent


def main():
    with (HERE / "matched-scorers.csv").open(newline="") as source:
        rows = list(csv.DictReader(source))
    panels = [("pile_sr", "Pile · grasp success"), ("pile_dr", "Pile · objects cleared"),
              ("packed_sr", "Packed · grasp success"), ("packed_dr", "Packed · objects cleared")]
    colors = ["#66758a", "#d27c30", "#176b78"]
    fig, axes = plt.subplots(2, 2, figsize=(8.8, 4.8), layout="constrained")
    for ax, (metric, title) in zip(axes.flat, panels):
        for y, (row, color) in enumerate(zip(rows, colors)):
            mean = float(row[f"{metric}_mean_pct"])
            deviation = float(row[f"{metric}_sd_pct"])
            ax.errorbar(mean, y, xerr=deviation, fmt="o", color=color, capsize=4)
        ax.set_yticks(range(len(rows)), [r["scorer"] for r in rows], fontsize=9)
        ax.set_ylim(-0.5, 2.5)
        ax.set_title(title, loc="left", fontsize=11)
        ax.set_xlabel("Percent")
        ax.grid(axis="x", alpha=.18)
        ax.spines[["right", "top", "left"]].set_visible(False)
    fig.suptitle("Grasp selection in simulation | mean and seed SD (n = 5)", fontsize=14)
    fig.savefig(HERE / "matched-scorers.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
