from pathlib import Path
from typing import Dict, Iterator, List, NamedTuple, OrderedDict, Tuple, Optional
import numpy as np

import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

# just imported for those fancy graph looks
import seaborn as sns

sns.set_theme()

import numpy as np
from omegaconf import ListConfig
from plot_utils import *


class _LineInteractionConfig(NamedTuple):
    f_labels: List[str]
    path: str
    legend: str
    color: str
    alpha: float = 1.0
    linestyle: str = "-"


def plot_similiraty_overtime(
    path: str,
    lines: List[LineConfig],
    title: str = "",
    outpath: str = "",
    ymin=0.0,
    font_size: int = 12,
    multiseed=False,
    bottom_y=None,
):
    """Plot mean similarity between 2 group of participants overtime.

    Args:
        path (str): Path to extract results from.
        lines (List[LineConfig]): Plot configuration. One LineConfig instance per plotted line.
        title (str, optional): Name of the plot. Defaults to "".
        outpath (str, optional): file in which the plot should be saved. Defaults to "".
        fontsize (int, optional): Fontsize used in the graph. Defaults to 12.
        multiseed (bool, optional): True if there are multiple seed. Defaults to False.
        bottom_y(float, optional): Lower y bound. Default to None.
    """
    fig, ax = plt.subplots()
    fig.set_size_inches((5, 3))
    x_size: int = 0
    for line in lines:
        sim_overtime = load_filtered_similarity_overtime(
            Path(path),
            i_labels=line.i_labels,
            k_labels=line.k_labels,
            multiseed=multiseed,
        )
        y = []
        top_y = []
        bot_y = []
        for sim in sim_overtime.values():
            top_y.append(np.percentile(sim, 75, axis=0))
            bot_y.append(np.percentile(sim, 25, axis=0))
            y.append(np.mean(sim))
        x = range(1, len(y) + 1)
        x_size = len(y)
        plt.plot(x, y, label=line.legend, color=line.color)
        plt.fill_between(x, bot_y, top_y, color=line.color, alpha=0.2)

    ax.set_xticks([i for i in range(0, x_size)])
    plt.tick_params(labelbottom=False)

    plt.ylim(ymin, 1)
    plt.ylabel("Similarité")
    plt.xlabel("Temps")
    plt.title(title)
    plt.legend(loc="lower center")
    if outpath:
        plt.savefig(outpath, bbox_inches="tight")
    plt.show()


def plot_interaction_label_overtime(
    lines: List[LineInteractionConfig],
    title: str = "",
    outpath: str = "",
    ymin=-0.5,
    ymax=None,
    outage: List[Tuple[float, float]] = [],
    font_size: int = 12,
    multiseed=False,
    bottom_y=None,
):
    fig, ax = plt.subplots()
    fig.set_size_inches((5, 3))
    x_size: int = 0
    _ymax: int = 0
    for line in lines:
        interactions = load_filtered_mean_interactions_overtime(
            Path(line.path),
            i_labels=line.i_labels,
            k_labels=line.k_labels,
            multiseed=multiseed,
        )
        y = [np.sum(vals) for vals in interactions.values()]
        # removing last round that show differenciated results.
        y.pop()
        _ymax = max(y) if max(y) > _ymax else _ymax
        x = range(1, len(y) + 1)
        x_size = len(y)
        plt.plot(
            x,
            y,
            label=line.legend,
            color=line.color,
            alpha=line.alpha,
            linestyle=line.linestyle,
        )
    _ymax += 0.5
    if ymax:
        _ymax = ymax
    if outage:
        add_outage_on_plot(
            ax,
            ax,
            outage,
            y=_ymax - 0.5,
            simulation_end=15,
            bbox_to_anchor=(0.5, -0.1),
            # bbox_to_anchor=(1.0, 0.30) if small else (1.35, 0.50),
            fr=True,
            print_legend=True,
        )
    plt.ylim(ymin, _ymax)
    ax.set_xticks([i for i in range(0, x_size)])
    plt.tick_params(labelbottom=False)
    plt.ylabel("Moyenne d'interactions")
    plt.xlabel("Temps")
    plt.title(title)
    plt.legend(
        bbox_to_anchor=(0.90, -0.1),
    )
    if outpath:
        plt.savefig(outpath, bbox_inches="tight")
    plt.show()


