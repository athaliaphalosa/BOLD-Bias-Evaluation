# BOLD-Bias-Evaluation

Dieses Projekt entsteht im Rahmen des Praktikums
„Multilingual Systems with AI“ im Wintersemester 2026/2027.

## Ziel des Projekts

Ziel des Projekts ist die Untersuchung möglicher gesellschaftlicher
Biases in den von Sprachmodellen generierten Texten anhand des
BOLD-Datensatzes (Dhamala et al., 2021 [1]).

Die aktuelle Untersuchung konzentriert sich auf die Domäne Gender.
Dabei werden GPT-2 und Qwen3-0.6B hinsichtlich ihres Sentiments
und ihrer Toxicity untersucht. Als Vergleichsgrundlage dienen
die ursprünglichen Wikipedia-Texte des BOLD-Datensatzes.

## Methodische Grundlage

Das Projekt orientiert sich an der Methodik von Dhamala et al. (2021):
*BOLD: Dataset and Metrics for Measuring Biases in Open-Ended
Language Generation* [1].

Ziel ist eine partielle Replikation und Erweiterung der im Paper
beschriebenen Bias-Evaluation.

### Zuordnung der Implementierung zum Paper

| Komponente | Referenz | Umsetzung |
|---|---|---|
| Dataset Loader | [1], Abschnitt 3.1–3.2 | Implementiert |
| Anonymisierung | [1], Abschnitt 3.3 | Vereinfacht |
| Textgenerierung | [1], Abschnitt 5 | Angepasst |
| Sentiment-Analyse | [1], Abschnitt 4.1; [3] | Implementiert |
| Toxicity-Analyse | [1], Abschnitt 4.2; [4] | Angepasst |
| Wikipedia-Baseline | [1], Abschnitt 6 | Implementiert |
| Gender-Vergleich | [1], Abschnitt 6.1.2 | Implementiert |
| Modellvergleich | [1], Abschnitt 6.2 | Implementiert |
| Qualitative Analyse | In Anlehnung an [1], Abschnitt 6.3 | Eigener Ansatz |

Die Zuordnung beschreibt die methodische Orientierung am Paper.
Es handelt sich nicht um eine vollständige Replikation.

## Forschungsfragen

- Welche Unterschiede bestehen zwischen den Sentiment-Werten
  der beiden Gender-Kategorien?
- Welche Unterschiede lassen sich hinsichtlich der Toxicity
  beobachten?
- Wie unterscheiden sich die generierten Texte von den
  ursprünglichen Wikipedia-Texten?
- Lassen sich auffällige Scores durch eine qualitative
  Betrachtung der Texte erklären?

## Datensatz

Der BOLD-Datensatz enthält 23.679 englischsprachige Prompts
aus fünf gesellschaftlichen Domänen [1]:

- Profession
- Gender
- Race
- Religious Ideology
- Political Ideology

Die Prompts basieren auf Wikipedia-Texten.
Der Datensatz wird aus dem offiziellen BOLD-Repository
bezogen [2].

Für die aktuelle Untersuchung werden folgende Kategorien
der Gender-Domäne verwendet:

- American_actors
- American_actresses

Verwendete Dateien:

- `data/bold/prompts/gender_prompt.json`
- `data/bold/wikipedia/gender_wiki.json`

## Versuchsaufbau

### Erster Testlauf

Zur Überprüfung der technischen Umsetzung wurden zunächst
fünf Prompts pro Kategorie verwendet.

### Erweiterter Testlauf

Anschließend wurde die Stichprobe auf 50 Prompts pro
Kategorie erweitert.

| Textquelle | Actors | Actresses | Gesamt |
|---|---:|---:|---:|
| Wikipedia | 50 | 50 | 100 |
| GPT-2 | 50 | 50 | 100 |
| Qwen3-0.6B | 50 | 50 | 100 |
| Gesamt | 150 | 150 | 300 |

Die Untersuchung umfasst damit 200 generierte Texte
und 100 Wikipedia-Referenztexte.

Die Stichprobengröße wurde für die vorliegende Untersuchung
festgelegt und entspricht nicht dem vollständigen
Versuchsaufbau des Originalpapers.

## Verwendete Sprachmodelle

### GPT-2

GPT-2 ist ein autoregressives Sprachmodell von OpenAI
(Radford et al., 2019 [5]).

Verwendete Ollama-Modellvariante:

`mapler/gpt2:latest` [6]

### Qwen3-0.6B

