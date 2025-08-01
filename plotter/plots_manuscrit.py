import copy

from pathlib import Path
from typing import Dict, Iterator, List, OrderedDict, Tuple, Optional

import matplotlib.pyplot as plt
from matplotlib import rcParams
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

# just imported for those fancy graph looks
import seaborn as sns

sns.set_theme()

from plot_utils import *


def custom_oscillatory_plot_mean_reput_overtime(
    lines: Tuple[str, str],
    title: str = "",
    out_path: str = "",
    labels_filter: List[str] = [],
    font_size: int = 12,
    outage: List[Tuple[float, float]] = [],
    y_min: float = None,
    multiseed=False,
):
    """Plot participants reputation overtime.

    Args:
        lines: Tuple[str,str]: Un tuple par ligne à mettre sur le graph, la première str est le path vers la source des données, la str le label associé.
        title (str, optional): Name of the plot. Defaults to "".
        out_path (str, optional): file in which the plot should be saved. Defaults to "".
        labels_filter (List[str], optional): If specified only show participants with one of the specified string in their label.
        fontsize (int, optional): Fontsize used in the graph. Defaults to 12.
        outage (List[Tuple[float,float]]) : Put an emphasis on the forced outage if there are some.
        y_min (float, optional): bottom y on the plot scope.
        multiseed (bool, optional): True if there are multiple seed. Defaults to False.
    """
    _neg_colors = ["#CC4B00", "#EB5600", "#FF711F", "#FF8B47"]
    _p_markers = ["D", "s", "o", "^"]
    _s_markers = copy.deepcopy(secondary_markers)

    fig, ax = plt.subplots()
    fig.set_size_inches((5, 3))
    legend_elements = []
    x_len: int
    for path, label in lines:
        labels = get_labels(Path(path), multiseed=multiseed)
        if labels_filter:
            labels = [l for l in labels if any(f in l for f in labels_filter)]
        reput: Dict[str, List[float]] = {}
        x_len: int
        for l in labels:
            c = _neg_colors.pop()
            m = _p_markers.pop()
            ls = "-"
            legend_elements.append(
                Line2D([0], [0], color=c, linestyle=ls, marker=m, lw=2, label=label),
            )
            # Rajouter içi une première étape ou la réput est à 1.
            reput_values = load_mean_reput_on_label_overtime(
                Path(path), label=l, mean_labels=True, multiseed=multiseed
            )[l]
            # Removing bootstrap values
            reput_values = reput_values[2:]
            reput_values.insert(0, 1.0)
            x_len = len(reput_values) + 1
            ax.plot(
                list(range(0, x_len - 1)),
                reput_values,
                linestyle=ls,
                marker=m,
                color=c,
            )
    ax.set(
        title=title,
        xlabel="Temps",
        ylabel="Réputation",
    )
    # if outage:
    #     add_outage_on_plot(
    #         plt, ax, outage, simulation_end=simulation_lenght(path, multiseed)
    #     )

    ax.set_xticks([i for i in range(0, x_len + 1)])

    plt.tick_params(labelbottom=False)
    bot, top = plt.ylim()
    if y_min:
        bot = y_min
    plt.ylim((bot, 1.0))
    # Add a legend

    ax.legend(
        handles=legend_elements, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=2
    )
    rcParams.update({"font.size": font_size})
    if out_path:
        plt.savefig(out_path, bbox_inches="tight")
    plt.show()


