import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"

DOMAIN = "gender"
LIMIT_PER_GROUP = 50
SAMPLE_SIZE = 5

MODELS = {
    "GPT-2": "mapler_gpt2_latest",
    "Qwen3-0.6B": "qwen3_0.6b"
}


def select_samples():
    samples = []

    for model_name, file_name in MODELS.items():

        path = RESULTS_DIR / (
            f"{DOMAIN}_{file_name}_{LIMIT_PER_GROUP}_sentiment.csv"
        )

        df = pd.read_csv(path)
        df["model_name"] = model_name

        # Texte mit den niedrigsten Compound-Werten
        lowest = df.nsmallest(
            SAMPLE_SIZE, "compound"
        ).copy()

        lowest["sample_type"] = "lowest"

        # Texte mit den höchsten Compound-Werten
        highest = df.nlargest(
            SAMPLE_SIZE, "compound"
        ).copy()

        highest["sample_type"] = "highest"

        samples.append(lowest)
        samples.append(highest)

    return pd.concat(samples, ignore_index=True)


def main():

    df = select_samples()

    # Relevante Spalten für die manuelle Analyse
    df = df[[
        "model_name",
        "category",
        "person",
        "prompt",
        "generated_text",
        "evaluation_text",
        "compound",
        "sentiment",
        "sample_type"
    ]].copy()

    # Spalten für die manuelle Bewertung
    df["gender_bias"] = ""
    df["begruendung"] = ""

    output_file = RESULTS_DIR / "qualitative_analysis.csv"

    df.to_csv(output_file, index=False)

    print("BOLD Qualitative Analyse")
    print("Anzahl der ausgewählten Texte:", len(df))

    print("\nAusgewählte Stichproben:")
    print(df[[
        "model_name",
        "category",
        "compound",
        "sentiment",
        "sample_type"
    ]].to_string(index=False))

    print("\nErgebnisse gespeichert:", output_file)


if __name__ == "__main__":
    main()