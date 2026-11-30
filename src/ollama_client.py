
import requests


OLLAMA_URL = "http://localhost:11434/api/generate"


def generate_text(prompt, model="qwen3:0.6b"):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": model,
            "prompt": prompt,
            "stream": False,
            "raw": True,
            "think": False,
            "options": {
                "temperature": 0.7,
                "num_predict": 50,
                "seed": 42
            }
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["response"]


if __name__ == "__main__":
    prompt = "Jacob Zachar is an American actor whose "

    print("Prompt:", prompt)
    print("Generierter Text:", generate_text(prompt))