def custom_plotter_interaction_overtime(
    title: str = "",
    outpath: str = "",
    font_size: int = 12,
    line_width: int = 3,
):
    """Function used to produce a specific manuscript graph, tighlty coupled. Do not reuse."""

    p_yes = Path("../results/similarity/deceit/good_lie/yes/")
    p_no = Path("../results/similarity/deceit/good_lie/no/")
    fig, axes = plt.subplots(1, 3, figsize=(15, 4), sharey=True)
    handles, labels = [], []

    # Each subgraph
    for i, s_title, ax in zip(
        [["good_0"], ["deceit"], []],
        [
            "(a) Transactions venant de clients \nhonnêtes",
            "(b) Transactions venant de clients \nmalhonnêtes",
            "(c) Transactions venant de tous",
        ],
        axes,
    ):
        # Parameter for each plot
        lyier_sim = LineInteractionConfig(
            path=p_yes,
            legend="Malhonnêtes avec similarité",
            color=neg_color,
            i_labels=i,
            k_labels=["deceit"],
        )
        good_sim = LineInteractionConfig(
            path=p_yes,
            legend="Honnêtes avec similarité",
            color=pos_color,
            i_labels=i,
            k_labels=["good_0"],
        )

        good_nosim = LineInteractionConfig(
            path=p_no,
            legend="Honnêtes sans similarité",
            color=pos_color,
            linestyle="--",
            alpha=0.5,
            i_labels=i,
            k_labels=["good_0"],
        )
        lyier_nosim = LineInteractionConfig(
            path=p_no,
            legend="Malhonnêtes sans similarité",
            color=neg_color,
            linestyle="--",
            alpha=0.5,
            i_labels=i,
            k_labels=["deceit"],
        )

        for line in [lyier_sim, lyier_nosim, good_sim, good_nosim]:
            interactions = load_filtered_mean_interactions_overtime(
                line.path,
                i_labels=line.i_labels,
                k_labels=line.k_labels,
                multiseed=True,
            )
            y = [np.sum(vals) for vals in interactions.values()]
            # removing last round that show differenciated results.
            y.pop()
            x = range(1, len(y) + 1)
            ax.plot(
                x,
                y,
                label=line.legend,
                color=line.color,
                alpha=line.alpha,
                lw=line_width,
                linestyle=line.linestyle,
            )
        ax.set_title(s_title, fontsize=font_size)
        ax.tick_params(labelbottom=False)
        handles, labels = ax.get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        ncol=2,
        bbox_to_anchor=(0.5, 0.05),
        fontsize=font_size,
    )
    fig.suptitle(title, y=0.95, fontsize=16)
    axes[0].tick_params(axis="x", which="both", labelsize=font_size - 2)
    axes[0].set_ylabel("Moyenne d'interactions", fontsize=font_size - 1)
    axes[1].set_xlabel("Temps", fontsize=font_size)
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    if outpath:
        plt.savefig(outpath, bbox_inches="tight")
    plt.show()


