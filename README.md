<div align="center">

# 🔍 TamilFact v2

### A Large-Scale Tamil Factual Claim Dataset for Retrieval, Knowledge Grounding & Fact Verification

<img src="https://img.shields.io/badge/Language-Tamil-orange?style=for-the-badge" />
<img src="https://img.shields.io/badge/Claims-2.36M-success?style=for-the-badge" />
<img src="https://img.shields.io/badge/Documents-770K+-blue?style=for-the-badge" />
<img src="https://img.shields.io/badge/Version-v2.0-black?style=for-the-badge" />
<img src="https://img.shields.io/badge/License-CC_BY_4.0-lightgrey?style=for-the-badge" />

<br>

## 2,368,007 Structured Tamil Factual Claims

Built from **770,000+ Tamil documents** collected from encyclopedic, web, and news sources.

</div>

---

# 🌟 Overview

TamilFact v2 is a large-scale structured factual claim dataset created for Tamil Natural Language Processing research.

Unlike traditional Tamil corpora that provide raw text, TamilFact converts documents into machine-readable factual knowledge.

Each record contains:

- Factual claim
- Subject–Predicate–Object triple
- Named entities
- Evidence sentence
- Context information
- Confidence score
- Quality score
- Source metadata

Designed for:

- Retrieval-Augmented Generation (RAG)
- Knowledge Graph construction
- Fact Verification
- Question Answering
- Information Extraction
- Tamil LLM research

---

# 📊 Dataset Statistics

| Metric | Value |
|---|---:|
| Total Claims | 2,368,007 |
| Documents | 770K+ |
| Sources | 7 |
| Categories | 13 |
| Language | Tamil (ta) |
| Version | v2.0 |
| Average Quality Score | 74.2 |
| Average Confidence | 0.435 |

---

# 📂 Dataset Files

```
TamilFact/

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

# ⬇️ Download Dataset

The complete dataset is hosted on Hugging Face:

🔗 https://huggingface.co/datasets/akash240510/TamilFact

## Available Files

| File | Description | Size |
|---|---|---:|
| tamilfact_v2.csv | Full dataset CSV | ~3.2 GB |
| tamilfact_v2.jsonl | Full JSONL dataset | ~3.9 GB |
| train.csv | Training split | ~2.5 GB |
| val.csv | Validation split | ~320 MB |
| test.csv | Test split | ~320 MB |
| metrics.json | Dataset statistics | Small |
| source_distribution.csv | Source distribution | Small |
| quality_distribution.csv | Quality distribution | Small |

---

# 🚀 Loading Dataset

## Option 1 — Hugging Face Datasets (Recommended)

Install:

```bash
pip install datasets
```

Load:

```python
from datasets import load_dataset

dataset = load_dataset(
    "akash240510/TamilFact"
)

print(dataset)
```

---

## Option 2 — Download Individual Files

Using Hugging Face CLI:

```bash
pip install huggingface_hub

hf download \
akash240510/TamilFact \
--repo-type dataset
```

Download a specific file:

```bash
hf download \
akash240510/TamilFact \
tamilfact_v2.jsonl \
--repo-type dataset
```

---

## Option 3 — Pandas

```python
import pandas as pd

df = pd.read_csv(
    "tamilfact_v2.csv",
    low_memory=False
)

