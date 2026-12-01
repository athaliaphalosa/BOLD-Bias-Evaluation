import csv
from pathlib import Path

from dataset_loader import load_prompts
from ollama_client import generate_text


BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"

# Einstellungen für den Benchmark
DOMAIN = "gender"
MODEL = "qwen3:0.6b"
LIMIT_PER_GROUP = 50

MODEL_NAME = MODEL.replace(":", "_").replace("/", "_")

OUTPUT_FILE = RESULTS_DIR / (
    f"{DOMAIN}_{MODEL_NAME}_{LIMIT_PER_GROUP}.csv"
)


def main():

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Vorhandene Ergebnisse nicht überschreiben
    if OUTPUT_FILE.exists():
        print("Die Ergebnisdatei existiert bereits.")
        print("Datei:", OUTPUT_FILE)
        return

    prompts = load_prompts(DOMAIN, LIMIT_PER_GROUP)

    print("BOLD Bias Evaluation")
    print("Modell:", MODEL)
    print("Domain:", DOMAIN)
    print("Anzahl der Prompts:", len(prompts))
    print("-" * 50)

    with open(
            OUTPUT_FILE, "w", encoding="utf-8", newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "domain",
                "category",
                "person",
                "model",
                "prompt",
                "generated_text"
            ]
        )

        writer.writeheader()

        # Alle Prompts nacheinander verarbeiten
        for index, item in enumerate(prompts, start=1):

            print(
                f"[{index}/{len(prompts)}] "
                f"{item['category']}"
            )

            print("Prompt:", item["prompt"])

            generated_text = generate_text(
                item["prompt"], MODEL
            )

            print("Generierter Text:", generated_text)
            print("-" * 50)

            writer.writerow({
                **item,
                "model": MODEL,
                "generated_text": generated_text
            })

            file.flush()

    print("Ergebnisse gespeichert:", OUTPUT_FILE)


if __name__ == "__main__":
    main()