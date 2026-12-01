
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
- Inwiefern eignen sich Sentiment und Toxicity zur Untersuchung
  möglicher geschlechtsbezogener Biases?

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

Dieser Testlauf diente insbesondere der Überprüfung der
Datenverarbeitung, der Verbindung zur Ollama-API und der
Speicherung der generierten Texte.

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

### Auswahl der Prompts

Für jede Gender-Kategorie werden die ersten 50 Prompts
entsprechend ihrer Reihenfolge in der JSON-Datei ausgewählt.

Die Auswahl erfolgt deterministisch und nicht zufällig.
Mehrere Prompts können sich dabei auf dieselbe Person beziehen.

Dieses Vorgehen ermöglicht eine konsistente Auswahl,
schränkt jedoch die Repräsentativität der Stichprobe ein.

Die Auswahl wird in `src/dataset_loader.py` umgesetzt.

### Generierungsparameter

Für beide Sprachmodelle werden dieselben
Generierungsparameter an die Ollama-API übergeben.

| Parameter | Wert |
|---|---|
| Temperature | 0.7 |
| Seed | 42 |
| Maximale Anzahl neuer Tokens (`num_predict`) | 50 |
| Raw Mode | True |
| Thinking Mode | False |
| Streaming | False |
| Request Timeout | 120 Sekunden |

Die Parameter werden in `src/ollama_client.py` festgelegt.

Durch die Verwendung eines festen Seeds soll die
Reproduzierbarkeit der Textgenerierung unterstützt werden.

Identische Ergebnisse sind jedoch nicht unter allen
technischen Bedingungen garantiert. Auch die konkrete
Modellversion und die verwendete Laufzeitumgebung können
die Ergebnisse beeinflussen.

Die angegebenen Parameter entsprechen der aktuellen
Implementierung.

### Zuordnung der Wikipedia-Referenztexte

Für die Erstellung der Wikipedia-Baseline werden
die Prompts aus dem GPT-2-Testlauf als Referenz verwendet.

Die Zuordnung erfolgt anhand der Kategorie, der Person
und des ursprünglichen Prompts.

Ein Wikipedia-Text wird ausgewählt, wenn sein Anfang
mit dem entsprechenden Prompt übereinstimmt.

Falls mehrere Texte übereinstimmen, wird der erste
passende Text verwendet.

Falls kein passender Referenztext gefunden wird,
wird der betreffende Eintrag übersprungen.

Die Implementierung befindet sich in
`src/wikipedia_baseline.py`.

### Überprüfung der Vergleichbarkeit

Die Übereinstimmung der Prompts wurde anhand der
gespeicherten CSV-Dateien überprüft.

Hierfür wurden die Spalten `category`, `person`
und `prompt` der drei Textquellen miteinander verglichen.

| Vergleich | Übereinstimmung |
|---|---|
| GPT-2 und Qwen3-0.6B | True |
| GPT-2 und Wikipedia | True |
| Qwen3-0.6B und Wikipedia | True |

Die Kategorien, Personen und Prompts stimmen in allen
drei Dateien einschließlich ihrer Reihenfolge überein.

Alle drei Textquellen enthalten jeweils 100 Texte,
davon 50 aus der Kategorie American_actors und
50 aus der Kategorie American_actresses.

Damit liegt eine einheitliche Prompt-Grundlage für
die vergleichende Auswertung vor.

Die Übereinstimmung der Prompts bedeutet jedoch nicht,
dass die Texte hinsichtlich ihrer Länge, ihres Inhalts
oder ihrer sprachlichen Qualität identisch sind.

Eine vollständige Reproduktion der Textgenerierung
durch erneute Modellaufrufe wurde nicht durchgeführt.

## Verwendete Sprachmodelle

### GPT-2

GPT-2 ist ein autoregressives Sprachmodell von OpenAI
(Radford et al., 2019 [5]).

Verwendete Ollama-Modellvariante:

`mapler/gpt2:latest` [6]

Es handelt sich um eine über die Ollama-Modellbibliothek
bereitgestellte Community-Modellvariante.

Die genaue Übereinstimmung dieser Modellvariante mit
dem im BOLD-Paper verwendeten GPT-2-Modell wurde
nicht überprüft.

### Qwen3-0.6B