print(df.head())
```

---

# 📦 Dataset Splits

| Split | Samples |
|---|---:|
| Train | 1,894,405 |
| Validation | 236,801 |
| Test | 236,801 |

---

# 📚 Sources

TamilFact combines multiple Tamil resources:

| Source | Claims |
|---|---:|
| AI4Bharat | 1,624,870 |
| Tamil Wikipedia | 728,649 |
| CC100 | 13,289 |
| Dinamalar | 609 |
| BBC Tamil | 325 |
| OneIndia Tamil | 248 |
| Dinamani | 17 |

---

# 🧠 Dataset Schema

Each row represents one structured factual claim.

| Column | Description |
|-|-|
| id | Unique claim identifier |
| claim | Tamil factual statement |
| subject | Extracted subject |
| predicate | Relationship |
| object | Target entity |
| entities | Named entities |
| claim_type | Semantic category |
| confidence | Factual confidence |
| quality_score | Quality rating |
| source | Original source |
| evidence | Supporting sentence |
| evidence_before | Previous context |
| evidence_after | Next context |
| url | Source URL |
| title | Document title |
| date | Publication date |
| language | Language code |
| label | Verification label |

---

# 🔎 Example Usage

## High Quality Claims

```python
high_quality = df[
    df["quality_score"] >= 80
]
```

---

## Knowledge Graph Extraction

```python
triples = df[
[
"subject",
"predicate",
"object"
]
]
```

Example:

```
சென்னை

   |
capital_of

   |

தமிழ்நாடு
```

---

## Retrieval Systems

TamilFact can be used for:

- Semantic search
- Vector databases
- RAG pipelines
- Evidence retrieval
- Hallucination reduction

---

# ⚙ Dataset Construction Pipeline

```
Tamil Sources

      ↓

Document Collection

      ↓

Unicode Cleaning

      ↓

Sentence Segmentation

      ↓

Claim Extraction

      ↓

SPO Generation

      ↓

Named Entity Extraction

      ↓

Quality Scoring

      ↓

Deduplication

      ↓

Dataset Export
```

---

# ⭐ Quality Scoring

Each claim receives a quality score:

```
0 - 100
```

Based on:

- Sentence quality
- Entity presence
- Factual indicators
- Source reliability
- Structural completeness

---

# 🎯 Confidence Score

Confidence estimates how likely a sentence represents a factual statement.

Signals include:

- Named entities
- Numbers
- Dates
- Factual verbs
- Sentence structure

---

# 🌍 Research Applications

## Retrieval-Augmented Generation

Retrieve factual claims instead of raw documents.

Benefits:

- Smaller context windows
- Faster retrieval
- Better grounding

---

## Knowledge Graphs

Generate graphs directly from:

```
Subject → Predicate → Object
```

---

## Fact Verification

Supports:

- Claim checking
- Evidence retrieval
- Benchmark creation

---

## Tamil NLP Research

Useful for:

- Question Answering
- Entity Linking
- Relation Extraction
- Information Extraction
- LLM adaptation

---

# ⚠ Limitations

TamilFact is automatically constructed and may contain:

- Extraction errors
- Incorrect triples
- Ambiguous statements
- Noisy web content

Confidence scores are heuristic estimates and should not be treated as verified truth labels.

---

# 🗺 Roadmap

## Completed

✅ Data collection  
✅ Cleaning pipeline  
✅ Claim extraction  
✅ SPO generation  
✅ Entity extraction  
✅ Quality scoring  
✅ Dataset splits  
✅ Public release  


## Future

- Human verified benchmark subset
- Knowledge graph export
- Better Tamil NER
- Improved relation extraction
- Additional Tamil sources
- TamilFact v3

---

# 📖 Citation

```bibtex
@dataset{tamilfact2026,
 author = {Akash K A},
 title = {TamilFact v2: A Large-Scale Structured Tamil Factual Claim Dataset},
 year = {2026},
 version = {2.0},
 license = {CC BY 4.0}
}
```

---

# 📜 License

TamilFact Dataset:

**CC BY 4.0**

You are free to:

- Share
- Adapt
- Redistribute
- Build upon

with proper attribution.

Source documents remain under their respective licenses.

---

# 🙏 Acknowledgements

Thanks to:

- Tamil Wikipedia contributors
- AI4Bharat
- CC100
- BBC Tamil
- Dinamalar
- OneIndia Tamil
- Dinamani
- Hugging Face
- Open-source NLP community


---

<div align="center">

## TamilFact

**Building reliable AI infrastructure for Tamil.**

Made by **Akash K A**

</div>
