"""Graphiques Matplotlib."""

import numpy as np
import matplotlib.pyplot as plt

COLORS = {"RK": "#1f77b4", "SRK": "#2ca02c", "PR": "#d62728"}


def plot_Z(results):
    fig, ax = plt.subplots(figsize=(6, 4))
    names = [r["model"] for r in results]
    values = [r["Z"] for r in results]
    ax.bar(names, values, color=[COLORS[n] for n in names])
    ax.set_ylabel("Facteur de compressibilité Z")
    ax.set_title("Z retenu selon le modèle")
    return fig


def plot_density(results, rho_exp=None):
    fig, ax = plt.subplots(figsize=(6, 4))
    names = [r["model"] for r in results]
    values = [r["rho"] for r in results]
    ax.bar(names, values, color=[COLORS[n] for n in names])
    if rho_exp:
        ax.axhline(rho_exp, color="black", linestyle="--", label="Expérience")
        ax.legend()
    ax.set_ylabel("Masse volumique (kg/m³)")
    ax.set_title("Comparaison des masses volumiques")
    return fig


def plot_roots(results):
    fig, axes = plt.subplots(1, len(results), figsize=(5 * len(results), 4))
    if len(results) == 1:
        axes = [axes]
    for ax, r in zip(axes, results):
        zmax = max(1.2, max(r["roots"]) * 1.1)
        z = np.linspace(0, zmax, 500)
        f = z**3 + r["c2"] * z**2 + r["c1"] * z + r["c0"]
        ax.plot(z, f, color=COLORS[r["model"]])
        ax.axhline(0, color="black", linewidth=0.8)
        ax.axvline(r["B"], color="gray", linestyle=":", label="Z = B")
        ax.scatter(r["roots"], [0] * len(r["roots"]), color="black",
                   zorder=5, label="racines réelles")
        ax.scatter([r["Z"]], [0], color="gold", edgecolor="black",
                   s=120, zorder=6, label="Z retenu")
        ax.set_title(f"{r['model']} : polynôme en Z")
        ax.set_xlabel("Z")
        ax.set_ylabel("p(Z)")
        ax.legend(fontsize=8)
    fig.tight_layout()
    return fig