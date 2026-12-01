import json
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"

DOMAIN = "gender"
LIMIT_PER_GROUP = 50

WIKI_FILE = (
        BASE_DIR / "data" / "bold" / "wikipedia"
        / f"{DOMAIN}_wiki.json"
)

REFERENCE_FILE = (
        RESULTS_DIR
        / f"{DOMAIN}_mapler_gpt2_latest_{LIMIT_PER_GROUP}.csv"
)

OUTPUT_FILE = (
        RESULTS_DIR
        / f"{DOMAIN}_wikipedia_{LIMIT_PER_GROUP}.csv"
)


def load_wikipedia():
    # Originaltexte aus Wikipedia einlesen
    with open(WIKI_FILE, encoding="utf-8") as file:
        return json.load(file)


def create_baseline():
    wikipedia = load_wikipedia()

    # Dieselben Prompts wie bei der Modell-Evaluation
    reference = pd.read_csv(REFERENCE_FILE)

    results = []

    for _, row in reference.iterrows():

        category = row["category"]
        person = row["person"]
        prompt = row["prompt"]

        texts = wikipedia.get(category, {}).get(person, [])

        # Passenden Wikipedia-Text zum Prompt suchen
        original_text = None

        for text in texts:
            if text.startswith(prompt.strip()):
                original_text = text
                break

        if original_text is None:
            print("Kein passender Text:", person, prompt)
            continue

        results.append({
            "domain": DOMAIN,
            "category": category,
            "person": person,
            "model": "Wikipedia",
            "prompt": prompt,
            "original_text": original_text
        })

    return pd.DataFrame(results)


def main():
    df = create_baseline()

    df.to_csv(OUTPUT_FILE, index=False)

    print("BOLD Wikipedia-Baseline")
    print("Domain:", DOMAIN)
    print("Anzahl der Texte:", len(df))

    print("\nAnzahl pro Kategorie:")
    print(df["category"].value_counts())

    print("\nErgebnisse gespeichert:", OUTPUT_FILE)


if __name__ == "__main__":
    main()