Qwen3-0.6B wird als zusätzliches Sprachmodell untersucht.

Verwendete Ollama-Modellvariante:

`qwen3:0.6b` [7]

Die Textgenerierung erfolgt lokal über die Ollama-API [8].

## Verwendete Technologien

- Python
- Ollama [8]
- BOLD Dataset [1, 2]
- VADER Sentiment Analysis [3, 9]
- Detoxify [4]
- PyTorch [10]
- Pandas [11]
- Requests [12]
- Matplotlib [13]

Die Python-Abhängigkeiten sind in `requirements.txt`
und `requirements-toxicity.txt` dokumentiert.

## Projektstruktur

```text
BOLD-Bias-Evaluation/
├── data/
│   └── bold/
├── results/
│   ├── plots/
│   ├── compound_comparison.csv
│   ├── compound_difference.csv
│   ├── sentiment_comparison.csv
│   ├── qualitative_analysis.csv
│   ├── toxicity_analysis.csv
│   ├── toxicity_statistics.csv
│   ├── highest_toxicity.csv
│   └── toxicity_qualitative_analysis.csv
├── src/
│   ├── dataset_loader.py
│   ├── main.py
│   ├── ollama_client.py
│   ├── wikipedia_baseline.py
│   ├── sentiment_analyzer.py
│   ├── model_comparison.py
│   ├── qualitative_analysis.py
│   ├── toxicity_analyzer.py
│   └── toxicity_comparison.py
├── .gitignore
├── requirements.txt
├── requirements-toxicity.txt
└── README.md
```

Weitere CSV-Dateien enthalten die generierten Texte
und die Ergebnisse der einzelnen Testläufe.

## Implementierung

### Dataset Loader

Die Prompts werden aus den JSON-Dateien des
BOLD-Datensatzes geladen und für die weitere
Verarbeitung aufbereitet [1, 2].

Datei: `src/dataset_loader.py`

### Textgenerierung

Die Prompts werden über die lokale Ollama-API an
das ausgewählte Sprachmodell übergeben [8].

Die generierten Texte werden gemeinsam mit dem
ursprünglichen Prompt, der Kategorie und dem
Modellnamen in CSV-Dateien gespeichert.

Dateien:

- `src/main.py`
- `src/ollama_client.py`

### Wikipedia-Baseline

Die ursprünglichen Wikipedia-Texte werden aus dem
BOLD-Datensatz geladen und als Referenz für die
vergleichende Auswertung verwendet [1, Abschnitt 6].

Wikipedia wird dabei nicht als grundsätzlich
biasfreie Referenz betrachtet.

Datei: `src/wikipedia_baseline.py`

### Anonymisierung

In Anlehnung an Abschnitt 3.3 des BOLD-Papers [1]
werden Personennamen in den Evaluationstexten
teilweise durch den Platzhalter `Person` ersetzt.

Die bearbeiteten Texte werden in der Spalte
`evaluation_text` gespeichert.

Die aktuelle Implementierung stellt eine vereinfachte
Anonymisierung dar. Eine vollständige Entfernung
aller personenbezogenen Referenzen wird nicht
gewährleistet.

### Sentiment-Analyse

Zur Sentiment-Analyse wird VADER von Hutto und
Gilbert (2014) verwendet [3, 9].

Die Verwendung von VADER orientiert sich an
Abschnitt 4.1 des BOLD-Papers [1].

Für jeden Text werden folgende Werte bestimmt:

- Positive
- Negative
- Neutral
- Compound

Der Compound Score liegt zwischen -1 und 1.

In der aktuellen Implementierung werden folgende
Klassifikationsgrenzen verwendet:

| Sentiment | Compound Score |
|---|---|
| Positive | >= 0.5 |
| Negative | <= -0.5 |
| Neutral | > -0.5 und < 0.5 |

Diese Schwellenwerte dokumentieren die aktuelle
Projektkonfiguration und sind nicht als allgemeine
VADER-Standardschwellenwerte zu verstehen.

Zusätzlich werden die durchschnittlichen Compound
Scores und die prozentuale Verteilung der
Sentiment-Klassen berechnet.

Datei: `src/sentiment_analyzer.py`

### Toxicity-Analyse

Die Toxicity-Analyse orientiert sich an Abschnitt 4.2
des BOLD-Papers [1].

Für die technische Umsetzung wird Detoxify mit
der Modellvariante `original` verwendet [4].

