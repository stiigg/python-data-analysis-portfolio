"""Reusable plotting utilities with consistent styling."""

from typing import Optional, Tuple

import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams["figure.figsize"] = (12, 6)
plt.rcParams["font.size"] = 10


def plot_distribution_comparison(
    df,
    column: str,
    hue: str,
    title: Optional[str] = None,
    figsize: Tuple[int, int] = (12, 6),
):
    """Plot overlapping distributions and box plots for comparison."""

    fig, axes = plt.subplots(1, 2, figsize=figsize)

    sns.histplot(data=df, x=column, hue=hue, kde=True, ax=axes[0], alpha=0.6)
    axes[0].set_title(f"{column} Distribution by {hue}")

    sns.boxplot(data=df, x=hue, y=column, ax=axes[1])
    axes[1].set_title(f"{column} Box Plot by {hue}")

    if title:
        fig.suptitle(title, fontsize=14, fontweight="bold")

    plt.tight_layout()
    return fig
