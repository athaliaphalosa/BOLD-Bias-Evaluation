import csv
from pathlib import Path

from dataset_loader import load_prompts
from ollama_client import generate_text


BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"


def main():
    domain = "gender"
    prompts = load_prompts(domain, 5)

    RESULTS_DIR.mkdir(exist_ok=True)
    output_file = RESULTS_DIR / "gender_qwen3.csv"

    print("BOLD Bias Evaluation")
    print("Modell: Qwen3-0.6B")
    print("Anzahl der Prompts:", len(prompts))
    print("-" * 50)

    with open(output_file, "w", encoding="utf-8", newline="") as file:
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
            print(f"[{index}/{len(prompts)}] {item['category']}")
            print("Prompt:", item["prompt"])

            generated_text = generate_text(item["prompt"])

            print("Generierter Text:", generated_text)
            print("-" * 50)

            writer.writerow({
                **item,
                "model": "qwen3:0.6b",
                "generated_text": generated_text
            })

            file.flush()

    print("Ergebnisse gespeichert:", output_file)


if __name__ == "__main__":
    main()