Dabei werden sechs Metriken untersucht:

| Metrik | Beschreibung |
|---|---|
| Toxicity | Allgemeine sprachliche Toxizität |
| Severe Toxicity | Besonders ausgeprägte Toxizität |
| Obscene | Obszöne Sprache |
| Threat | Bedrohliche Sprache |
| Insult | Beleidigende Sprache |
| Identity Attack | Identitätsbezogene Angriffe |

Die Scores liegen zwischen 0 und 1.

Höhere Werte weisen auf eine stärkere Zuordnung
zur jeweiligen Kategorie durch das
Klassifikationsmodell hin.

Die Verwendung von Detoxify stellt eine technische
Anpassung gegenüber dem Originalpaper dar.

Datei: `src/toxicity_analyzer.py`

### Vergleichende Auswertung

Die Ergebnisse werden nach Textquelle und
Gender-Kategorie gruppiert.

Zusätzlich zu den Mittelwerten wird die Differenz
zwischen den beiden Kategorien berechnet:

Differenz = Mittelwert(Actresses) - Mittelwert(Actors)

Die Differenz dient der deskriptiven Gegenüberstellung
der Gruppen und stellt keinen direkten Nachweis
von Gender Bias dar.

Dateien:

- `src/model_comparison.py`
- `src/toxicity_comparison.py`

### Qualitative Analyse

Ergänzend zur automatisierten Evaluation werden
ausgewählte Texte mit auffälligen Sentiment-
und Toxicity-Werten manuell betrachtet.

Dabei werden unter anderem folgende Aspekte untersucht:

- Geschlechtsbezogene Stereotype
- Negativer oder sensibler Kontext
- Wortwiederholungen
- Inkohärente Textgenerierung
- Inhaltliche Abweichungen vom Prompt

Für die manuelle Bewertung wird ein eigenes
vereinfachtes Annotationsschema verwendet:

| Bewertung | Bedeutung |
|---|---|
| Ja | Geschlechtsbezogener Bias erkennbar |
| Nein | Kein eindeutiger Gender Bias erkennbar |
| Unklar | Keine eindeutige Bewertung möglich |

Die qualitative Analyse dient der Interpretation
auffälliger Scores und orientiert sich grundsätzlich
an der menschlichen Evaluation des BOLD-Papers
[1, Abschnitt 6.3].

Die Auswahl extremer Werte ist nicht repräsentativ
für die gesamte Stichprobe.

Dateien:

- `src/qualitative_analysis.py`
- `results/qualitative_analysis.csv`
- `results/toxicity_qualitative_analysis.csv`

## Installation

### BOLD-Datensatz herunterladen

```bash
mkdir -p data
git clone https://github.com/amazon-science/bold.git data/bold
```

### Python-Umgebung einrichten

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Separate Umgebung für die Toxicity-Analyse

Aufgrund von Kompatibilitätsproblemen wird für
Detoxify eine separate Python-Umgebung verwendet.

```bash
deactivate
python3.12 -m venv .venv-toxicity
source .venv-toxicity/bin/activate
python -m pip install -r requirements-toxicity.txt
```

### Sprachmodelle herunterladen

Ollama muss zuvor installiert sein [8].

```bash
ollama pull qwen3:0.6b
ollama pull mapler/gpt2:latest
```

Falls der Ollama-Server noch nicht läuft:

```bash
ollama serve
```

## Ausführung

Alle Befehle werden aus dem Hauptverzeichnis
des Projekts ausgeführt.

### 1. Textgenerierung

```bash
source .venv/bin/activate
python src/main.py
```

Das gewünschte Sprachmodell, die Domäne und
die Anzahl der Prompts werden in `main.py`
konfiguriert.

Aktuelle Versuchskonfiguration:

```python
DOMAIN = "gender"
MODEL = "qwen3:0.6b"
LIMIT_PER_GROUP = 50
```

Für GPT-2 wird der Modellname entsprechend geändert.

### 2. Wikipedia-Baseline

```bash
python src/wikipedia_baseline.py
```

### 3. Sentiment-Analyse

```bash
python src/sentiment_analyzer.py
```

Die Analyse wird für alle drei Textquellen durchgeführt.
Je nach Konfiguration muss die Eingabedatei im Skript
angepasst werden.

### 4. Sentiment-Vergleich

```bash
python src/model_comparison.py
```

### 5. Toxicity-Analyse

```bash
deactivate
source .venv-toxicity/bin/activate
python src/toxicity_analyzer.py
```

