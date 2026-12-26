"""Rebuild the lecture figures with Python, NumPy and Matplotlib.

From any working directory run: python path/to/figures/draw_figures.py
The deterministic plots are saved beside this script.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle

OUTPUT = Path(__file__).resolve().parent
BLUE = "#18558a"
ORANGE = "#aa4b18"
DARK = "#20313d"
LIGHT = "#c8d1d6"


def chart(width=6.9, height=3.8):
    fig, ax = plt.subplots(figsize=(width, height), layout="constrained")
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["bottom", "left"]].set_color(LIGHT)
    ax.tick_params(color=LIGHT, labelcolor=DARK)
    ax.set_axisbelow(True)
    ax.grid(color="#e7ecee", linewidth=0.8)
    return fig, ax


def save(fig, filename):
    fig.savefig(OUTPUT / filename, dpi=160, facecolor="white")
    plt.close(fig)


def ridge():
    x = np.array([-1, 0, 1])
    y = np.array([1, 2, 6])
    xc = x - x.mean()
    slope_ols = xc @ (y - y.mean()) / (xc @ xc)
    penalty = 2 / 3
    slope_ridge = xc @ (y - y.mean()) / (xc @ xc + len(x) * penalty)
    grid = np.linspace(-1, 1)
    fig, ax = chart()
    ax.plot(grid, y.mean() + slope_ols * grid, color=BLUE, lw=2.3,
            label="Least squares")
    ax.plot(grid, y.mean() + slope_ridge * grid, color=ORANGE, lw=2.3,
            linestyle="--", label="Ridge")
    ax.scatter(x, y, color=DARK, s=48, zorder=4, label="Observed")
    ax.set(xlabel="Temperature offset (°C)", ylabel="Drying time (min)",
           xticks=[-1, -0.5, 0, 0.5, 1], xlim=(-1.12, 1.12), ylim=(0, 6.7))
    ax.legend(loc="upper left", frameon=False)
    save(fig, "ridge-drying-time.png")


def neighbours():
    inputs = np.array([[1500, 62], [1560, 60], [1600, 60.5], [1440, 62.4]])
    query = np.array([1500, 60])
    scaled = (inputs - query) / np.array([100, 2])
    fig, ax = chart(height=4.2)
    for indices, label, colour, marker in [
        ([1, 2], "Normal", BLUE, "o"), ([0, 3], "Fault", ORANGE, "^")
    ]:
        ax.scatter(*scaled[indices].T, s=80, color=colour, marker=marker,
                   label=label, zorder=4)
    for name, point in zip("ABCD", scaled):
        ax.annotate(name, point, xytext=(6, 4), textcoords="offset points",
                    color=DARK, fontweight="bold")
    ax.scatter(0, 0, s=86, marker="*", color=DARK, label="Query", zorder=5)
    radius = np.sort(np.linalg.norm(scaled, axis=1))[2]
    ax.add_patch(Circle((0, 0), radius, fill=False, lw=1.6, edgecolor="#586b75",
                        linestyle="--", label="3-neighbour radius"))
    ax.set_aspect("equal", adjustable="box")
    ax.set(xlim=(-1.28, 1.36), ylim=(-1.15, 1.48),
           xlabel="Speed difference / 100 rpm",
           ylabel="Temperature difference / 2 °C")
    ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5), frameon=False)
    save(fig, "neighbourhood-scaled.png")


def pca():
    data = np.array([[-2, -1], [-1, -2], [1, 2], [2, 1]])
    new = np.array([4, -4])
    v = np.linalg.eigh(np.cov(data.T))[1][:, -1]
    projected = (data @ v)[:, None] * v
    fig, ax = chart(height=4.5)
    line = np.array([-3.0, 3.0])
    ax.plot(line, line, color=BLUE, label="First component", lw=1.9)
    for point, foot in zip(data, projected):
        ax.plot([point[0], foot[0]], [point[1], foot[1]],
                color=ORANGE, linestyle="--", lw=1.5)
    ax.plot([0, new[0]], [0, new[1]], color=ORANGE, linestyle="--",
            label="Projection residual", lw=1.6)
    ax.scatter(*data.T, color=DARK, s=48, label="Training records", zorder=4)
    ax.scatter(*projected.T, edgecolor=BLUE, facecolor="white", marker="s",
               s=38, label="Reconstruction", zorder=5)
    ax.scatter(0, 0, edgecolor=BLUE, facecolor="white", marker="s", s=38, zorder=5)
    ax.scatter(*new, color=ORANGE, s=83, marker="D", label="New record", zorder=5)
    ax.annotate("(4, −4)", new, xytext=(-12, 8), textcoords="offset points",
                ha="right", color=ORANGE)
    ax.set_aspect("equal", adjustable="box")
    ax.set(xlim=(-3.5, 4.7), ylim=(-4.7, 3.5),
           xlabel="Centred sensor 1", ylabel="Centred sensor 2",
           xticks=[-2, 0, 2, 4], yticks=[-4, -2, 0, 2])
    ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5), frameon=False)
    save(fig, "pca-sensor-residuals.png")


if __name__ == "__main__":
    plt.rcParams.update({"font.size": 10, "text.color": DARK,
                         "axes.labelcolor": DARK, "legend.fontsize": 9})
    ridge()
    neighbours()
    pca()