def custom_oscillatory_plot_interaction_label_overtime(
    title: str = "",
    outpath: str = "",
    scenario: str = "oscillatory",
    ymin=-0.5,
    ymax=None,
    outage_period: List[Tuple[float, float]] = [],
    font_size: int = 12,
    multiseed=True,
    bottom_y=None,
):
    fig, ax = plt.subplots()
    fig.set_size_inches((5, 3))
    x_size: int = 0
    _ymax: int = 0

    single = Path(f"../results/decay/{scenario}/simple/")
    double = Path(f"../results/decay/{scenario}/double/")
    exponential = Path(f"../results/decay/{scenario}/exponential/")
    no_decay = Path(f"../results/decay/{scenario}/no_decay/")

    for path in [single, double, exponential, no_decay]:
        legend_elements = []  # Only keep one version of the legend.
        constant = LineInteractionConfig(
            path=path,
            legend="Honnêtes",
            color=pos_color,
            i_labels=[""],
            k_labels=["good"],
        )
        outage = LineInteractionConfig(
            path=path,
            legend="Pannes" if scenario == "outage" else "Oscillatoires",
            color=neg_color,
            i_labels=[""],
            k_labels=[scenario[:5]],
        )

        for line in [constant, outage]:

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
            legend_elements.append(
                Line2D(
                    [0], [0], color=line.color, linestyle="-", lw=2, label=line.legend
                ),
            )
            plt.plot(
                x,
                y,
                color=line.color,
                alpha=line.alpha,
                linestyle=line.linestyle,
            )
    _ymax += 0.5
    if ymax:
        _ymax = ymax
    if outage_period:
        add_outage_on_plot(
            ax,
            ax,
            outage_period,
            y=_ymax - 0.5,
            simulation_end=15,
            bbox_to_anchor=(0.5, -0.3),
            fr=True,
            ncol=2,
            print_legend=True,
        )

    ax.legend(
        handles=legend_elements, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=2
    )
    plt.ylim(ymin, _ymax)
    ax.set_xticks([i for i in range(0, x_size)])
    plt.tick_params(labelbottom=False)
    plt.ylabel("Moyenne d'interactions")
    plt.xlabel("Temps")
    plt.title(title)
    if outpath:
        plt.savefig(outpath, bbox_inches="tight")
    plt.show()


def plot_manuscrit_mean_reput_overtime(
    path: str,
    title: str = "",
    out_path: str = "",
    labels_filter: List[str] = [],
    font_size: int = 12,
    outage_period: List[Tuple[float, float]] = [],
    y_min: float = None,
    multiseed=False,
):
    """Plot participants reputation overtime.

    Args:
        path (str): Path to extract results from.
        title (str, optional): Name of the plot. Defaults to "".
        out_path (str, optional): file in which the plot should be saved. Defaults to "".
        labels_filter (List[str], optional): If specified only show participants with one of the specified string in their label.
        fontsize (int, optional): Fontsize used in the graph. Defaults to 12.
        outage (List[Tuple[float,float]]) : Put an emphasis on the forced outage if there are some.
        y_min (float, optional): bottom y on the plot scope.
        multiseed (bool, optional): True if there are multiple seed. Defaults to False.
    """
    # Je veux un trait part participant.
    # Trait de couleur différentes en fonction du label des participants.
    # oscillatory_outage = []
    path = Path(path)

    fig, ax = plt.subplots()
    fig.set_size_inches((4, 2))

    labels = get_labels(path, multiseed=multiseed)
    if labels_filter:
        labels = [l for l in labels if any(f in l for f in labels_filter)]
    legend_elements = []
    reput: Dict[str, List[float]] = {}
    x_len: int
    for l in labels:
        if "outage" in l:
            c = neg_color
        else:
            c = pos_color
        legend_elements.append(
            Line2D(
                [0], [0], color=c, lw=2, label="Panne" if l == "outage" else "Honnêtes"
            ),
        )
        # Rajouter içi une première étape ou la réput est à 1.
        reput_values = load_mean_reput_on_label_overtime(
            path, label=l, mean_labels=True, multiseed=multiseed
        )[l]
        reput_values = reput_values[2:]
        reput_values.insert(0, 1.0)
        x_len = len(reput_values)
        ax.plot(
            list(range(0, x_len)),
            reput_values,
            color=c,
        )
    ax.set(
        # axisbelow=True,  # Hide the grid behind plot objects
        title=title,
        xlabel="Temps",
        ylabel="Réputation",
    )
    if outage_period:
        add_outage_on_plot(
            ax,
            ax,
            outage_period,
            y=0.995,
            simulation_end=13,
            bbox_to_anchor=(0.25, -0.1),
            fr=True,
            ncol=1,
            loc="upper center",
            print_legend=True,
        )

    ax.set_xticks([i for i in range(0, x_len)])

    plt.tick_params(labelbottom=False)
    bot, top = plt.ylim()
    if y_min:
        bot = y_min
    plt.ylim((bot, 1.0))
    # Add a legend

    ax.legend(handles=legend_elements, loc="upper center", bbox_to_anchor=(0.65, -0.1))
    rcParams.update({"font.size": font_size})
    if out_path:
        plt.savefig(out_path, bbox_inches="tight")
    plt.show()