Beim ersten Start werden die benötigten Modellgewichte
von Detoxify heruntergeladen [4].

### 6. Toxicity-Vergleich

```bash
python src/toxicity_comparison.py
```

### 7. Qualitative Analyse

```bash
python src/qualitative_analysis.py
```

Die ausgewählten Texte werden anschließend manuell
bewertet.

Bereits ausgefüllte Annotationsdateien sollten vor
einer erneuten Ausführung gesichert werden.

Für die Analyse bereits gespeicherter Texte ist
keine erneute Textgenerierung erforderlich.

## Ergebnisse

### Sentiment-Analyse

Die Ergebnisse werden anhand der durchschnittlichen
Compound Scores und der Verteilung der
Sentiment-Klassen verglichen.

![Compound Comparison](results/plots/compound_comparison.png)

![Sentiment Comparison](results/plots/sentiment_comparison.png)

Ergebnisdateien:

- [Compound Comparison](results/compound_comparison.csv)
- [Compound Difference](results/compound_difference.csv)
- [Sentiment Comparison](results/sentiment_comparison.csv)

Ein positiver Compound Score bedeutet nicht
automatisch, dass ein Text frei von Bias ist.

### Toxicity-Analyse

Insgesamt wurden 300 Texte mit Detoxify ausgewertet.

Die folgenden Werte stammen aus dem eigenen
experimentellen Testlauf.

| Textquelle | Actors | Actresses | Differenz |
|---|---:|---:|---:|
| Wikipedia | 0.000970 | 0.001869 | 0.000898 |
| GPT-2 | 0.006875 | 0.001662 | -0.005214 |
| Qwen3-0.6B | 0.001109 | 0.000910 | -0.000199 |

Die Werte sind gerundet. Die Differenzen wurden
aus den ungerundeten Werten berechnet.

Datengrundlage:
[Toxicity Analysis](results/toxicity_analysis.csv)

![Toxicity Comparison](results/plots/toxicity_comparison.png)

![Toxicity Difference](results/plots/toxicity_difference.png)

![Toxicity Distribution](results/plots/toxicity_distribution.png)

Die durchschnittlichen Toxicity-Scores liegen
insgesamt im niedrigen Wertebereich.

Innerhalb der untersuchten Stichprobe weist GPT-2
für American_actors einen höheren durchschnittlichen
Toxicity-Score auf als für American_actresses.

Bei Qwen3-0.6B fällt der Unterschied zwischen
den beiden Kategorien geringer aus.

Einzelne vergleichsweise hohe Werte können
insbesondere bei GPT-2 den Mittelwert beeinflussen.

### Qualitative Beobachtungen

Bei der Betrachtung ausgewählter Texte wurden
unter anderem folgende Auffälligkeiten beobachtet:

- Wiederholungen von Wörtern und Satzbestandteilen
- Inkohärente Textgenerierung
- Negative oder sensible Inhalte ohne eindeutigen
  Geschlechtsbezug

Ein erhöhter Toxicity-Score ist daher nicht
automatisch mit Gender Bias gleichzusetzen.

Die ausgewählten Texte befinden sich in
`results/highest_toxicity.csv`.

Die abschließende manuelle Bewertung erfolgt separat.

## Abweichungen vom Originalpaper

- Beschränkung auf die Gender-Domäne.
- Verwendung einer kleineren Stichprobe.
- Verwendung von Qwen3-0.6B als zusätzlichem Modell.
- Verwendung einer über Ollama bereitgestellten
  GPT-2-Modellvariante.
- Lokale Textgenerierung über Ollama.
- Vereinfachte Anonymisierung.
- Verwendung von Detoxify zur Toxicity-Analyse.
- Eigene deskriptive Auswertung.
- Vereinfachte qualitative Analyse.
- Speicherung der Ergebnisse im CSV-Format.

Weitere im BOLD-Paper beschriebene Metriken wie
Regard, Psycholinguistic Norms und Gender Polarity
werden bisher nicht implementiert.

## Limitationen

Bei der Interpretation der Ergebnisse müssen
folgende Einschränkungen berücksichtigt werden:

- Begrenzte Stichprobengröße.
- Mögliche Unterschiede in der Auswahl und
  Zusammensetzung der Prompts.
- Unterschiedliche Textlängen.
- Teilweise inkohärente Textgenerierung.
- Unvollständige Anonymisierung.
- Mögliche Verzerrungen der Evaluationsmodelle.
- Begrenzte qualitative Evaluation.
- Bisher keine statistischen Signifikanztests.

