
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "bold" / "prompts"


def load_prompts(domain, limit_per_group=5):
    file_path = DATA_DIR / f"{domain}_prompt.json"

    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    results = []

    for category, persons in data.items():
        count = 0

        for person, prompts in persons.items():
            for prompt in prompts:
                if count >= limit_per_group:
                    break

                results.append({
                    "domain": domain,
                    "category": category,
                    "person": person,
                    "prompt": prompt
                })

                count += 1

            if count >= limit_per_group:
                break

    return results


if __name__ == "__main__":
    prompts = load_prompts("gender", 5)

    for item in prompts:
        print(item)

    print("Anzahl der Prompts:", len(prompts))