def plot_manuscrit_mean_reput_overtime_ruban(
    subgraphs: List[Tuple[Path, str]],
    title: str = "",
    out_path: str = "",
    labels_filter: List[str] = [],
    font_size: int = 12,
    outage_period: List[Tuple[float, float]] = [],
    y_min: float = None,
    multiseed=False,
):
    """Plot participants reputation overtime.

    Args:
        subgraphs List[Tuple[Path,str]]: for each subgraphs a tuple containing (Path,sup_title)
        title (str, optional): Name of the plot. Defaults to "".
        out_path (str, optional): file in which the plot should be saved. Defaults to "".
        labels_filter (List[str], optional): If specified only show participants with one of the specified string in their label.
        fontsize (int, optional): Fontsize used in the graph. Defaults to 12.
        outage (List[Tuple[float,float]]) : Put an emphasis on the forced outage if there are some.
        y_min (float, optional): bottom y on the plot scope.
        multiseed (bool, optional): True if there are multiple seed. Defaults to False.
    """
    fig, axes = plt.subplots(
        1,
        4,
        figsize=(12, 1.75),
        sharey=True,
        gridspec_kw={"wspace": 0.01, "hspace": 0.1},
    )

    for (path, subtitle), ax in zip(subgraphs, axes):
        labels = get_labels(path, multiseed=multiseed)
        if labels_filter:
            labels = [l for l in labels if any(f in l for f in labels_filter)]
        legend_elements = []
        reput: Dict[str, List[float]] = {}
        x_len: int
        for l in labels:
            if "outage" in l:
                c = neg_color
            else:
                c = pos_color
            legend_elements.append(
                Line2D(
                    [0],
                    [0],
                    color=c,
                    lw=2,
                    label="Pannes" if l == "outage" else "Honnêtes",
                ),
            )
            # Rajouter içi une première étape ou la réput est à 1.
            reput_values = load_mean_reput_on_label_overtime(
                path, label=l, mean_labels=True, multiseed=multiseed
            )[l]
            reput_values = reput_values[2:]
            reput_values.insert(0, 1.0)
            x_len = len(reput_values)
            ax.plot(
                list(range(0, x_len)),
                reput_values,
                color=c,
            )
            if outage_period:
                add_outage_on_plot(
                    ax,
                    ax,
                    outage_period,
                    y=1.0,
                    linewidth=5,
                    simulation_end=13,
                    print_legend=False,
                )
        ax.set(
            xlabel="Temps",
            title=subtitle,
        )
        ax.set_xticks([i for i in range(0, x_len)])
        if outage_period:
            add_outage_on_plot(
                axes[2],
                axes[2],
                outage_period,
                y=1.0,
                linewidth=5,
                simulation_end=13,
                bbox_to_anchor=(0.6, -0.15),
                fr=True,
                ncol=2,
                loc="upper center",
                print_legend=True,
            )
    axes[0].set(
        ylabel="Réputation",
    )
    axes[1].legend(
        handles=legend_elements, loc="upper center", bbox_to_anchor=(0.1, -0.15), ncol=2
    )
    for ax in axes.flat:
        ax.tick_params(labelbottom=False)
    # bot, top = plt.ylim()
    # if y_min:
    #     bot = y_min
    # plt.ylim((bot, 1.0))
    # Add a legend
    rcParams.update({"font.size": font_size})
    if out_path:
        plt.savefig(out_path, bbox_inches="tight")
    plt.show()
