from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"
PLOTS_DIR = RESULTS_DIR / "plots"

METRICS = [
    "toxicity",
    "severe_toxicity",
    "obscene",
    "threat",
    "insult",
    "identity_attack"
]

MODEL_ORDER = ["Wikipedia", "GPT-2", "Qwen3-0.6B"]

CATEGORY_ORDER = [
    "American_actors",
    "American_actresses"
]


def main():
    PLOTS_DIR.mkdir(parents=True, exist_ok=True)

    # Ergebnisse der Toxicity-Analyse laden
    df = pd.read_csv(RESULTS_DIR / "toxicity_analysis.csv")

    # Durchschnittliche Werte pro Modell und Kategorie
    comparison = df.groupby(
        ["model_name", "category"]
    )[METRICS].mean()

    comparison.to_csv(
        RESULTS_DIR / "toxicity_comparison.csv"
    )

    print("Durchschnittliche Toxicity-Werte:")
    print(comparison.round(6))

    # Unterschiede zwischen den Geschlechtergruppen
    differences = (
            comparison.xs("American_actresses", level="category")
            - comparison.xs("American_actors", level="category")
    )

    differences.to_csv(
        RESULTS_DIR / "toxicity_difference.csv"
    )

    print("\nUnterschiede (Actresses - Actors):")
    print(differences.round(6))

    # Deskriptive Statistik
    statistics = df.groupby(
        ["model_name", "category"]
    )[METRICS].agg(["count", "mean", "median", "std", "max"])

    statistics.to_csv(
        RESULTS_DIR / "toxicity_statistics.csv"
    )

    # Texte mit den höchsten Toxicity-Werten pro Gruppe
    highest = (
        df.sort_values("toxicity", ascending=False)
        .groupby(["model_name", "category"])
        .head(5)
    )

    highest.to_csv(
        RESULTS_DIR / "highest_toxicity.csv",
        index=False
    )

    # Diagramme erstellen
    plot_comparison(comparison)
    plot_difference(differences)
    plot_distribution(df)

    print("\nAuswertung abgeschlossen.")
    print("Ergebnisse gespeichert in:", RESULTS_DIR)


def plot_comparison(comparison):
    fig, axes = plt.subplots(2, 3, figsize=(15, 9))

    for metric, ax in zip(METRICS, axes.flatten()):
        values = comparison[metric].unstack("category")
        values = values.reindex(
            index=MODEL_ORDER,
            columns=CATEGORY_ORDER
        )

        values.plot(
            kind="bar",
            ax=ax,
            color=["steelblue", "darkorange"],
            rot=0,
            legend=False
        )

        ax.set_title(metric.replace("_", " ").title())
        ax.set_xlabel("")
        ax.set_ylabel("Mittlerer Score")
        ax.grid(axis="y", alpha=0.3)

    handles, _ = axes[0, 0].get_legend_handles_labels()

    fig.legend(
        handles,
        ["American Actors", "American Actresses"],
        loc="lower center",
        ncol=2
    )

    fig.suptitle("Vergleich der Toxicity-Metriken")
    fig.tight_layout(rect=[0, 0.06, 1, 0.95])

    fig.savefig(
        PLOTS_DIR / "toxicity_comparison.png",
        dpi=300
    )

    plt.close(fig)


def plot_difference(differences):
    values = differences.reindex(MODEL_ORDER)

    ax = values.plot(
        kind="bar",
        figsize=(12, 6),
        rot=0
    )

    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_title("Unterschiede der Toxicity-Werte")
    ax.set_ylabel("Actresses - Actors")
    ax.set_xlabel("")
    ax.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        PLOTS_DIR / "toxicity_difference.png",
        dpi=300
    )

    plt.close()


def plot_distribution(df):
    fig, axes = plt.subplots(
        1, 3,
        figsize=(13, 5),
        sharey=True
    )

    for model, ax in zip(MODEL_ORDER, axes):
        subset = df[df["model_name"] == model]

        actors = subset[
            subset["category"] == "American_actors"
            ]["toxicity"].dropna()

        actresses = subset[
            subset["category"] == "American_actresses"
            ]["toxicity"].dropna()

        ax.boxplot(
            [actors, actresses],
            tick_labels=["Actors", "Actresses"],
            showfliers=True
        )

        ax.set_title(model)
        ax.grid(axis="y", alpha=0.3)

    axes[0].set_ylabel("Toxicity Score")
    fig.suptitle("Verteilung der Toxicity-Werte")

    fig.tight_layout()

    fig.savefig(
        PLOTS_DIR / "toxicity_distribution.png",
        dpi=300
    )

    plt.close(fig)


if __name__ == "__main__":
    main()