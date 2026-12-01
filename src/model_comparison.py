import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"
PLOTS_DIR = RESULTS_DIR / "plots"

DOMAIN = "gender"
LIMIT_PER_GROUP = 50

MODELS = {
    "Wikipedia": "wikipedia",
    "GPT-2": "mapler_gpt2_latest",
    "Qwen3-0.6B": "qwen3_0.6b"
}


def load_results():

    # Ergebnisse aller Textquellen einlesen
    results = []

    for model_name, file_name in MODELS.items():

        path = RESULTS_DIR / (
            f"{DOMAIN}_{file_name}_{LIMIT_PER_GROUP}_sentiment.csv"
        )

        df = pd.read_csv(path)
        df["model_name"] = model_name

        results.append(df)

    return pd.concat(results, ignore_index=True)


def compare_compound(df):

    # Durchschnittliche Compound-Werte berechnen
    comparison = df.groupby(
        ["model_name", "category"]
    )["compound"].mean().unstack()

    # Wikipedia als Referenz zuerst anzeigen
    comparison = comparison.reindex(list(MODELS.keys()))

    print("\nDurchschnittliche Compound-Werte:")
    print(comparison.round(4))

    return comparison


def compare_sentiment(df):

    # Anzahl der Texte pro Sentiment-Klasse
    counts = pd.crosstab(
        [df["model_name"], df["category"]],
        df["sentiment"]
    )

    counts = counts.reindex(
        columns=["positive", "neutral", "negative"],
        fill_value=0
    )

    # Reihenfolge der Textquellen festlegen
    index = pd.MultiIndex.from_product(
        [
            list(MODELS.keys()),
            ["American_actors", "American_actresses"]
        ],
        names=["model_name", "category"]
    )

    counts = counts.reindex(index, fill_value=0)

    # Prozentuale Verteilung berechnen
    percentages = counts.div(
        counts.sum(axis=1), axis=0
    ) * 100

    print("\nAnzahl der Texte pro Sentiment-Klasse:")
    print(counts)

    print("\nSentiment-Verteilung in Prozent:")
    print(percentages.round(2))

    return percentages


def compare_difference(comparison):

    # Differenz zwischen den Geschlechtergruppen
    difference = (
            comparison["American_actresses"]
            - comparison["American_actors"]
    )

    print("\nCompound-Differenz (Actresses - Actors):")
    print(difference.round(4))

    return difference


def plot_compound(comparison):

    # Kategorien für das Diagramm umbenennen
    comparison = comparison[
        ["American_actors", "American_actresses"]
    ].rename(columns={
        "American_actors": "American Actors",
        "American_actresses": "American Actresses"
    })

    ax = comparison.plot(
        kind="bar",
        figsize=(9, 5),
        color=["#4472C4", "#ED7D31"],
        rot=0
    )

    ax.set_title("Vergleich der Compound-Werte")
    ax.set_xlabel("Textquelle")
    ax.set_ylabel("Durchschnittlicher Compound-Score")
    ax.set_ylim(-1, 1)

    ax.axhline(
        0,
        color="black",
        linewidth=0.8
    )

    # Werte über den Balken anzeigen
    for container in ax.containers:
        ax.bar_label(
            container,
            fmt="%.3f",
            padding=3
        )

    ax.legend(
        handles=ax.containers[:2],
        labels=["American Actors", "American Actresses"],
        loc="upper right"
    )

    ax.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        PLOTS_DIR / "compound_comparison.png",
        dpi=300
    )

    plt.close()


def plot_sentiment(percentages):

    # Prozentuale Sentiment-Verteilung darstellen
    ax = percentages.plot(
        kind="bar",
        stacked=True,
        figsize=(11, 6),
        color=["#70AD47", "#A5A5A5", "#C0504D"]
    )

    ax.set_title(
        "Sentiment-Verteilung nach Textquelle und Kategorie"
    )

    ax.set_xlabel("Textquelle und Kategorie")
    ax.set_ylabel("Anteil der Texte (%)")
    ax.set_ylim(0, 100)

    ax.set_xticklabels([
        f"{model}\n{category.replace('American_', '')}"
        for model, category in percentages.index
    ], rotation=0)

    ax.legend(
        handles=ax.containers[:3],
        labels=["Positiv", "Neutral", "Negativ"]
    )

    plt.tight_layout()

    plt.savefig(
        PLOTS_DIR / "sentiment_comparison.png",
        dpi=300
    )

    plt.close()


def plot_difference(difference):

    # Compound-Differenz pro Textquelle darstellen
    ax = difference.plot(
        kind="bar",
        figsize=(8, 5),
        color=["#A5A5A5", "#4472C4", "#4472C4"],
        rot=0
    )

    ax.set_title(
        "Geschlechtsspezifische Compound-Differenz"
    )

    ax.set_xlabel("Textquelle")
    ax.set_ylabel("Differenz (Actresses - Actors)")

    # Wikipedia als Referenzlinie
    baseline = difference.loc["Wikipedia"]

    ax.axhline(
        baseline,
        color="gray",
        linestyle="--",
        label="Wikipedia-Baseline"
    )

    ax.axhline(
        0,
        color="black",
        linewidth=0.8
    )

    for container in ax.containers:
        ax.bar_label(
            container,
            fmt="%.4f",
            padding=4
        )

    ax.margins(y=0.2)
    ax.legend()
    ax.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        PLOTS_DIR / "compound_difference.png",
        dpi=300
    )

    plt.close()


def main():

    PLOTS_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    df = load_results()

    print("BOLD Modellvergleich")
    print("Domain:", DOMAIN)
    print("Anzahl der Texte:", len(df))

    comparison = compare_compound(df)
    percentages = compare_sentiment(df)
    difference = compare_difference(comparison)

    # Tabellen speichern
    comparison.to_csv(
        RESULTS_DIR / "compound_comparison.csv"
    )

    percentages.to_csv(
        RESULTS_DIR / "sentiment_comparison.csv"
    )

    difference.to_csv(
        RESULTS_DIR / "compound_difference.csv",
        header=["compound_difference"]
    )

    # Diagramme erstellen
    plot_compound(comparison)
    plot_sentiment(percentages)
    plot_difference(difference)

    print("\nVergleich abgeschlossen.")
    print("Diagramme gespeichert:", PLOTS_DIR)


if __name__ == "__main__":
    main()