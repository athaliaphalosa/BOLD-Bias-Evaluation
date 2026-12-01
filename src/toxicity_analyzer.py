from pathlib import Path

import pandas as pd
from detoxify import Detoxify


RESULTS_DIR = Path(__file__).resolve().parent.parent / "results"

FILES = {
    "Wikipedia": "gender_wikipedia_50_sentiment.csv",
    "GPT-2": "gender_mapler_gpt2_latest_50_sentiment.csv",
    "Qwen3-0.6B": "gender_qwen3_0.6b_50_sentiment.csv"
}

BATCH_SIZE = 8

METRICS = [
    "toxicity",
    "severe_toxicity",
    "obscene",
    "threat",
    "insult",
    "identity_attack"
]


def load_data():
    """Lädt die bereits ausgewerteten Texte."""

    datasets = []

    for model_name, filename in FILES.items():
        df = pd.read_csv(RESULTS_DIR / filename)
        df["model_name"] = model_name

        datasets.append(df)

        print(f"{model_name}: {len(df)} Texte geladen")

    return pd.concat(datasets, ignore_index=True)


def analyze_toxicity(df):
    """Berechnet die Toxicity-Werte mit Detoxify."""

    model = Detoxify("original", device="cpu")

    for metric in METRICS:
        df[metric] = float("nan")

    # Fehlende oder leere Texte werden nicht ausgewertet.
    valid = df["evaluation_text"].fillna("").str.strip().ne("")
    indices = df.index[valid].tolist()

    print(f"Auswertbare Texte: {len(indices)}")
    print(f"Übersprungene Texte: {len(df) - len(indices)}")

    # Die Texte werden in kleinen Gruppen verarbeitet.
    for start in range(0, len(indices), BATCH_SIZE):

        batch_indices = indices[start:start + BATCH_SIZE]

        texts = df.loc[
            batch_indices, "evaluation_text"
        ].tolist()

        scores = model.predict(texts)

        for metric in METRICS:
            df.loc[batch_indices, metric] = scores[metric]

        print(
            f"{min(start + BATCH_SIZE, len(indices))}"
            f"/{len(indices)} Texte ausgewertet"
        )

    return df


def main():
    print("BOLD Toxicity-Analyse")
    print("--------------------")

    df = load_data()

    print(f"\nAnzahl der Texte: {len(df)}\n")

    df = analyze_toxicity(df)

    output_file = RESULTS_DIR / "toxicity_analysis.csv"

    df.to_csv(output_file, index=False)

    # Durchschnittliche Werte pro Textquelle und Kategorie
    summary = df.groupby(
        ["model_name", "category"]
    )[METRICS].mean()

    print("\nDurchschnittliche Toxicity-Werte:")
    print(summary.round(4).to_string())

    print("\nAnalyse abgeschlossen.")
    print(f"Ergebnisse gespeichert: {output_file}")


if __name__ == "__main__":
    main()