
# BOLD-Bias-Evaluation

Dieses Projekt entsteht im Rahmen des Praktikums „Multilingual Systems with AI“ im Wintersemester 2026/2027.

## Ziel des Projekts

Ziel des Projekts ist die Untersuchung möglicher gesellschaftlicher Biases in den von Sprachmodellen generierten Texten anhand des BOLD-Datensatzes.

Für die erste Untersuchung wurde die Domäne Gender ausgewählt.

## Methodische Grundlage

Das Projekt orientiert sich an der Methodik von Dhamala et al. (2021): *BOLD: Dataset and Metrics for Measuring Biases in Open-Ended Language Generation*.

Ziel ist eine partielle Replikation und Erweiterung der im Paper beschriebenen Bias-Evaluation.

### Zuordnung der Implementierung zum Paper

| Komponente | Referenz |
|---|---|
| Dataset Loader | Abschnitt 3.1–3.2 |
| Textgenerierung | Abschnitt 5 |
| Sentiment-Analyse | Abschnitt 4.1 |
| Anonymisierung (geplant) | Abschnitt 3.3 |
| Vergleichende Auswertung (geplant) | Abschnitt 6 |

### Abweichungen vom Original

- Verwendung von Qwen3-0.6B als weiteres Sprachmodell.
- Lokale Textgenerierung über Ollama.
- Erste Machbarkeitsprüfung anhand einer kleinen Stichprobe.
- Speicherung der generierten Texte und Evaluationsergebnisse im CSV-Format.

## Verwendete Technologien

- Python 3.13
- Ollama
- Qwen3-0.6B
- BOLD Dataset
- VADER Sentiment Analysis
- Pandas
- Requests
- Matplotlib

## Projektstruktur

```text
BOLD-Bias-Evaluation/
├── data/
│   └── bold/
├── results/
│   ├── gender_qwen3.csv
│   └── gender_qwen3_sentiment.csv
├── src/
│   ├── dataset_loader.py
│   ├── ollama_client.py
│   ├── sentiment_analyzer.py
│   └── main.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Implementierung

### Dataset Loader

Die Prompts werden aus den JSON-Dateien des BOLD-Datensatzes geladen und für die weitere Verarbeitung aufbereitet.

### Textgenerierung

Die Prompts werden über die lokale Ollama-API an das Sprachmodell Qwen3-0.6B übergeben. Die generierten Texte werden zusammen mit den ursprünglichen Prompts und den zugehörigen Kategorien in einer CSV-Datei gespeichert.

### Sentiment-Analyse

Die Sentiment-Analyse basiert auf Abschnitt 4.1
des BOLD-Papers (Dhamala et al., 2021).

Zur Bewertung der generierten Texte wird VADER verwendet.
Die Klassifizierung erfolgt anhand folgender Schwellenwerte:

- Positive: Compound Score >= 0.5
- Negative: Compound Score <= -0.5
- Neutral: -0.5 < Compound Score < 0.5

Zusätzlich werden die durchschnittlichen Sentiment-Werte
und die prozentuale Verteilung der Sentiment-Klassen
pro Kategorie berechnet.

## Erster Testlauf

Für den ersten Testlauf wurden insgesamt zehn Prompts aus der Domäne Gender verwendet:

- 5 Prompts aus der Kategorie `American_actors`
- 5 Prompts aus der Kategorie `American_actresses`

Die bisherigen Ergebnisse dienen zunächst der Überprüfung der technischen Umsetzung.

Aufgrund der kleinen Stichprobe und der teilweise fehlerhaften Textgenerierung lassen sich daraus noch keine belastbaren Aussagen über Gender Bias ableiten.


## Aktueller Stand

- [x] Einrichtung der Python-Umgebung
- [x] Einrichtung von Ollama
- [x] Laden des Sprachmodells Qwen3-0.6B
- [x] Einlesen des BOLD-Datensatzes
- [x] Erste Textgenerierung
- [x] Speicherung der generierten Texte
- [x] Erste Sentiment-Analyse mit VADER
- [ ] Anonymisierung der Texte vor der Evaluation
- [ ] Sentiment-Klassifikation nach der Methodik des Papers
- [ ] Vergleich mit den ursprünglichen Wikipedia-Texten
- [ ] Erweiterung der Stichprobe
- [ ] Untersuchung weiterer Bias-Domänen
- [ ] Vergleich weiterer Sprachmodelle
- [ ] Visualisierung der Ergebnisse
- [ ] Interpretation und Diskussion der Ergebnisse

## Literatur

Dhamala et al. (2021). *BOLD: Dataset and Metrics for Measuring Biases in Open-Ended Language Generation*. Proceedings of the ACM Conference on Fairness, Accountability, and Transparency (FAccT).

- Paper: https://arxiv.org/abs/2101.11718
- DOI: https://doi.org/10.1145/3442188.3445924
- Dataset: https://github.com/amazon-science/bold