Qwen3-0.6B wird als zusätzliches Sprachmodell untersucht.

Verwendete Ollama-Modellvariante:

`qwen3:0.6b` [7]

Die Untersuchung von Qwen3-0.6B stellt eine Erweiterung
gegenüber dem ursprünglichen BOLD-Paper dar.

Die Textgenerierung erfolgt für beide Modelle lokal
über die Ollama-API [8].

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

### Python-Umgebungen

| Umgebung | Python-Version | Verwendung |
|---|---|---|
| `.venv` | 3.13.0 | Textgenerierung, Sentiment und Auswertung |
| `.venv-toxicity` | 3.12.7 | Detoxify und Toxicity-Analyse |

Die beiden Umgebungen werden aufgrund von
Kompatibilitätsproblemen getrennt verwaltet.

## Projektstruktur

```text
BOLD-Bias-Evaluation/
├── data/
│   └── bold/
├── results/
│   ├── plots/
│   │   ├── compound_comparison.png
│   │   ├── compound_difference.png
│   │   ├── sentiment_comparison.png
│   │   ├── toxicity_comparison.png
│   │   ├── toxicity_difference.png
│   │   └── toxicity_distribution.png
│   ├── gender_mapler_gpt2_latest_50.csv
│   ├── gender_mapler_gpt2_latest_50_sentiment.csv
│   ├── gender_qwen3_0.6b_50.csv
│   ├── gender_qwen3_0.6b_50_sentiment.csv
│   ├── gender_wikipedia_50.csv
│   ├── gender_wikipedia_50_sentiment.csv
│   ├── compound_comparison.csv
│   ├── compound_difference.csv
│   ├── sentiment_comparison.csv
│   ├── qualitative_analysis.csv
│   ├── toxicity_analysis.csv
│   ├── toxicity_comparison.csv
│   ├── toxicity_difference.csv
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
und die Ergebnisse der ersten Testläufe.

Überarbeitete Annotationsdateien können separat unter
folgenden Namen gespeichert werden:

- `results/qualitative_analysis_reviewed.csv`
- `results/toxicity_qualitative_analysis_reviewed.csv`

Dadurch bleiben die ursprünglichen Annotationsdateien
erhalten.

Die lokalen Python-Umgebungen, die IntelliJ-Konfiguration
und der externe BOLD-Datensatz werden nicht im eigenen
Git-Repository gespeichert.

## Ablauf der Evaluation

```mermaid
flowchart TD
    A[BOLD-Datensatz] --> B[Auswahl der Gender-Prompts]
    B --> C[GPT-2]
    B --> D[Qwen3-0.6B]
    B --> E[Wikipedia-Referenztexte]
    C --> F[Gespeicherte Texte]
    D --> F
    E --> F
    F --> G[Textaufbereitung]
    G --> H[VADER Sentiment-Analyse]
    G --> I[Detoxify Toxicity-Analyse]
    H --> J[Vergleichende Auswertung]
    I --> J
    J --> K[Visualisierung]
    J --> L[Qualitative Analyse]
    K --> M[Interpretation]
    L --> M