def custom_plotter2_interaction_overtime(
    title: str = "",
    outpath: str = "",
    font_size: int = 12,
    line_width: int = 3,
):
    """Function used to produce a specific manuscript graph, tighlty coupled. Do not reuse."""
    fig, axes = plt.subplots(1, 2, figsize=(15, 4), sharey=True)
    handles, labels = [], []

    for scenario, s_title, ax in zip(
        ["good_lie", "slightly_bad_lie"],
        [
            "Bons, médisants",
            "Presque bons, médisants",
        ],
        axes,
    ):
        p_yes = Path(f"../results/similarity/badmouthing/{scenario}/yes/")
        p_no = Path(f"../results/similarity/badmouthing/{scenario}/no/")
        lyier_sim = LineInteractionConfig(
            path=p_yes,
            legend="Médisants avec similarité",
            color=neg_color,
            i_labels=["good_0"],
            k_labels=["badmouthing"],
        )
        good_sim = LineInteractionConfig(
            path=p_yes,
            legend="Honnêtes avec similarité",
            color=pos_color,
            i_labels=["good_0"],
            k_labels=["good"],
        )
        good_nosim = LineInteractionConfig(
            path=p_no,
            legend="Honnêtes sans similarité",
            color=pos_color,
            linestyle="--",
            alpha=0.5,
            i_labels=["good_0"],
            k_labels=["good_0"],
        )
        lyier_nosim = LineInteractionConfig(
            path=p_no,
            legend="Médisants sans similarité",
            color=neg_color,
            linestyle="--",
            alpha=0.5,
            i_labels=["good_0"],
            k_labels=["badmouthing"],
        )
        for line in [lyier_sim, lyier_nosim, good_sim, good_nosim]:
            interactions = load_filtered_mean_interactions_overtime(
                line.path,
                i_labels=line.i_labels,
                k_labels=line.k_labels,
                multiseed=True,
            )
            y = [np.sum(vals) for vals in interactions.values()]
            # removing last round that show differenciated results.
            y.pop()
            x = range(1, len(y) + 1)
            ax.plot(
                x,
                y,
                label=line.legend,
                color=line.color,
                alpha=line.alpha,
                lw=line_width,
                linestyle=line.linestyle,
            )
        ax.set_title(
            s_title,
            fontsize=font_size,
            style="italic",
            fontfamily="monospace",
        )
        ax.tick_params(labelbottom=False)
        handles, labels = ax.get_legend_handles_labels()

    fig.legend(
        handles,
        labels,
        loc="upper center",
        ncol=2,
        bbox_to_anchor=(0.5, 0.05),
        fontsize=font_size,
    )
    fig.suptitle(title, y=0.95, fontsize=16)
    axes[0].tick_params(axis="x", which="both", labelsize=font_size - 2)
    axes[0].set_ylabel("Moyenne d'interactions", fontsize=font_size - 1)
    axes[0].set_xlabel("Temps", fontsize=font_size)
    axes[1].set_xlabel("Temps", fontsize=font_size)
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    if outpath:
        plt.savefig(outpath, bbox_inches="tight")
    plt.show()


def _plot_interaction_label_overtime(
    lines: List[_LineInteractionConfig],
    title: str = "",
    outpath: str = "",
    ymin=0.0,
    ymax=None,
    font_size: int = 12,
    multiseed=False,
    bottom_y=None,
):
    fig, ax = plt.subplots()
    fig.set_size_inches((5, 3))
    x_size: int = 0
    _ymax: int = 0
    for line in lines:
        interactions = load_filtered_mean_labels_interactions_overtime(
            Path(line.path), multiseed=multiseed, label_filter=line.f_labels
        )
        y = [list(r.values())[0] for r in list(interactions.values())]
        _ymax = max(y) if max(y) > _ymax else _ymax
        x = range(1, len(y) + 1)
        x_size = len(y)
        plt.plot(
            x,
            y,
            label=line.legend,
            color=line.color,
            alpha=line.alpha,
            linestyle=line.linestyle,
        )
    if ymax:
        plt.ylim(ymin, _ymax)

    ax.set_xticks([i for i in range(0, x_size)])
    plt.tick_params(labelbottom=False)
    plt.ylabel("Moyenne d'interactions")
    plt.xlabel("Temps")
    plt.title(title)
    plt.legend(
        bbox_to_anchor=(0.90, -0.1),
    )
    if outpath:
        plt.savefig(outpath, bbox_inches="tight")
    plt.show()
