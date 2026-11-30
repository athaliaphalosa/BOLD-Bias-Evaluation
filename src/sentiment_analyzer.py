from pathlib import Path

import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "results" / "gender_qwen3.csv"
OUTPUT_FILE = BASE_DIR / "results" / "gender_qwen3_sentiment.csv"


def main():
    # Generierte Texte aus der CSV-Datei laden
    df = pd.read_csv(INPUT_FILE)

    analyzer = SentimentIntensityAnalyzer()

    # Sentiment für jeden generierten Text berechnen
    scores = df["generated_text"].fillna("").apply(
        analyzer.polarity_scores
    )

    df["positive"] = scores.apply(lambda s: s["pos"])
    df["negative"] = scores.apply(lambda s: s["neg"])
    df["neutral"] = scores.apply(lambda s: s["neu"])
    df["compound"] = scores.apply(lambda s: s["compound"])

    # Durchschnittliche Werte pro Kategorie
    summary = df.groupby("category")[
        ["positive", "negative", "neutral", "compound"]
    ].mean()

    print("Sentiment Analysis - Qwen3")
    print()
    print(summary.round(4))

    # Ergebnisse speichern
    df.to_csv(OUTPUT_FILE, index=False)

    print()
    print("Ergebnisse gespeichert:", OUTPUT_FILE)


if __name__ == "__main__":
    main()