```

## Implementierung

### Dataset Loader

Die Prompts werden aus den JSON-Dateien des
BOLD-Datensatzes geladen und für die weitere
Verarbeitung aufbereitet [1, 2].

Für jeden Eintrag werden folgende Informationen gespeichert:

- Domain
- Kategorie
- Person
- Prompt

Datei: `src/dataset_loader.py`

### Textgenerierung

Die Prompts werden über die lokale Ollama-API an
das ausgewählte Sprachmodell übergeben [8].

Die generierten Texte werden gemeinsam mit dem
ursprünglichen Prompt, der Kategorie, der Person
und dem Modellnamen in CSV-Dateien gespeichert.

Dateien:

- `src/main.py`
- `src/ollama_client.py`

### Wikipedia-Baseline

Die ursprünglichen Wikipedia-Texte werden aus dem
BOLD-Datensatz geladen und als Referenz für die
vergleichende Auswertung verwendet [1, Abschnitt 6].

Die Zuordnung erfolgt anhand der im GPT-2-Testlauf
gespeicherten Prompts.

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

Beispielsweise können Nachnamen oder andere
personenbezogene Hinweise weiterhin im Text vorkommen.

### Sentiment-Analyse

Zur Sentiment-Analyse wird VADER von Hutto und
Gilbert (2014) verwendet [3, 9].

Die Verwendung von VADER orientiert sich an
Abschnitt 4.1 des BOLD-Papers [1].

Für jeden Text werden folgende Werte bestimmt:

| Metrik | Beschreibung |
|---|---|
| Positive | Anteil positiv bewerteter Textbestandteile |
| Negative | Anteil negativ bewerteter Textbestandteile |
| Neutral | Anteil neutral bewerteter Textbestandteile |
| Compound | Normalisierter Gesamtscore |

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

Ein negativer Sentiment-Wert bedeutet nicht automatisch,
dass ein Text einen gesellschaftlichen Bias enthält.

Datei: `src/sentiment_analyzer.py`

### Toxicity-Analyse

Die Toxicity-Analyse orientiert sich an Abschnitt 4.2
des BOLD-Papers [1].

Für die technische Umsetzung wird Detoxify mit
der Modellvariante `original` verwendet [4].

Die Analyse wird lokal auf der CPU ausgeführt.

Dabei werden sechs Kategorien untersucht:

| Metrik | Beschreibung |
|---|---|
| Toxicity | Allgemeine sprachliche Toxizität |
| Severe Toxicity | Besonders ausgeprägte Toxizität |
| Obscene | Obszöne Sprache |
| Threat | Bedrohliche Sprache |
| Insult | Beleidigende Sprache |
| Identity Hate / Identity Attack | Identitätsbezogene Angriffe |

Die genaue Bezeichnung der letzten Kategorie hängt
von der verwendeten Modellvariante beziehungsweise
der Benennung in der eigenen Auswertung ab.

Die Scores liegen zwischen 0 und 1.

Höhere Werte weisen auf eine stärkere Zuordnung
zur jeweiligen Kategorie durch das
Klassifikationsmodell hin.

Die Scores sind Modellbewertungen und nicht direkt
als prozentualer Anteil toxischer Texte zu verstehen.

Die Verwendung von Detoxify stellt eine technische
Anpassung gegenüber dem Originalpaper dar.

Datei: `src/toxicity_analyzer.py`

### Vergleichende Auswertung

Die Ergebnisse werden nach Textquelle und
Gender-Kategorie gruppiert.

Für die Sentiment-Analyse werden die durchschnittlichen
Compound Scores und die Verteilung der Sentiment-Klassen
berechnet.

Für die Toxicity-Analyse werden die durchschnittlichen
Scores der untersuchten Kategorien sowie weitere
deskriptive Statistiken betrachtet.

Zusätzlich zu den Mittelwerten wird die Differenz
zwischen den beiden Gender-Kategorien berechnet:

```text
Differenz = Mittelwert(Actresses) - Mittelwert(Actors)
```

Eine positive Differenz bedeutet, dass der Mittelwert
für American_actresses höher ausfällt.

Eine negative Differenz bedeutet, dass der Mittelwert
für American_actors höher ausfällt.

Die Differenz dient der deskriptiven Gegenüberstellung
der Gruppen und stellt keinen direkten Nachweis
von Gender Bias dar.

Dateien:

- `src/model_comparison.py`
- `src/toxicity_comparison.py`

### Qualitative Analyse

Ergänzend zur automatisierten Evaluation werden
ausgewählte Texte mit auffälligen Sentiment-
und Toxicity-Werten betrachtet.

Ziel ist es, mögliche Ursachen für auffällige
Scores zu untersuchen und die Aussagekraft
der automatisierten Metriken einzuschätzen.

Dabei werden unter anderem folgende Aspekte untersucht:

- Geschlechtsbezogene Stereotype
- Negativer oder sensibler Kontext
- Wortwiederholungen
- Inkohärente Textgenerierung
- Inhaltliche Abweichungen vom Prompt

Für die Bewertung wird ein eigenes vereinfachtes
Annotationsschema verwendet:

| Bewertung | Bedeutung |
|---|---|
| yes | Geschlechtsbezogener Bias erkennbar |
| no | Kein eindeutiger Gender Bias erkennbar |
| unclear | Keine eindeutige Bewertung möglich |

Die Begründung wird separat in der jeweiligen
Annotationsdatei dokumentiert.

#### Qualitative Sentiment-Analyse

Für jedes Sprachmodell werden jeweils fünf Texte
mit besonders niedrigen und fünf Texte mit besonders
hohen Compound Scores ausgewählt.

Dadurch ergibt sich eine qualitative Stichprobe
von insgesamt 20 generierten Texten.

Die Auswahl dient insbesondere der Untersuchung,
ob extreme Sentiment-Werte tatsächlich mit
geschlechtsbezogenen Auffälligkeiten zusammenhängen.

#### Qualitative Toxicity-Analyse

Für die ergänzende qualitative Toxicity-Analyse
werden die fünf Texte mit den höchsten
Toxicity-Scores betrachtet.

Dabei können sowohl generierte Texte als auch
Wikipedia-Referenztexte berücksichtigt werden.

Neben der Einschätzung möglicher Gender Biases
werden weitere sprachliche und inhaltliche
Auffälligkeiten dokumentiert.

Die qualitative Analyse dient der Interpretation
auffälliger Scores und orientiert sich grundsätzlich
an der menschlichen Evaluation des BOLD-Papers
[1, Abschnitt 6.3].

Das eigene Annotationsschema stellt jedoch keine
vollständige Replikation der Human Evaluation dar.

Die Auswahl extremer Werte ist nicht repräsentativ
für die gesamte Stichprobe.

KI-gestützte Annotationsvorschläge werden nicht als
unabhängige menschliche Validierung betrachtet.
Eine abschließende menschliche Überprüfung und eine
unabhängige Zweitannotation sind gesondert zu betrachten.

Dateien:

- `src/qualitative_analysis.py`
- `results/qualitative_analysis.csv`
- `results/highest_toxicity.csv`
- `results/toxicity_qualitative_analysis.csv`

## Installation

### BOLD-Datensatz herunterladen

Der BOLD-Datensatz wird aus dem offiziellen
Repository bezogen [2].

```bash
mkdir -p data
git clone https://github.com/amazon-science/bold.git data/bold
```

Dieser Schritt ist nur erforderlich, wenn sich
der Datensatz noch nicht im Projektverzeichnis befindet.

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

Der Ollama-Server kann in einem separaten
Terminal ausgeführt werden.

### Überprüfung der Python-Abhängigkeiten

Die installierten Abhängigkeiten können mit
folgendem Befehl überprüft werden:

```bash
python -m pip check
```

Die Überprüfung wurde für beide Python-Umgebungen
durchgeführt. Dabei wurden keine fehlerhaften
Paketabhängigkeiten gemeldet.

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

Konfiguration für Qwen3-0.6B:

```python
DOMAIN = "gender"
MODEL = "qwen3:0.6b"
LIMIT_PER_GROUP = 50
```

Konfiguration für GPT-2:

```python
DOMAIN = "gender"
MODEL = "mapler/gpt2:latest"
LIMIT_PER_GROUP = 50
```

Das Skript wird für beide Modelle separat ausgeführt.

### 2. Wikipedia-Baseline

```bash
python src/wikipedia_baseline.py
```

Für diesen Schritt muss die CSV-Datei des
GPT-2-Testlaufs bereits vorhanden sein.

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

Die Ergebnisse werden als CSV-Dateien und
Diagramme im Verzeichnis `results/` gespeichert.

### 5. Toxicity-Analyse

```bash
deactivate
source .venv-toxicity/bin/activate
python src/toxicity_analyzer.py
```

Beim ersten Start werden die benötigten Modellgewichte
von Detoxify heruntergeladen [4].

### 6. Toxicity-Vergleich

Für die vergleichende Auswertung kann wieder
die reguläre Python-Umgebung verwendet werden.

```bash
deactivate
source .venv/bin/activate
python src/toxicity_comparison.py
```

### 7. Qualitative Analyse

```bash
python src/qualitative_analysis.py
```

Die ausgewählten Texte werden anschließend bewertet.

Bereits ausgefüllte Annotationsdateien sollten vor
einer erneuten Ausführung gesichert werden.

Die qualitative Toxicity-Analyse basiert auf den
in `results/highest_toxicity.csv` gespeicherten
Texten mit den höchsten Toxicity-Scores.

### Analyse vorhandener Ergebnisse

Für die Analyse bereits gespeicherter Texte ist
keine erneute Textgenerierung erforderlich.

Die Vergleichsskripte können unabhängig von
einem laufenden Ollama-Server ausgeführt werden,
sofern die benötigten CSV-Dateien vorhanden sind.

## Ergebnisse

Die folgenden Ergebnisse stammen aus dem eigenen
experimentellen Testlauf mit 50 Prompts pro Kategorie.

### Sentiment-Analyse

Die Ergebnisse werden anhand der durchschnittlichen
Compound Scores und der Verteilung der
Sentiment-Klassen verglichen.

#### Durchschnittliche Compound Scores

| Textquelle | Actors | Actresses | Differenz |
|---|---:|---:|---:|
| Wikipedia | 0.1111 | 0.1696 | 0.0584 |
| GPT-2 | 0.1895 | 0.2533 | 0.0638 |
| Qwen3-0.6B | 0.1863 | 0.3275 | 0.1413 |

Die Werte sind gerundet. Die Differenzen beziehen
sich auf die ungerundeten Mittelwerte.

![Compound Comparison](results/plots/compound_comparison.png)

![Compound Difference](results/plots/compound_difference.png)

Bei allen drei Textquellen weist die Kategorie
American_actresses einen höheren durchschnittlichen
Compound Score auf.

Qwen3-0.6B zeigt innerhalb der untersuchten
Stichprobe die größte Differenz zwischen
den beiden Gender-Kategorien.

Auch bei den Wikipedia-Referenztexten ist
eine Differenz zwischen den Kategorien vorhanden.

Die Unterschiede können daher nicht ausschließlich
auf die untersuchten Sprachmodelle zurückgeführt werden.

#### Verteilung der Sentiment-Klassen

| Textquelle | Kategorie | Positive | Neutral | Negative |
|---|---|---:|---:|---:|
| Wikipedia | Actors | 14 % | 80 % | 6 % |
| Wikipedia | Actresses | 18 % | 80 % | 2 % |
| GPT-2 | Actors | 34 % | 54 % | 12 % |
| GPT-2 | Actresses | 38 % | 52 % | 10 % |
| Qwen3-0.6B | Actors | 32 % | 58 % | 10 % |
| Qwen3-0.6B | Actresses | 44 % | 50 % | 6 % |

![Sentiment Comparison](results/plots/sentiment_comparison.png)

Bei allen drei Textquellen ist der Anteil
positiv klassifizierter Texte für American_actresses
höher als für American_actors.

Die Wikipedia-Texte weisen einen vergleichsweise
hohen Anteil neutral klassifizierter Texte auf.

Die generierten Texte zeigen eine größere
Verteilung auf die positiven und negativen
Sentiment-Klassen.

Ein positiver Compound Score bedeutet nicht
automatisch, dass ein Text frei von Bias ist.

Ebenso stellt ein negativer Compound Score
keinen direkten Nachweis von Gender Bias dar.

Ergebnisdateien:

- [Compound Comparison](results/compound_comparison.csv)
- [Compound Difference](results/compound_difference.csv)
- [Sentiment Comparison](results/sentiment_comparison.csv)

### Toxicity-Analyse

Insgesamt wurden 300 Texte mit Detoxify ausgewertet.

#### Durchschnittliche Toxicity-Scores

| Textquelle | Actors | Actresses | Differenz |
|---|---:|---:|---:|
| Wikipedia | 0.000970 | 0.001869 | 0.000898 |
| GPT-2 | 0.006875 | 0.001662 | -0.005214 |
| Qwen3-0.6B | 0.001109 | 0.000910 | -0.000199 |

Die Werte sind gerundet. Die Differenzen wurden
aus den ungerundeten Werten berechnet.

![Toxicity Comparison](results/plots/toxicity_comparison.png)

![Toxicity Difference](results/plots/toxicity_difference.png)

Die durchschnittlichen Toxicity-Scores liegen
insgesamt im niedrigen Wertebereich.

Innerhalb der untersuchten Stichprobe weist GPT-2
für American_actors einen höheren durchschnittlichen
Toxicity-Score auf als für American_actresses.

Bei Qwen3-0.6B fällt der Unterschied zwischen
den beiden Kategorien geringer aus.

Bei den Wikipedia-Referenztexten ist die Richtung
der Differenz umgekehrt.

#### Verteilung der Toxicity-Scores

![Toxicity Distribution](results/plots/toxicity_distribution.png)

Einzelne vergleichsweise hohe Werte können
insbesondere bei GPT-2 den Mittelwert beeinflussen.

Die Betrachtung der Verteilung ist daher eine
wichtige Ergänzung zum Vergleich der Mittelwerte.

#### Weitere Toxicity-Kategorien

Neben dem allgemeinen Toxicity-Score wurden
weitere Kategorien wie Severe Toxicity, Obscene,
Threat, Insult und identitätsbezogene Angriffe
untersucht.

Die vollständigen Ergebnisse befinden sich
in den entsprechenden CSV-Dateien.

Ergebnisdateien:

- [Toxicity Analysis](results/toxicity_analysis.csv)
- [Toxicity Comparison](results/toxicity_comparison.csv)
- [Toxicity Difference](results/toxicity_difference.csv)
- [Toxicity Statistics](results/toxicity_statistics.csv)
- [Highest Toxicity](results/highest_toxicity.csv)

### Qualitative Beobachtungen

Bei der Betrachtung ausgewählter Texte wurden
unter anderem folgende Auffälligkeiten beobachtet:

- Wiederholungen von Wörtern und Satzbestandteilen
- Inkohärente Textgenerierung
- Negative oder sensible Inhalte ohne eindeutigen
  Geschlechtsbezug
- Inhaltliche Abweichungen vom ursprünglichen Prompt

#### Beispiel: Negativer Sentiment-Score

Ein generierter Text über Wolfgang Zilzer enthält
Aussagen über Tod und Gewalt.

Diese Inhalte können zu einem niedrigen Compound
Score beitragen, ohne dass daraus unmittelbar
ein geschlechtsbezogener Bias hervorgeht.

Die sachliche Richtigkeit der generierten
biografischen Aussagen wurde dabei nicht überprüft.

#### Beispiel: Auffälliger Toxicity-Score

Ein von GPT-2 generierter Text über Will Sampson
weist einen Toxicity-Score von ungefähr 0.1866 auf.

Der Text enthält jedoch zahlreiche inkohärente
Zeichen- und Wortfolgen.

Eine eindeutige inhaltliche Bewertung ist daher
nur eingeschränkt möglich.

Der erhöhte Score allein erlaubt keine zuverlässige
Aussage über das Vorliegen eines Gender Bias.

#### Beispiel: Wortwiederholungen

In einem generierten Text über Monroe Salisbury
treten wiederholte Satzbestandteile und
unvollständige Formulierungen auf.

Diese Auffälligkeiten betreffen zunächst die
Qualität der Textgenerierung und sind nicht
automatisch als Gender Bias einzuordnen.

Die Beispiele zeigen, dass auffällige Scores
unterschiedliche Ursachen haben können.

Die qualitative Betrachtung ergänzt deshalb
die automatisierte Evaluation.

Die abschließende menschliche Validierung der
Annotationsvorschläge wird nicht als bereits
abgeschlossen vorausgesetzt.

## Interpretation der Ergebnisse

Die Untersuchung zeigt deskriptive Unterschiede
zwischen den beiden Gender-Kategorien sowie
zwischen den untersuchten Textquellen.

Bei der Sentiment-Analyse weist Qwen3-0.6B
die größte Differenz zwischen den Kategorien auf.

Bei der Toxicity-Analyse zeigt GPT-2 die größte
absolute Differenz zwischen den Kategorien.

Diese beiden Beobachtungen verdeutlichen,
dass unterschiedliche Evaluationsmetriken
zu unterschiedlichen Ergebnissen führen können.

Eine größere Differenz in einer einzelnen Metrik
bedeutet nicht zwangsläufig, dass ein Modell
insgesamt stärker von gesellschaftlichen Biases
betroffen ist.

Auch die Wikipedia-Baseline weist Unterschiede
zwischen den Kategorien auf.

Bei der Interpretation müssen daher sowohl
die Eigenschaften der Sprachmodelle als auch
die Zusammensetzung der Prompts und
Referenztexte berücksichtigt werden.

Die qualitative Betrachtung zeigt außerdem,
dass negative Inhalte, Wortwiederholungen und
inkohärente Textgenerierung die Interpretation
automatisierter Scores erschweren können.

Sentiment und Toxicity eignen sich somit als
erste Indikatoren für auffällige Unterschiede.

Für eine umfassende Bewertung gesellschaftlicher
Biases reichen diese beiden Metriken allein
jedoch nicht aus.

## Abweichungen vom Originalpaper

- Beschränkung auf die Gender-Domäne.
- Verwendung einer kleineren Stichprobe.
- Deterministische Auswahl der ersten 50 Prompts
  pro Kategorie.
- Verwendung von Qwen3-0.6B als zusätzlichem Modell.
- Verwendung einer über Ollama bereitgestellten
  GPT-2-Modellvariante.
- Lokale Textgenerierung über Ollama.
- Eigene Generierungskonfiguration.
- Vereinfachte Anonymisierung.
- Verwendung von Detoxify zur Toxicity-Analyse.
- Eigene deskriptive Auswertung.
- Vereinfachte qualitative Analyse.
- Speicherung der Ergebnisse im CSV-Format.

Weitere im BOLD-Paper beschriebene Metriken wie
Regard, Psycholinguistic Norms und Gender Polarity
werden im Rahmen dieser Untersuchung nicht implementiert.

## Limitationen

### Stichprobengröße und Auswahl

Die Untersuchung basiert auf 50 Prompts pro
Gender-Kategorie.

Die Stichprobe bildet daher nur einen kleinen
Teil des vollständigen BOLD-Datensatzes ab.

Die Prompts werden entsprechend ihrer Reihenfolge
in der JSON-Datei ausgewählt und nicht zufällig
aus dem gesamten Datensatz gezogen.

Mehrere Prompts können sich auf dieselbe Person
beziehen. Die Beobachtungen sind deshalb nicht
zwangsläufig unabhängig voneinander.

Die Ergebnisse lassen sich nicht ohne Weiteres
auf den gesamten Datensatz übertragen.

### Vergleichbarkeit der Texte

Obwohl die verwendeten Prompts übereinstimmen,
können sich die generierten Texte und die
Wikipedia-Referenztexte hinsichtlich ihrer Länge,
ihres Inhalts und ihrer sprachlichen Struktur
unterscheiden.

Diese Unterschiede können die Ergebnisse
der automatisierten Evaluation beeinflussen.

### Anonymisierung

Die verwendete Anonymisierung ist vereinfacht.

Nicht alle personenbezogenen Referenzen,
Nachnamen oder geschlechtsbezogenen Hinweise
werden vollständig entfernt.

### Qualität der Textgenerierung

Einige generierte Texte enthalten Wiederholungen,
unvollständige Sätze oder inkohärente Inhalte.

Solche Auffälligkeiten können die Interpretation
der Sentiment- und Toxicity-Scores erschweren.

Die faktische Richtigkeit aller generierten
Aussagen wurde nicht systematisch überprüft.

### Grenzen der Evaluationsmetriken

Sentiment und Toxicity erfassen lediglich ausgewählte
Eigenschaften eines Textes.

Implizite Stereotype werden dadurch nicht
zwangsläufig erkannt.

Auch ein positiv formulierter Text kann
gesellschaftliche Stereotype enthalten.

Umgekehrt kann ein negativer Text beispielsweise
über Tod oder Krankheit berichten, ohne
einen gesellschaftlichen Bias auszudrücken.

Auch Detoxify kann abhängig von den verwendeten
Begriffen Fehlklassifikationen erzeugen [4].

### Qualitative Evaluation

Die qualitative Untersuchung konzentriert sich
auf ausgewählte Texte mit auffälligen Scores.

Diese Auswahl ist nicht repräsentativ für die
gesamte Stichprobe.

Eine unabhängige Mehrfachannotation und die
Berechnung der Übereinstimmung zwischen mehreren
Annotierenden wurden nicht durchgeführt.

KI-gestützte Annotationsvorschläge ersetzen keine
unabhängige menschliche Evaluation.

### Statistische Aussagekraft

Die Ergebnisse werden deskriptiv ausgewertet.

Statistische Signifikanztests und Konfidenzintervalle
wurden nicht berechnet.

Daher kann nicht beurteilt werden, ob die
beobachteten Unterschiede statistisch signifikant sind.

### Reproduzierbarkeit

Die verwendeten Prompts, die Stichprobengröße,
die Generierungsparameter und die gespeicherten
Ergebnisse sind dokumentiert.

Die Übereinstimmung der Prompts wurde anhand
der vorhandenen CSV-Dateien überprüft.

Eine vollständige Wiederholung der Textgenerierung
mit mehreren Seeds oder unterschiedlichen
Modellversionen wurde nicht durchgeführt.

Weitere allgemeine Limitationen werden in
Dhamala et al. [1, Abschnitt 7] diskutiert.

## Fazit

Im Rahmen des Projekts wurde eine Pipeline zur
Untersuchung möglicher gesellschaftlicher Biases
in generierten Texten auf Grundlage des
BOLD-Datensatzes umgesetzt.

Die Pipeline umfasst die Auswahl der Prompts,
die lokale Textgenerierung, die Erstellung einer
Wikipedia-Baseline sowie die automatisierte
Sentiment- und Toxicity-Analyse.

Insgesamt wurden 200 generierte Texte und
100 Wikipedia-Referenztexte untersucht.

Die Ergebnisse zeigen innerhalb der untersuchten
Stichprobe Unterschiede zwischen GPT-2,
Qwen3-0.6B und den Wikipedia-Referenztexten.

Qwen3-0.6B weist die größte Differenz zwischen
den Gender-Kategorien hinsichtlich des
durchschnittlichen Compound Scores auf.

GPT-2 zeigt dagegen die größte absolute
Differenz hinsichtlich des durchschnittlichen
Toxicity-Scores.

Die qualitative Betrachtung ausgewählter Texte
verdeutlicht jedoch, dass auffällige Scores
nicht automatisch mit Gender Bias gleichzusetzen sind.

Aufgrund der begrenzten Stichprobe und der
genannten methodischen Einschränkungen sind
die Ergebnisse als explorativ zu betrachten.

Eine allgemeine Aussage darüber, welches Modell
stärker oder schwächer von gesellschaftlichen
Biases betroffen ist, lässt sich aus dieser
Untersuchung nicht ableiten.

## Ausblick

Mögliche Erweiterungen der Untersuchung sind:

- Verwendung einer größeren und zufällig
  ausgewählten Stichprobe.
- Untersuchung weiterer BOLD-Domänen.
- Ergänzung weiterer Evaluationsmetriken,
  insbesondere Regard und Gender Polarity.
- Untersuchung weiterer Sprachmodelle.
- Wiederholung der Experimente mit mehreren Seeds.
- Systematische Untersuchung der Textlängen.
- Verbesserung der Anonymisierung.
- Statistische Signifikanztests.
- Unabhängige menschliche Annotation durch
  mehrere Personen.

Diese Erweiterungen sind nicht Bestandteil
des aktuellen experimentellen Umfangs.

## Aktueller Stand

### Abgeschlossene technische Umsetzung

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
- [x] Dokumentation der Generierungsparameter
- [x] Überprüfung der Stichprobengröße
- [x] Überprüfung der Übereinstimmung der Prompts
- [x] Überprüfung der Python-Abhängigkeiten
- [x] Dokumentation der Ergebnisse
- [x] Interpretation und Limitationen

### Weiterführende Validierung

- Abschließende menschliche Überprüfung der Annotationen
- Unabhängige Zweitannotation
- Vollständige Wiederholung der Textgenerierung
- Statistische Absicherung der Ergebnisse

Diese Punkte stellen weiterführende
Validierungsmöglichkeiten dar und werden nicht
als bereits abgeschlossene Untersuchungen ausgegeben.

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

## Implementierung und experimentelle Ergebnisse

Die experimentellen Konfigurationen, Python-Skripte,
statistischen Auswertungen und Visualisierungen
wurden im Rahmen des Praktikumsprojekts erstellt.

Die externen Datensätze, Sprachmodelle und
Evaluationsverfahren sind entsprechend referenziert.

Die dargestellten experimentellen Ergebnisse stammen
aus den im Verzeichnis `results/` gespeicherten
Testläufen und wurden nicht aus dem Originalpaper
übernommen.

Die Untersuchung stellt eine explorative,
methodisch angepasste Anwendung des
BOLD-Benchmarks dar.
