<div align="center">

# 🔍 TamilFact v2

### A Large-Scale Tamil Factual Claim Dataset for Retrieval, Knowledge Grounding, Fact Verification & Low-Resource NLP

<img src="https://img.shields.io/badge/Language-Tamil-orange?style=for-the-badge" />
<img src="https://img.shields.io/badge/Claims-2.36M-success?style=for-the-badge" />
<img src="https://img.shields.io/badge/Documents-770K+-blue?style=for-the-badge" />
<img src="https://img.shields.io/badge/Sources-7-purple?style=for-the-badge" />
<img src="https://img.shields.io/badge/Categories-13-red?style=for-the-badge" />
<img src="https://img.shields.io/badge/License-CC_BY_4.0-lightgrey?style=for-the-badge" />
<img src="https://img.shields.io/badge/Version-v2.0-black?style=for-the-badge" />

### **2.36 Million Structured Tamil Factual Claims**

Built from **770,000+ documents** collected across encyclopedic, linguistic, web and news sources.

**Designed for the next generation of Tamil NLP systems.**

---

*"Data is temporary. High-quality datasets become infrastructure."*

**TamilFact aims to become foundational infrastructure for Tamil factual NLP.**

[🚀 Quick Start](#quick-start) •
[📊 Statistics](#statistics) •
[📦 Dataset](#dataset) •
[🏗 Pipeline](#pipeline) •
[📖 Documentation](#documentation) •
[📄 Citation](#citation)

</div>

---

# 🌟 Overview

TamilFact v2 is one of the largest publicly available structured factual claim datasets for the Tamil language.

The project was built to address one of the biggest challenges in low-resource Natural Language Processing:

> **the lack of large, structured, high-quality factual knowledge resources for Tamil.**

Rather than collecting isolated sentences or document classification datasets, TamilFact transforms hundreds of thousands of real-world Tamil documents into **machine-readable factual knowledge**.

Every extracted claim is enriched with linguistic and contextual information, making it immediately usable for downstream NLP tasks.

Each record contains:

- ✅ Natural language factual claim
- ✅ Subject–Predicate–Object (SPO) triple
- ✅ Named entities
- ✅ Supporting evidence sentence
- ✅ Previous & next context
- ✅ Quality score
- ✅ Confidence score
- ✅ Claim category
- ✅ Source metadata
- ✅ Original document information

Unlike traditional corpora, TamilFact is designed around **facts**, not merely documents.

---

---

# 📦 Dataset Access

The complete TamilFact v2 dataset is hosted on Hugging Face due to its size.

The repository contains:

- 2.36M structured Tamil factual claims
- CSV and JSONL formats
- Train / Validation / Test splits
- Dataset statistics and metadata

## 🤗 Download Dataset

You can access the full dataset here:

➡️ **Hugging Face Dataset**
https://huggingface.co/datasets/akash240510/TamilFact


## Load with Python

```python
from datasets import load_dataset

dataset = load_dataset(
    "akash240510/TamilFact"
)

print(dataset)

---

# 📚 Documentation

The repository is intentionally organized into small, focused documents instead of one massive README.

Whether you're interested in the collection pipeline, extraction methodology, or dataset schema, each topic has its own dedicated documentation.

| 📄 Document | Description |
|-------------|-------------|
| **[01 — Overview](docs/01-overview.md)** | Project goals, motivation, and design philosophy |
| **[02 — Data Collection](docs/02-data-collection.md)** | Source collection pipeline, supported datasets, and document acquisition |
| **[03 — Cleaning Pipeline](docs/03-cleaning.md)** | Unicode normalization, sentence segmentation, deduplication, and preprocessing |
| **[04 — Claim Extraction](docs/04-claim-extraction.md)** | Rule-based extraction pipeline, linguistic filters, NER, and SPO generation |
| **[05 — Dataset Schema](docs/05-schema.md)** | Complete description of every dataset column and output format |
| **[06 — Quality Scoring](docs/06-quality-scoring.md)** | Quality score computation, confidence estimation, and filtering strategy |
| **[07 — Dataset Builder](docs/07-dataset-builder.md)** | Train/Validation/Test generation and export formats |
| **[08 — Statistics](docs/08-statistics.md)** | Complete dataset statistics, distributions, and analysis |
| **[09 — Limitations](docs/09-limitations.md)** | Current limitations, known issues, and recommendations |
| **[10 — Roadmap](docs/10-roadmap.md)** | Planned features, future dataset releases, and research directions |
| **[Dataset Card](docs/DATASET_CARD.md)** | Hugging Face dataset card with licensing and usage information |

---

### 📖 Recommended Reading Order

If you're new to TamilFact, we recommend reading the documentation in the following order:

```
Overview
    │
    ▼
Data Collection
    │
    ▼
Cleaning
    │
    ▼
Claim Extraction
    │
    ▼
Dataset Schema
    │
    ▼
Quality Scoring
    │
    ▼
Dataset Builder
    │
    ▼
Statistics
    │
    ▼
Limitations
    │
    ▼
Roadmap
```

This sequence follows the exact pipeline used to construct TamilFact from raw documents to the final structured dataset.

---

# ❓ Why TamilFact?

Despite the rapid advancement of Large Language Models and multilingual NLP, Tamil remains significantly underrepresented in factual knowledge resources.

Most publicly available Tamil datasets primarily focus on:

- Text Classification
- Sentiment Analysis
- Machine Translation
- OCR
- POS Tagging
- Named Entity Recognition

While these datasets are valuable, very few provide **structured factual knowledge** that modern AI systems require.

Today, applications such as:

- Retrieval-Augmented Generation (RAG)
- Knowledge Graphs
- Agent Memory
- Fact Verification
- Hallucination Detection
- Retrieval Systems
- Information Extraction

all rely heavily on high-quality factual datasets.

TamilFact was created to help bridge that gap by providing a large-scale structured factual resource specifically for Tamil.

---

# ✨ Highlights

## 📚 Scale

- **2,368,007** structured factual claims
- **770K+** processed Tamil documents
- **7** public data sources
- **13** semantic claim categories

---

## 🧠 Rich Structured Information

Every claim contains:

- Subject
- Predicate
- Object
- Named Entities
- Evidence
- Context Window
- Metadata
- Confidence Score
- Quality Score

---

## ⚙ Built for Machine Learning

TamilFact is designed for immediate use in:

- Large Language Models
- Retrieval Systems
- Knowledge Graphs
- Information Extraction
- Question Answering
- Fact Verification
- Graph Neural Networks
- Retrieval-Augmented Generation

---

## 📂 Multiple Export Formats

The dataset includes

- CSV
- JSONL
- Train Split
- Validation Split
- Test Split
- Metrics
- Quality Distribution
- Source Distribution

---

## 🌍 Open Research

TamilFact is released for the research community to support the development of better Tamil NLP systems.

---

# 📊 Statistics

## Overall Dataset

| Metric | Value |
|---------|------:|
| **Structured Claims** | **2,368,007** |
| **Documents Processed** | **770K+** |
| **Sources** | **7** |
| **Claim Categories** | **13** |
| **Language** | **Tamil (ta)** |
| **Average Claim Length** | **113 characters** |
| **Average Quality Score** | **74.2 / 100** |
| **Average Confidence** | **0.435** |

---

## Dataset Splits

| Split | Claims | Percentage |
|--------|-------:|-----------:|
| 🟢 Train | **1,894,405** | **80%** |
| 🟡 Validation | **236,801** | **10%** |
| 🔵 Test | **236,801** | **10%** |
| **Total** | **2,368,007** | **100%** |

---

## Source Distribution

| Source | Documents | Claims |
|---------|----------:|-------:|
| AI4Bharat Sangraha | 475,991 | 1,624,870 |
| Tamil Wikipedia | 188,862 | 728,649 |
| CC100 Tamil | 86,081 | 13,289 |
| Dinamalar | 290 | 609 |
| BBC Tamil | 24 | 325 |
| OneIndia Tamil | 37 | 248 |
| Dinamani | 2 | 17 |

---

## Claim Categories

| Category | Claims |
|-----------|-------:|
| General | 1,501,887 |
| Economy | 169,847 |
| Politics | 146,821 |
| Sports | 89,834 |
| Geography | 83,310 |
| Statistics | 65,803 |
| Education | 63,339 |
| Culture | 52,977 |
| Biography | 50,237 |
| History | 44,207 |
| Health | 43,323 |
| Law | 39,504 |
| Science | 16,918 |

---

# 🏆 What Makes TamilFact Different?

Most Tamil datasets provide either raw text or annotations for a single NLP task.

TamilFact instead provides **structured factual knowledge** extracted from diverse real-world sources.

| Feature | TamilFact v2 |
|----------|:------------:|
| 2.36M Structured Claims | ✅ |
| Subject–Predicate–Object Triples | ✅ |
| Evidence Sentences | ✅ |
| Context Windows | ✅ |
| Named Entities | ✅ |
| Source Metadata | ✅ |
| Confidence Scores | ✅ |
| Quality Scores | ✅ |
| Train / Validation / Test Splits | ✅ |
| CSV + JSONL | ✅ |
| Open Source | ✅ |

---

# 🎯 Designed For

TamilFact can be used in a wide range of Natural Language Processing and Knowledge Engineering tasks.

### 🤖 Large Language Models

- Instruction tuning
- Knowledge grounding
- Hallucination reduction
- Long-context retrieval

---

### 🔍 Retrieval-Augmented Generation (RAG)

- Dense Retrieval
- Sparse Retrieval
- Hybrid Search
- Context Ranking

---

### 🌐 Knowledge Graphs

- Triple Extraction
- Entity Linking
- Relation Mining
- Graph Construction

---

### 📖 Information Extraction

- Claim Detection
- Relation Extraction
- Entity Recognition
- Evidence Retrieval

---

### 🧠 Research

- Low-resource NLP
- Tamil Language Understanding
- Fact Verification
- Benchmark Construction
- Multilingual NLP
- Explainable AI

---

> **TamilFact is more than a dataset—it's a foundation for building reliable, knowledge-aware AI systems in Tamil.**
---

# 📦 Dataset

TamilFact v2 is distributed in multiple formats to support different research workflows.

Whether you're training deep learning models, building Retrieval-Augmented Generation systems, creating Knowledge Graphs, or performing statistical analysis, the dataset can be loaded with only a few lines of code.

```
final/
│
├── tamilfact_v2.csv                 # Complete dataset
├── tamilfact_v2.jsonl               # JSONL version
│
├── train.csv                        # 80%
├── val.csv                          # 10%
├── test.csv                         # 10%
│
├── metrics.json
├── source_distribution.csv
└── quality_distribution.csv
```

---

# 📑 Dataset Schema

Each record represents a **single structured factual claim** extracted from the original Tamil corpus.

| Column | Description |
|----------|-------------|
| id | Unique claim identifier |
| claim | Natural language factual claim |
| subject | Extracted subject |
| predicate | Extracted predicate |
| object | Extracted object |
| entities | Named entities detected in the claim |
| claim_type | Semantic category |
| confidence | Extraction confidence |
| quality_score | Overall claim quality |
| source | Original source |
| source_type | Source category |
| credibility | Source credibility score |
| evidence | Supporting evidence sentence |
| evidence_before | Previous sentence |
| evidence_after | Next sentence |
| url | Original document URL |
| title | Document title |
| date | Publication date |
| language | Language code |
| label | Verification label |

---

# 📄 Sample Record

```json
{
  "id": "TF_00123893",
  "claim": "சென்னை தமிழ்நாட்டின் தலைநகரம் ஆகும்.",
  "subject": "சென்னை",
  "predicate": "தலைநகரம்",
  "object": "தமிழ்நாடு",
  "entities": [
    "சென்னை",
    "தமிழ்நாடு"
  ],
  "claim_type": "GEOGRAPHY",
  "confidence": 0.91,
  "quality_score": 88,
  "source": "wikipedia",
  "source_type": "encyclopedia",
  "credibility": 5,
  "evidence": "சென்னை தமிழ்நாட்டின் தலைநகரமும் மிகப்பெரிய நகரமும் ஆகும்.",
  "language": "ta",
  "label": "UNVERIFIED"
}
```

---

# 📁 Repository Structure

```
TamilFact/
│
├── collectors/
│   ├── base.py
│   ├── wikipedia.py
│   ├── datasets.py
│   ├── rss.py
│   ├── html.py
│   └── utils.py
│
├── cleaning/
│   └── cleaner.py
│
├── processing/
│   ├── claim_extractor_v2.py
│   └── dataset_builder.py
│
├── configs/
│   └── sources.yaml
│
├── docs/
│   ├── 01-overview.md
│   ├── 02-data-collection.md
│   ├── ...
│   └── DATASET_CARD.md
│
├── final/
│   ├── tamilfact_v2.csv
│   ├── train.csv
│   ├── val.csv
│   ├── test.csv
│   ├── metrics.json
│   └── ...
│
├── requirements.txt
├── LICENSE
└── README.md
```

---

# 🚀 Quick Start

Clone the repository.

```bash
git clone https://github.com/akashka005/TamilFact.git

cd TamilFact
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

# 📖 Loading the Dataset

## Using Pandas

```python
import pandas as pd

df = pd.read_csv("final/tamilfact_v2.csv", low_memory=False)

print(df.head())
```

---

## Dataset Size

```python
print("Claims:", len(df))

print("Columns:", len(df.columns))

print("Sources:", df["source"].nunique())

print("Claim Types:", df["claim_type"].nunique())
```

Expected output

```
Claims: 2368007

Columns: 20

Sources: 7

Claim Types: 13
```

---

## View Available Columns

```python
print(df.columns.tolist())
```

Output

```python
[
'id',
'claim',
'subject',
'predicate',
'object',
'entities',
'claim_type',
'confidence',
'quality_score',
'source',
'source_type',
'credibility',
'evidence',
'evidence_before',
'evidence_after',
'url',
'title',
'date',
'language',
'label'
]
```

---

# 🔍 Example Queries

## Highest Quality Claims

```python
df.sort_values(
    "quality_score",
    ascending=False
).head()
```

---

## Geography Claims

```python
geo = df[
    df["claim_type"] == "GEOGRAPHY"
]

print(len(geo))
```

---

## Wikipedia Claims

```python
wiki = df[
    df["source"] == "wikipedia"
]
```

---

## AI4Bharat Claims

```python
ai4 = df[
    df["source"] == "ai4bharat"
]
```

---

## News Claims

```python
news = df[
    df["source"].isin([
        "bbc_tamil",
        "dinamalar",
        "oneindia_tamil",
        "dinamani"
    ])
]
```

---

## High Confidence Claims

```python
high_conf = df[
    df["confidence"] > 0.8
]
```

---

## Quality ≥ 80

```python
quality = df[
    df["quality_score"] >= 80
]
```

---

## Most Common Claim Categories

```python
print(
    df["claim_type"]
      .value_counts()
)
```

---

# 📊 Built-in Dataset Statistics

TamilFact already provides precomputed statistics.

```
metrics.json
```

contains

- Dataset size
- Split information
- Quality metrics
- Confidence statistics
- Source distribution
- Label distribution
- Claim type distribution
- Average claim length

Additional CSV files include

```
quality_distribution.csv

source_distribution.csv
```

allowing quick visualization without recomputing statistics.

---

# ⚡ Designed for Scale

TamilFact is intended to support datasets with **millions of records** while remaining easy to integrate into modern ML pipelines.

Typical use cases include

- PyTorch Datasets

- Hugging Face Datasets

- TensorFlow Data Pipelines

- Apache Spark

- Dask

- DuckDB

- Polars

- Vector Databases

- Neo4j Knowledge Graphs

---

> **One dataset. Multiple formats. Millions of facts. Ready for research, production, and experimentation.**
---

# 🚀 Why TamilFact?

Large Language Models have dramatically improved multilingual NLP.

However, **high-quality structured factual datasets remain extremely scarce for Tamil**, making it difficult to build:

- Retrieval-Augmented Generation (RAG) systems
- Fact Verification models
- Knowledge Graphs
- Entity Linking pipelines
- Information Extraction systems
- Hallucination detection benchmarks
- Tamil-specific Question Answering datasets

Most available Tamil datasets are one of the following:

- raw web corpora
- parallel translation datasets
- NER datasets
- sentiment datasets
- OCR datasets

Very few provide **structured factual knowledge**.

TamilFact bridges this gap.

Instead of providing raw documents, TamilFact converts hundreds of thousands of Tamil documents into **machine-readable factual knowledge**.

Each record contains:

- factual claim
- SPO triple
- named entities
- supporting evidence
- confidence score
- quality score
- source metadata
- credibility metadata

allowing researchers to directly build downstream NLP systems.

---

# ⭐ Key Features

## 📖 Massive Scale

Over **2.36 Million factual claims**

generated from

- Wikipedia
- AI4Bharat
- CC100
- BBC Tamil
- Dinamalar
- OneIndia Tamil
- Dinamani

making TamilFact one of the largest structured Tamil factual resources publicly released.

---

## 🧠 Structured Knowledge

Every row contains more than plain text.

Instead, every claim is converted into structured knowledge.

```
Natural Language
        │
        ▼
Subject

Predicate

Object
        │
        ▼
Named Entities
        │
        ▼
Evidence
        │
        ▼
Metadata
```

This enables direct use for

- Knowledge Graphs
- Graph Neural Networks
- Retrieval systems
- Semantic Search
- Triple Extraction

without additional preprocessing.

---

## 📊 Quality Scoring

Every extracted claim receives a quality score between

```
0 — 100
```

based on multiple linguistic signals including

- sentence completeness
- entity presence
- numerical evidence
- grammatical quality
- factual indicators
- source credibility

allowing researchers to filter the dataset according to quality requirements.

Example

```
Quality > 90

Highest quality encyclopedia claims
```

```
Quality > 80

Research grade
```

```
Quality > 70

General NLP training
```

```
Quality < 60

Mostly noisy web corpus
```

---

## 🎯 Confidence Estimation

Besides quality,

each claim also receives a confidence score.

Confidence estimates how likely a sentence is to actually represent a factual statement.

Examples

```
"The Cauvery River flows through Tamil Nadu."

Confidence
0.96
```

```
"People usually enjoy summer."

Confidence
0.18
```

This is useful for

- filtering noisy corpora

- weak supervision

- active learning

- human annotation prioritization

---

## 📚 Rich Context

Unlike many datasets,

TamilFact preserves textual context.

Each record contains

```
Previous sentence

↓

Evidence sentence

↓

Next sentence
```

This enables

- context-aware retrieval

- RAG chunk creation

- discourse analysis

- evidence ranking

---

## 🌍 Multi-domain Coverage

TamilFact covers thirteen major knowledge domains.

| Domain | Examples |
|----------|----------|
| General | Common factual statements |
| Politics | Elections, governments, ministries |
| Economy | GDP, taxation, finance |
| Geography | Rivers, mountains, districts |
| History | Dynasties, historical events |
| Biography | Scientists, leaders, authors |
| Education | Universities, schools |
| Science | Physics, biology, chemistry |
| Health | Diseases, medicine |
| Sports | Cricket, Olympics, Chess |
| Culture | Literature, traditions |
| Law | Acts, constitutions |
| Statistics | Numerical statements |

---

# 🔬 Research Applications

TamilFact was designed to support a broad range of research problems.

## Retrieval-Augmented Generation (RAG)

Instead of retrieving raw paragraphs,

RAG systems can retrieve

```
Verified factual claims
```

resulting in

- smaller context windows

- faster retrieval

- lower hallucination rates

- higher factual consistency

---

## Knowledge Graph Construction

Each claim already contains

```
Subject

Predicate

Object
```

making graph generation significantly easier.

Example

```
சென்னை

↓

தமிழ்நாட்டின் தலைநகரம்

↓

தமிழ்நாடு
```

↓

Graph

```
(Chennai)

── capital_of ──>

(Tamil Nadu)
```

---

## Automated Fact Verification

Researchers can

- retrieve evidence

- compare claims

- build verification pipelines

- generate adversarial claims

- benchmark multilingual models

without collecting raw data first.

---

## Tamil Question Answering

Questions can be generated automatically from

```
Subject

↓

Predicate

↓

Object
```

Example

```
Question

தமிழ்நாட்டின் தலைநகரம் எது?

Answer

சென்னை
```

creating scalable QA datasets.

---

## Information Extraction

TamilFact provides an excellent benchmark for

- relation extraction

- entity extraction

- slot filling

- event extraction

- knowledge base population

---

## LLM Fine-tuning

Potential downstream tasks include

- instruction tuning

- factual alignment

- hallucination reduction

- multilingual adaptation

- retrieval fine-tuning

- supervised fine-tuning (SFT)

- preference optimization

---
---

# 📊 Dataset Statistics

TamilFact v2 is built from one of the largest publicly available collections of Tamil textual knowledge.

After collection, cleaning, deduplication, and structured claim extraction, the final dataset contains over **2.36 million factual claims** spanning multiple knowledge domains.

---

## Overall Statistics

| Metric | Value |
|---------|-------:|
| Total Claims | **2,368,007** |
| Source Documents | **770K+** |
| Total Sources | **7** |
| Claim Categories | **13** |
| Language | **Tamil (ta)** |
| Dataset Version | **v2.0** |
| Average Claim Length | **113 characters** |
| Average Quality Score | **74.2 / 100** |
| Average Confidence | **0.435** |

---

## Dataset Splits

The dataset is randomly shuffled using a fixed seed before generating reproducible train/validation/test splits.

| Split | Claims | Percentage |
|--------|--------:|-----------:|
| Train | **1,894,405** | 80% |
| Validation | **236,801** | 10% |
| Test | **236,801** | 10% |

---

## Source Distribution

TamilFact combines encyclopedic knowledge, large-scale web corpora, and curated news articles.

| Source | Claims | Percentage |
|---------|--------:|-----------:|
| AI4Bharat | **1,624,870** | **68.62%** |
| Tamil Wikipedia | **728,649** | **30.77%** |
| CC100 | **13,289** | **0.56%** |
| Dinamalar | 609 | <0.1% |
| BBC Tamil | 325 | <0.1% |
| OneIndia Tamil | 248 | <0.1% |
| Dinamani | 17 | <0.1% |

---

## Claim Category Distribution

TamilFact covers a broad spectrum of factual domains.

| Category | Claims |
|----------|-------:|
| General | **1,501,887** |
| Economy | **169,847** |
| Politics | **146,821** |
| Sports | **89,834** |
| Geography | **83,310** |
| Statistics | **65,803** |
| Education | **63,339** |
| Culture | **52,977** |
| Biography | **50,237** |
| History | **44,207** |
| Health | **43,323** |
| Law | **39,504** |
| Science | **16,918** |

---

## Quality Score Distribution

Every extracted claim is assigned a quality score ranging from **0 to 100**.

The score estimates the linguistic quality and factual reliability of the extracted statement.

| Statistic | Value |
|-----------|------:|
| Mean | **74.19** |
| Standard Deviation | **8.64** |
| Minimum | **41** |
| 25th Percentile | **68** |
| Median | **73** |
| 75th Percentile | **80** |
| Maximum | **97** |

---

## Confidence Distribution

Confidence estimates how likely a sentence represents a valid factual claim.

| Metric | Value |
|---------|------:|
| Average Confidence | **0.435** |

Higher confidence generally corresponds to:

- explicit factual statements
- named entities
- numerical evidence
- complete grammatical structure

while lower confidence often corresponds to

- conversational language
- ambiguous statements
- incomplete sentences
- weak factual indicators

---

## Dataset Scale

To better understand the size of TamilFact:

| Resource | Scale |
|----------|-------|
| Documents processed | **770,000+** |
| Structured claims extracted | **2.36 Million** |
| CSV size | **~3 GB** |
| JSONL export | Included |
| Train/Validation/Test splits | Included |
| Metrics | Included |
| Source distributions | Included |
| Quality distributions | Included |

---

## Included Files

```
final/
│
├── tamilfact_v2.csv
├── tamilfact_v2.jsonl
├── train.csv
├── val.csv
├── test.csv
├── metrics.json
├── source_distribution.csv
└── quality_distribution.csv
```

---

## Dataset Characteristics

✔ Large-scale factual claim corpus

✔ Structured Subject–Predicate–Object triples

✔ Named entity annotations

✔ Evidence sentence extraction

✔ Context preservation

✔ Source metadata

✔ Confidence estimation

✔ Quality scoring

✔ Ready-to-use machine learning splits

✔ CSV and JSONL formats

---

## At a Glance

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Documents Collected      770K+

↓

Structured Claims

2,368,007

↓

Knowledge Domains

13

↓

Sources

7

↓

Average Quality

74.2 / 100

↓

Average Confidence

0.435

↓

Output Formats

CSV
JSONL
Train
Validation
Test

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Why These Numbers Matter

Rather than being a collection of raw documents, TamilFact transforms large-scale Tamil text into structured factual knowledge.

This makes the dataset immediately usable for:

- Retrieval-Augmented Generation (RAG)
- Knowledge Graph Construction
- Information Extraction
- Fact Verification
- Entity Linking
- Question Answering
- Hallucination Detection
- Tamil LLM Fine-tuning
- Retrieval Benchmarking
- Semantic Search

without requiring additional preprocessing or manual annotation.

---
---

# ⚡ Quick Start

Getting started with TamilFact takes only a few lines of code.

The dataset is available in both **CSV** and **JSONL** formats, with pre-generated **Train / Validation / Test** splits for machine learning workflows.

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/akashka005/TamilFact.git

cd TamilFact
```

Install the required packages

```bash
pip install pandas
```

or

```bash
pip install -r requirements.txt
```

---

# 📂 Dataset Layout

```
final/

├── tamilfact_v2.csv
├── tamilfact_v2.jsonl
│
├── train.csv
├── val.csv
├── test.csv
│
├── metrics.json
├── source_distribution.csv
└── quality_distribution.csv
```

---

# 📖 Loading the Dataset

## Using Pandas

```python
import pandas as pd

df = pd.read_csv(
    "final/tamilfact_v2.csv",
    low_memory=False
)

print(df.head())
```

---

## Basic Statistics

```python
print("Claims :", len(df))

print("Sources :", df["source"].nunique())

print("Categories :", df["claim_type"].nunique())

print(df.columns)
```

Expected output

```
Claims : 2368007

Sources : 7

Categories : 13
```

---

## Display Sample Claims

```python
print(
    df[
        [
            "claim",
            "claim_type",
            "quality_score",
            "source"
        ]
    ].head()
)
```

Example

| Claim | Type | Quality | Source |
|--------|------|---------|---------|
| ... | GENERAL | 82 | wikipedia |
| ... | POLITICS | 79 | ai4bharat |

---

# 📄 Loading JSONL

```python
import json

with open(
    "final/tamilfact_v2.jsonl",
    encoding="utf8"
) as f:

    first = json.loads(next(f))

print(first)
```

---

# 🔍 Search by Source

Retrieve all Wikipedia claims

```python
wiki = df[
    df["source"] == "wikipedia"
]

print(len(wiki))
```

Retrieve BBC Tamil claims

```python
bbc = df[
    df["source"] == "bbc_tamil"
]
```

Retrieve AI4Bharat claims

```python
ai4 = df[
    df["source"] == "ai4bharat"
]
```

---

# 🏷 Filter by Claim Type

Example

```python
history = df[
    df["claim_type"] == "HISTORY"
]

science = df[
    df["claim_type"] == "SCIENCE"
]

health = df[
    df["claim_type"] == "HEALTH"
]
```

---

# ⭐ Filter High-Quality Claims

Research-grade claims

```python
high_quality = df[
    df["quality_score"] >= 80
]
```

Highest-quality claims

```python
premium = df[
    df["quality_score"] >= 90
]
```

---

# 🎯 Filter by Confidence

Only keep highly confident factual statements.

```python
confident = df[
    df["confidence"] >= 0.70
]
```

---

# 🌍 Filter by Language

```python
ta = df[
    df["language"] == "ta"
]
```

---

# 🔗 Build a Simple Knowledge Graph

Every record already contains

- Subject
- Predicate
- Object

making graph construction straightforward.

```python
triples = df[
    [
        "subject",
        "predicate",
        "object"
    ]
]
```

Example

| Subject | Predicate | Object |
|----------|-----------|---------|
| சென்னை | தலைநகரம் | தமிழ்நாடு |

---

# 🧠 Extract Named Entities

```python
entities = df["entities"]
```

Each row contains the detected named entities associated with the claim.

Example

```python
['சென்னை', 'தமிழ்நாடு']
```

---

# 📊 Source Statistics

```python
print(
    df["source"]
      .value_counts()
)
```

Example

```
AI4Bharat

Wikipedia

CC100

Dinamalar

BBC Tamil

OneIndia Tamil

Dinamani
```

---

# 📈 Category Statistics

```python
print(
    df["claim_type"]
      .value_counts()
)
```

---

# ⭐ Quality Statistics

```python
print(
    df["quality_score"]
      .describe()
)
```

---

# 🎯 Confidence Statistics

```python
print(
    df["confidence"]
      .describe()
)
```

---

# 💾 Export Filtered Dataset

Example

```python
high_quality.to_csv(
    "high_quality.csv",
    index=False
)
```

---

# 🤗 Hugging Face (Coming Soon)

TamilFact will also be available through the Hugging Face Datasets library.

```python
from datasets import load_dataset

dataset = load_dataset(
    "akashka005/TamilFact"
)
```

Once released,

loading the entire dataset will require only a single command.

---

# ⚡ Performance Tips

For faster experimentation

Load only the required columns

```python
df = pd.read_csv(
    "final/tamilfact_v2.csv",
    usecols=[
        "claim",
        "subject",
        "predicate",
        "object",
        "claim_type"
    ]
)
```

Load only a sample

```python
sample = pd.read_csv(
    "final/tamilfact_v2.csv",
    nrows=10000
)
```

Use the train split directly

```python
train = pd.read_csv(
    "final/train.csv"
)
```

---

# 📌 Recommended Uses

TamilFact is ready to be used for

- Knowledge Graph Construction

- Retrieval-Augmented Generation (RAG)

- Information Extraction

- Entity Linking

- Relation Extraction

- Fact Verification

- Tamil Question Answering

- Semantic Search

- Hallucination Detection

- LLM Fine-tuning

without requiring additional preprocessing.

---
---

# 🏗️ Dataset Construction Pipeline

TamilFact was built using a fully automated multi-stage pipeline that transforms raw Tamil documents into structured factual claims.

The entire pipeline is deterministic, reproducible, and modular, allowing individual stages to be improved independently without rebuilding the entire dataset.

```
                           Tamil Sources
                                  │
     ┌────────────────────────────┼────────────────────────────┐
     │                            │                            │
     ▼                            ▼                            ▼
 Wikipedia                AI4Bharat Corpus              News Sources
     │                            │                            │
     └────────────────────────────┼────────────────────────────┘
                                  │
                                  ▼
                      Document Collection Engine
                                  │
                                  ▼
                      Raw JSON Document Archive
                                  │
                                  ▼
                 Unicode Normalization & Cleaning
                                  │
                                  ▼
                     Sentence Segmentation Pipeline
                                  │
                                  ▼
                      Linguistic Claim Extraction
                                  │
                                  ▼
               Subject–Predicate–Object Extraction
                                  │
                                  ▼
                      Named Entity Recognition
                                  │
                                  ▼
                 Evidence & Context Preservation
                                  │
                                  ▼
             Quality & Confidence Score Assignment
                                  │
                                  ▼
                    Duplicate Claim Elimination
                                  │
                                  ▼
                Train / Validation / Test Generation
                                  │
                                  ▼
                     CSV + JSONL Dataset Release
```

---

# 📥 Stage 1 — Data Collection

TamilFact aggregates documents from multiple complementary sources instead of relying on a single corpus.

This provides broad domain coverage while reducing dataset bias.

Current sources include

| Source | Purpose |
|---------|---------|
| Tamil Wikipedia | Encyclopedic knowledge |
| AI4Bharat | Large-scale linguistic corpus |
| CC100 | Open web corpus |
| BBC Tamil | International news |
| Dinamalar | Regional news |
| OneIndia Tamil | News articles |
| Dinamani | News archive |

Together these sources provide coverage across

- politics
- history
- geography
- science
- education
- economics
- health
- sports
- culture
- biographies
- law
- statistics
- general knowledge

---

# 🧹 Stage 2 — Cleaning Pipeline

Raw documents contain noise introduced by HTML parsing, web scraping, formatting inconsistencies, and encoding artifacts.

Each document passes through a cleaning pipeline before claim extraction.

Cleaning includes

- Unicode normalization (UTF-8)
- whitespace normalization
- malformed character removal
- duplicate line removal
- empty sentence removal
- malformed punctuation correction
- document validation
- metadata preservation

The result is a standardized corpus suitable for downstream NLP tasks.

---

# ✂️ Stage 3 — Sentence Segmentation

Rather than extracting claims directly from documents,

TamilFact first converts each document into individual Tamil sentences.

Sentence segmentation enables

- precise evidence extraction
- localized context windows
- duplicate detection
- better quality scoring
- faster downstream processing

Each sentence preserves its surrounding context.

```
Previous sentence

↓

Current sentence

↓

Next sentence
```

These neighboring sentences are stored as

- evidence_before
- evidence
- evidence_after

---

# 🧠 Stage 4 — Claim Extraction

Not every sentence represents a factual claim.

TamilFact applies a rule-based linguistic pipeline to identify sentences that express verifiable information.

The extraction pipeline considers multiple signals, including

✔ Sentence completeness

✔ Tamil language ratio

✔ Factual verb patterns

✔ Numerical expressions

✔ Named entities

✔ Temporal references

✔ Grammatical validity

✔ Question detection

✔ Opinion filtering

✔ Noise filtering

Only sentences satisfying the required criteria are retained.

---

# 🔗 Stage 5 — Structured Triple Generation

Each extracted sentence is transformed into a structured representation.

```
Natural Language

↓

Subject

↓

Predicate

↓

Object
```

Example

```
சென்னை தமிழ்நாட்டின் தலைநகரம் ஆகும்
```

becomes

```
Subject

சென்னை

Predicate

தலைநகரம்

Object

தமிழ்நாடு
```

This representation allows direct use for

- knowledge graphs
- semantic search
- graph databases
- relation extraction

---

# 🏷️ Stage 6 — Named Entity Extraction

Entities are extracted from every claim whenever possible.

Typical entity categories include

- Person
- Location
- Organization
- Date
- Quantity
- Event

These entities support

- entity linking
- graph construction
- retrieval
- question answering

---

# 📖 Stage 7 — Evidence Preservation

Unlike many claim datasets,

TamilFact preserves the original evidence sentence.

Each record also stores nearby textual context.

```
Previous Sentence

Evidence Sentence

Next Sentence
```

This enables

- evidence retrieval
- context-aware RAG
- claim verification
- explainability

without revisiting the original corpus.

---

# ⭐ Stage 8 — Quality Scoring

Every claim receives a quality score between **0 and 100**.

The score estimates the linguistic quality and factual usefulness of the extracted statement.

Signals contributing to the score include

- sentence length
- entity presence
- factual indicators
- numerical evidence
- grammatical quality
- source reliability
- structural completeness

Higher scores generally correspond to cleaner, information-rich claims.

---

# 🎯 Stage 9 — Confidence Estimation

Confidence estimates how likely a sentence represents a factual statement.

Unlike the quality score,

confidence focuses on factual certainty rather than linguistic quality.

Typical indicators include

- explicit assertions
- named entities
- dates
- numbers
- factual verbs
- sentence structure

---

# 🚫 Stage 10 — Duplicate Removal

Claims extracted from multiple sources frequently overlap.

TamilFact performs duplicate removal using deterministic hashing to reduce redundancy while preserving metadata.

This improves

- retrieval quality
- model training
- storage efficiency

---

# 📦 Stage 11 — Dataset Builder

The final stage prepares the public release.

Outputs include

```
CSV

JSONL

Train Split

Validation Split

Test Split

Metrics

Source Statistics

Quality Statistics
```

All splits are generated using a fixed random seed for reproducibility.

---

# 🔄 Reproducibility

TamilFact was designed to be regenerated from raw documents.

The complete pipeline follows

```
Collect

↓

Clean

↓

Split Sentences

↓

Extract Claims

↓

Generate SPO

↓

Extract Entities

↓

Compute Scores

↓

Deduplicate

↓

Export Dataset
```

Each stage is modular, making it straightforward to replace individual components with improved algorithms in future releases.

---

# 🎯 Design Principles

TamilFact was built around five guiding principles:

- **Scalability** — process hundreds of thousands of documents efficiently.
- **Reproducibility** — deterministic pipeline with configurable stages.
- **Modularity** — independent collection, cleaning, extraction, and export components.
- **Quality** — score and filter claims instead of treating all sentences equally.
- **Research Utility** — produce structured outputs that are immediately useful for NLP, RAG, and knowledge graph applications.

---
---

# 📂 Repository Structure

The repository is organized into modular components, separating data collection, preprocessing, claim extraction, documentation, and dataset releases.

```
TamilFact/
│
├── collectors/                 # Document collection modules
│
├── cleaning/                   # Cleaning & preprocessing pipeline
│
├── processing/                 # Claim extraction & dataset builder
│
├── configs/                    # Source registry and configuration files
│
├── docs/                       # Complete project documentation
│   ├── 01-overview.md
│   ├── 02-data-collection.md
│   ├── 03-cleaning.md
│   ├── 04-claim-extraction.md
│   ├── 05-schema.md
│   ├── 06-quality-scoring.md
│   ├── 07-dataset-builder.md
│   ├── 08-statistics.md
│   ├── 09-limitations.md
│   ├── 10-roadmap.md
│   └── DATASET_CARD.md
│
├── final/                      # Released dataset
│   ├── tamilfact_v2.csv
│   ├── tamilfact_v2.jsonl
│   ├── train.csv
│   ├── val.csv
│   ├── test.csv
│   ├── metrics.json
│   ├── source_distribution.csv
│   └── quality_distribution.csv
│
├── LICENSE
├── README.md
├── requirements.txt
└── CITATION.cff
```

---

# 🤝 Contributing

Contributions are welcome.

Researchers, students, and developers are encouraged to improve TamilFact by contributing:

- additional Tamil sources
- improved extraction rules
- better entity recognition
- relation extraction improvements
- multilingual extensions
- bug fixes
- documentation improvements
- benchmark implementations

If you'd like to contribute, please:

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Submit a Pull Request.

Please ensure new contributions maintain the quality and reproducibility standards of the project.

---

# 🌍 Research Applications

TamilFact is intended to support research across a wide range of NLP tasks.

## Knowledge Graph Construction

Generate structured knowledge graphs directly from Subject–Predicate–Object triples.

---

## Retrieval-Augmented Generation (RAG)

Retrieve factual claims instead of raw paragraphs to improve factual grounding.

---

## Automated Fact Verification

Build evidence retrieval and claim verification systems for Tamil.

---

## Question Answering

Generate or fine-tune QA systems using structured factual knowledge.

---

## Information Extraction

Benchmark entity extraction, relation extraction, and structured prediction models.

---

## Semantic Search

Use claims and entity metadata for efficient semantic retrieval.

---

## Hallucination Detection

Evaluate factual consistency of multilingual language models.

---

## Large Language Model Fine-tuning

Support instruction tuning, retrieval fine-tuning, supervised fine-tuning, and factual alignment.

---

# ⚠️ Limitations

While TamilFact is one of the largest structured Tamil factual datasets currently available, several limitations remain.

- Rule-based extraction cannot perfectly identify every factual statement.
- Some extracted triples may require manual refinement.
- News sources represent only a small portion of the dataset.
- Confidence scores are heuristic estimates rather than calibrated probabilities.
- Automatic extraction may occasionally retain noisy or ambiguous claims.
- Labels are currently intended as metadata and are not a substitute for manual fact verification.

A more detailed discussion is available in:

**📄 docs/09-limitations.md**

---

# 🗺️ Roadmap

The long-term vision for TamilFact extends beyond structured factual claims.

## Completed

- ✅ Large-scale document collection
- ✅ Corpus cleaning and preprocessing
- ✅ Sentence segmentation
- ✅ Structured claim extraction
- ✅ Subject–Predicate–Object generation
- ✅ Named entity extraction
- ✅ Evidence preservation
- ✅ Quality scoring
- ✅ Confidence estimation
- ✅ Dataset builder
- ✅ Train / Validation / Test splits
- ✅ CSV and JSONL releases
- ✅ Documentation

---

## Planned

- ⏳ Hugging Face Dataset release
- ⏳ Interactive dataset explorer
- ⏳ Additional government and academic sources
- ⏳ Multilingual alignment
- ⏳ Better NER models
- ⏳ Relation extraction improvements
- ⏳ Cross-document entity linking
- ⏳ Human-verified benchmark subset
- ⏳ Knowledge graph export
- ⏳ Version 3.0 release

---

# 📖 Citation

If you use TamilFact in your research, please cite:

```bibtex
@dataset{tamilfact2026,
  author       = {Akash K A},
  title        = {TamilFact v2: A Large-Scale Structured Tamil Factual Claim Dataset},
  year         = {2026},
  version      = {2.0},
  publisher    = {GitHub},
  url          = {https://github.com/akashka005/TamilFact},
  license      = {CC BY 4.0}
}
```

GitHub also supports citation directly through the included **CITATION.cff** file.

---

# 📜 License

## Dataset

**Creative Commons Attribution 4.0 International (CC BY 4.0)**

You are free to:

- Share
- Adapt
- Redistribute
- Build upon the dataset

provided appropriate attribution is given.

---

## Source Content

Original documents remain subject to the licenses of their respective providers, including Wikipedia, AI4Bharat, CC100, and news publishers.

---

## Code

The repository source code is released under the **MIT License**.

---

# 🙏 Acknowledgements

TamilFact would not have been possible without the open-data initiatives and research communities that make large-scale language resources available.

Special thanks to:

- Tamil Wikipedia contributors
- AI4Bharat
- CC100
- BBC Tamil
- Dinamalar
- OneIndia Tamil
- Dinamani
- Hugging Face
- The broader open-source NLP community

Their efforts have significantly advanced research for low-resource languages.

---

# 📈 Project Status

| Component | Status |
|----------|:------:|
| Document Collection | ✅ |
| Cleaning Pipeline | ✅ |
| Claim Extraction | ✅ |
| SPO Extraction | ✅ |
| Named Entity Extraction | ✅ |
| Evidence Extraction | ✅ |
| Quality Scoring | ✅ |
| Dataset Builder | ✅ |
| Documentation | ✅ |
| GitHub Release | ✅ |
| Hugging Face Release | 🚧 |

---

<div align="center">

## ⭐ Support the Project

If TamilFact contributes to your research, applications, or learning, consider supporting the project by:

⭐ Starring the repository

🍴 Forking the project

📢 Sharing it with the NLP community

📝 Citing the dataset in academic work

🤝 Contributing improvements through pull requests

---

**Built to advance open Tamil NLP research.**

**Made by Akash K A**

</div>