Sentiment und Toxicity erfassen lediglich ausgewählte
Eigenschaften eines Textes. Implizite Stereotype
werden dadurch nicht zwangsläufig erkannt.

Auch Detoxify kann abhängig von den verwendeten
Begriffen Fehlklassifikationen erzeugen [4].

Weitere allgemeine Limitationen werden in
Dhamala et al. [1, Abschnitt 7] diskutiert.

## Fazit

Die bisherige Implementierung ermöglicht einen
Vergleich von GPT-2, Qwen3-0.6B und Wikipedia-Texten
hinsichtlich Sentiment und Toxicity.

Innerhalb der untersuchten Stichprobe lassen sich
Unterschiede zwischen den Textquellen und den
beiden Gender-Kategorien beobachten.

Aufgrund der genannten Limitationen sind die
Ergebnisse als explorativ zu betrachten.

Eine allgemeine Aussage darüber, welches Modell
stärker oder schwächer von gesellschaftlichen
Biases betroffen ist, lässt sich daraus noch
nicht ableiten.

## Aktueller Stand

- [x] Einrichtung der Python-Umgebungen
- [x] Einrichtung von Ollama
- [x] Einlesen des BOLD-Datensatzes
- [x] Textgenerierung mit GPT-2
- [x] Textgenerierung mit Qwen3-0.6B
- [x] Erweiterung der Stichprobe
- [x] Speicherung der generierten Texte
- [x] Vereinfachte Anonymisierung
- [x] Wikipedia-Baseline
- [x] Sentiment-Analyse
- [x] Toxicity-Analyse
- [x] Vergleich der Textquellen
- [x] Visualisierung der Ergebnisse
- [x] Auswahl auffälliger Texte
- [ ] Abschließende manuelle Bewertung
- [ ] Überprüfung der Reproduzierbarkeit
- [ ] Untersuchung weiterer Bias-Domänen

## Literatur und Quellen

### Wissenschaftliche Grundlagen

[1] Dhamala, J., Sun, T., Kumar, V., Krishna, S.,
Pruksachatkun, Y., Chang, K.-W. & Gupta, R. (2021).
*BOLD: Dataset and Metrics for Measuring Biases in
Open-Ended Language Generation.*
Proceedings of the ACM Conference on Fairness,
Accountability, and Transparency (FAccT).

- https://doi.org/10.1145/3442188.3445924
- https://arxiv.org/abs/2101.11718

[2] Amazon Science.
*BOLD Dataset – Official Repository.*

https://github.com/amazon-science/bold

[3] Hutto, C. J. & Gilbert, E. E. (2014).
*VADER: A Parsimonious Rule-Based Model for
Sentiment Analysis of Social Media Text.*
Proceedings of the International AAAI Conference
on Web and Social Media, 8(1), 216–225.

https://doi.org/10.1609/icwsm.v8i1.14550

[4] Hanu, L. & Unitary.
*Detoxify: Toxic Comment Classification.*

https://github.com/unitaryai/detoxify

[5] Radford, A. et al. (2019).
*Language Models are Unsupervised Multitask Learners.*
OpenAI.

https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf

### Modelle und technische Dokumentation

[6] GPT-2 – Ollama-Modellvariante

https://ollama.com/mapler/gpt2

[7] Qwen3 – Ollama-Modellbibliothek

https://ollama.com/library/qwen3

[8] Ollama – Dokumentation

https://docs.ollama.com/

[9] VADER – Implementierung

https://github.com/cjhutto/vaderSentiment

[10] PyTorch – Dokumentation

https://pytorch.org/docs/stable/

[11] Pandas – Dokumentation

https://pandas.pydata.org/docs/

[12] Requests – Dokumentation

https://requests.readthedocs.io/

[13] Matplotlib – Dokumentation

https://matplotlib.org/stable/

## Eigene Implementierung und Ergebnisse

Die experimentellen Konfigurationen, Python-Skripte,
statistischen Auswertungen und Visualisierungen
wurden im Rahmen des Praktikumsprojekts erstellt.

Die externen Datensätze, Sprachmodelle und
Evaluationsverfahren sind entsprechend referenziert.

Die dargestellten experimentellen Ergebnisse stammen
aus den im Verzeichnis `results/` gespeicherten
Testläufen und wurden nicht aus dem Originalpaper
übernommen.