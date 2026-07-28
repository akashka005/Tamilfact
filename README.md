<div align="center">

<img src="https://img.shields.io/badge/Tamil-தமிழ்-orange?style=for-the-badge&logoColor=white" />
<img src="https://img.shields.io/badge/Dataset-Fact--Checking-blue?style=for-the-badge" />
<img src="https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey?style=for-the-badge" />
<img src="https://img.shields.io/badge/Corpus-771k%20docs-green?style=for-the-badge" />
<img src="https://img.shields.io/badge/Sentences-21M-red?style=for-the-badge" />
<img src="https://img.shields.io/badge/Language-Low--Resource-purple?style=for-the-badge" />

# 🔍 TamilFact

### The First Large-Scale Tamil Automated Fact-Checking Dataset

*Bridging the gap in low-resource Dravidian NLP — built for adversarial robustness research*

[📦 Dataset](#dataset-format) • [🚀 Quick Start](#quick-start) • [📊 Statistics](#dataset-statistics) • [🏗️ Pipeline](#data-collection-pipeline) • [📄 Citation](#citation)

---

</div>

## 🌟 Overview

**TamilFact** is the first large-scale fact-checking dataset for the Tamil language, designed to support Automated Fact-Checking (AFC) research for low-resource Dravidian languages. Built on a 771k-document corpus spanning encyclopedias, news, government sources, health, science, and education — TamilFact covers the full spectrum of Tamil knowledge.

Modeled after the [FEVER benchmark](https://fever.ai) and inspired by cutting-edge adversarial AFC research, TamilFact is built to:

- 🧠 **Train** Tamil AFC models from scratch
- ⚔️ **Benchmark** adversarial robustness of multilingual LLMs
- 🔬 **Research** fact verification for Dravidian languages
- 📚 **Serve** as a foundational resource for Tamil NLP

> **Inspired by:**
> *Liu et al. (2025). Adversarial Attacks Against Automated Fact-Checking: A Survey. [arXiv:2509.08463](https://arxiv.org/abs/2509.08463)*

---

## 📊 Dataset Statistics

### Claim Dataset

| Split | Claims | % |
|---|---|---|
| 🏋️ Train | ~80,000 | 80% |
| 🔍 Validation | ~10,000 | 10% |
| 🧪 Test | ~10,000 | 10% |
| **Total** | **~100,000+** | 100% |

### Source Corpus

| # | Category | Source | Docs | Est. Sentences | Trust |
|---|---|---|---|---|---|
| 1 | 📖 Encyclopedia | Tamil Wikipedia | 188,978 | ~4.0M | ⭐⭐⭐⭐⭐ |
| 2 | 🤖 Corpus | AI4Bharat Sangraha | 478,765 | ~16.7M | ⭐⭐⭐⭐⭐ |
| 3 | 🌐 Web Corpus | CC100 Tamil | 91,232 | ~130k | ⭐⭐⭐ |
| 4 | 🏷️ NER | WikiANN Tamil | 12,105 | ~10k | ⭐⭐⭐⭐⭐ |
| 5 | 📰 News | Dinamalar | 290 | ~4k | ⭐⭐⭐⭐ |
| 6 | 📰 News | BBC Tamil | 24 | ~2k | ⭐⭐⭐⭐⭐ |
| 7 | 📰 News | OneIndia Tamil | 37 | ~1k | ⭐⭐⭐⭐ |
| 8 | 🏥 Health | UNICEF Tamil | 13 | ~500 | ⭐⭐⭐⭐⭐ |
| — | **Total** | **8 sources** | **771,447** | **~21M** | — |

### Cleaning Statistics

```
Raw Documents     :  771,447
Cleaned Documents :  762,062   (98.8% retention)
Total Sentences   :  ~21,000,000
Dataset Size      :  4.06 GB
Avg Sentences/Doc :  27.5
```

---

## 📦 Dataset Format

### CSV Schema (`tamilfact_v1.csv`)

```csv
id,claim,source,url,date,category,title,label,evidence,language
TF_A1B2C3D4E5F6,"தமிழ்நாட்டின் தலைநகரம் சென்னை ஆகும்.",wikipedia,https://ta.wikipedia.org/wiki/சென்னை,2024-01-01,encyclopedia,சென்னை,SUPPORTED,"சென்னை தமிழ்நாட்டின் தலைநகரமும் மிகப்பெரிய நகரமும் ஆகும்.",ta
```

### Column Reference

| Column | Type | Description | Example |
|---|---|---|---|
| `id` | string | Unique claim ID | `TF_A1B2C3D4E5F6` |
| `claim` | string | Tamil factual claim | `தமிழ்நாட்டின் தலைநகரம் சென்னை ஆகும்.` |
| `source` | string | Source name | `wikipedia` |
| `url` | string | Source URL | `https://ta.wikipedia.org/...` |
| `date` | string | Publication date | `2024-01-01` |
| `category` | string | Domain category | `encyclopedia` |
| `title` | string | Document title | `சென்னை` |
| `label` | string | Verdict | `SUPPORTED` / `REFUTED` / `NEI` / `UNVERIFIED` |
| `evidence` | string | Supporting evidence | Tamil evidence sentence |
| `language` | string | ISO 639-1 | `ta` |

### Label Schema

| Label | Meaning | FEVER Equivalent |
|---|---|---|
| `SUPPORTED` | Claim is verifiable and true | SUPPORTS |
| `REFUTED` | Claim is verifiable and false | REFUTES |
| `NEI` | Not Enough Information | NOT ENOUGH INFO |
| `UNVERIFIED` | Awaiting verification | — |

---

## 🚀 Quick Start

### Install

```bash
pip install pandas datasets
```

### Load with Pandas

```python
import pandas as pd

df = pd.read_csv("data/tamilfact_v1.csv")

print(f"Total claims : {len(df):,}")
print(f"Sources      : {df['source'].nunique()}")
print(f"Categories   : {df['category'].nunique()}")
print(df[['id', 'claim', 'source', 'label']].head())
```

### Load with HuggingFace 🤗

```python
from datasets import load_dataset

ds = load_dataset("akashka005/TamilFact")

train = ds["train"]
print(f"Train split: {len(train):,} claims")
print(train[0])
```

### Filter by Domain

```python
# Encyclopedia claims (highest quality)
wiki     = df[df["source"] == "wikipedia"]

# News claims
news     = df[df["source"].isin(["bbc_tamil", "dinamalar", "oneindia_tamil"])]

# By category
health   = df[df["category"] == "health"]
science  = df[df["category"] == "science"]
govt     = df[df["category"] == "government"]
```

### Train a Basic AFC Model

```python
from transformers import AutoTokenizer, AutoModelForSequenceClassification

# Load a multilingual model fine-tuned on TamilFact
tokenizer = AutoTokenizer.from_pretrained("ai4bharat/indic-bert")
model     = AutoModelForSequenceClassification.from_pretrained("ai4bharat/indic-bert")

# Encode claim + evidence
inputs = tokenizer(
    claim,
    evidence,
    return_tensors="pt",
    truncation=True,
    max_length=512
)

outputs = model(**inputs)
label   = outputs.logits.argmax().item()
```

---

## 🏗️ Data Collection Pipeline

```
┌─────────────────────────────────────────────────────┐
│              Source Registry (30 sources)            │
│     API • RSS • HTML • PDF • HuggingFace Dumps      │
└──────────────────────┬──────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────┐
│           Collector Engine (7 collectors)            │
│  WikipediaCollector • RSSCollector • HTMLCollector  │
│  PDFCollector • DatasetCollector • GovtCollector    │
└──────────────────────┬──────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────┐
│         Raw Document Archive (771,447 docs)          │
│              JSON • 7 categories • 4.06 GB           │
└──────────────────────┬──────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────┐
│      Cleaner + Sentence Splitter (Step 9)           │
│  Unicode NFC • Noise removal • Tamil segmentation   │
│  Deduplication • Quality filters                    │
└──────────────────────┬──────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────┐
│       Cleaned Corpus (762,062 docs, ~21M sentences) │
└──────────────────────┬──────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────┐
│          Claim Extractor (Step 11)                  │
│  Linguistic filters • NER presence • Factual verbs  │
│  Tamil grammar patterns • Deduplication             │
└──────────────────────┬──────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────────┐
│         TamilFact Dataset (CSV + HF format)         │
│      train.csv • val.csv • test.csv • v1.csv        │
└─────────────────────────────────────────────────────┘
```

---

## 🧠 Claim Extraction Methodology

Claims are extracted using a multi-stage linguistic filter pipeline designed for Tamil grammar:

### Stage 1 — Length Filter
```
Min: 20 characters
Max: 300 characters
```

### Stage 2 — Question Filter
Removes interrogative sentences containing Tamil question words:
```
என்ன • எங்கே • எப்போது • எப்படி • ஏன் • யார் • எது • எந்த
```

### Stage 3 — Opinion Filter
Removes subjective statements:
```
நினைக்கிறேன் • தோன்றுகிறது • கருதுகிறேன் • நம்புகிறேன்
```

### Stage 4 — Factual Indicator (must pass at least one)
```python
# Year presence
re.compile(r'\d{4}')

# Numbers with Tamil units
re.compile(r'\d+\s*(?:கிலோ|மீட்டர்|கோடி|லட்சம்|சதவீதம்|ஆண்டு)')

# Tamil copula/factual verbs
re.compile(r'(?:ஆகும்|ஆவார்|ஆனார்|இருந்தார்|உள்ளது|நடந்தது|செய்தார்)')
```

### Stage 5 — Tamil Ratio
```
Minimum 20% Tamil Unicode characters (U+0B80–U+0BFF)
```

### Stage 6 — Deduplication
```
MD5 hash-based claim deduplication across all sources
```

---

## ⚔️ Adversarial Robustness Design

TamilFact is built with adversarial AFC research in mind, following the attack taxonomy from Liu et al. (2025):

### Attack Categories Supported

| Attack Type | Description | Status |
|---|---|---|
| **Claim Attacks** | Character/word-level perturbations of claims | 🔄 Planned v2 |
| **Evidence Attacks** | Evidence poisoning and omission | 🔄 Planned v2 |
| **Pair Attacks** | Symmetric claim-evidence construction | 🔄 Planned v2 |

### Supported Defense Research
- Counterfactual claim augmentation
- Contrastive learning for debiasing
- Multi-hop evidence retrieval
- Adversary-aware verdict prediction

---

## 📁 Repository Structure

```
TamilFact/
│
├── 📂 collectors/              # Data collection engine
│   ├── base.py                 # BaseCollector
│   ├── wikipedia.py            # Tamil Wikipedia (API + XML dump)
│   ├── wikisource.py           # Tamil Wikisource
│   ├── rss.py                  # BBC Tamil, News18, PIB
│   ├── html.py                 # Dinamalar, Dinathanthi, OneIndia
│   ├── government.py           # PIB, TN Gov, Election Commission
│   ├── education.py            # TVA, TN Textbooks, NCERT
│   ├── health_science.py       # WHO, ISRO, Vigyan Prasar, DST
│   ├── datasets.py             # HuggingFace dataset downloader
│   └── utils.py                # Shared utilities
│
├── 📂 cleaning/
│   └── cleaner.py              # Unicode normalization + sentence splitter
│
├── 📂 processing/
│   └── claim_extractor.py      # Linguistic claim filter → CSV
│
├── 📂 configs/
│   └── sources.yaml            # Source registry (30 sources)
│
├── 📂 data/                    # Final dataset (git-lfs)
│   ├── tamilfact_v1.csv        # Full dataset
│   ├── train.csv               # 80% split
│   ├── val.csv                 # 10% split
│   └── test.csv                # 10% split
│
├── 📂 raw/                     # Raw collected docs (not in repo)
├── 📂 cleaned/                 # Cleaned docs (not in repo)
│
├── main.py                     # Collection runner
├── requirements.txt
├── LICENSE
└── README.md
```

---

## 🔧 Reproduce the Dataset

```bash
# 1. Clone
git clone https://github.com/akashka005/TamilFact
cd TamilFact

# 2. Install
pip install -r requirements.txt

# 3. Collect (runs all enabled sources)
python main.py

# 4. Clean
python cleaning/cleaner.py --workers 4

# 5. Extract claims
python processing/claim_extractor.py --output data/tamilfact_v1.csv

# 6. Check stats
python main.py --stats
python cleaning/cleaner.py --stats
```

---

## 📋 Requirements

```
python >= 3.10
requests >= 2.31.0
beautifulsoup4 >= 4.12.0
trafilatura >= 1.6.0
feedparser >= 6.0.10
pdfplumber >= 0.10.0
pyyaml >= 6.0
datasets >= 2.14.0
tqdm >= 4.66.0
pandas >= 2.0.0
```

---

## 🌍 Domain Coverage

Tamil Wikipedia alone covers all these domains across 188,978 articles:

| Domain | Tamil | Examples |
|---|---|---|
| 📜 History | வரலாறு | Chola, Pandya, Chera kingdoms |
| 🏛️ Politics | அரசியல் | Tamil Nadu government, parties |
| 🔬 Science | அறிவியல் | ISRO missions, scientists |
| 🏥 Health | மருத்துவம் | Diseases, treatments |
| 🎓 Education | கல்வி | Universities, schools |
| ⚽ Sports | விளையாட்டு | Cricket, kabaddi, chess |
| 🎬 Cinema | சினிமா | Tamil films, directors |
| 🕌 Culture | கலாச்சாரம் | Festivals, temples, traditions |
| 📚 Literature | இலக்கியம் | Thirukkural, Sangam literature |
| 🌏 Geography | புவியியல் | Districts, rivers, mountains |

---

## ⚠️ Limitations

- **Labels**: Current version labels are `UNVERIFIED` — manual or LLM-based verification needed for full SUP/REF/NEI annotation
- **News coverage**: Limited due to scraping restrictions on Tamil news sites
- **Government sources**: PIB Tamil and TN Government RSS feeds returned minimal data
- **Web noise**: CC100 corpus may contain noise despite cleaning pipeline
- **Temporal coverage**: Dataset reflects knowledge up to mid-2026

---

## 🗺️ Roadmap

- [x] **v1.0** — Raw corpus collection (771k docs)
- [x] **v1.0** — Cleaning + sentence splitting (21M sentences)
- [x] **v1.0** — Claim extraction (100k+ claims)
- [ ] **v1.1** — Evidence linking (claim ↔ evidence pairs)
- [ ] **v1.1** — LLM-based label verification (SUP/REF/NEI)
- [ ] **v2.0** — Adversarial claim generation (character/word attacks)
- [ ] **v2.0** — Evidence poisoning attacks
- [ ] **v2.0** — Symmetric dataset construction
- [ ] **v2.0** — HuggingFace Hub upload

---

## 📄 License

| Component | License |
|---|---|
| Dataset | [Creative Commons Attribution 4.0 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) |
| Code | [MIT License](LICENSE) |
| Wikipedia content | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| AI4Bharat Sangraha | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

---

## 📝 Citation

If you use TamilFact in your research, please cite:

```bibtex
@dataset{tamilfact2026,
  author    = {Akash, K A},
  title     = {{TamilFact}: The First Large-Scale Tamil Automated Fact-Checking Dataset},
  year      = {2026},
  publisher = {GitHub},
  url       = {https://github.com/akashka005/TamilFact},
  language  = {Tamil (ta)},
  license   = {CC BY 4.0},
  note      = {771,447 documents • 21M sentences • 100k+ claims}
}
```

Also consider citing the survey that inspired this work:

```bibtex
@article{liu2025adversarial,
  title   = {Adversarial Attacks Against Automated Fact-Checking: A Survey},
  author  = {Liu, Fanzhen and Abuadbba, Alsharif and Moore, Kristen and Nepal, Surya and Paris, Cecile and Wu, Jia and Yang, Jian and Sheng, Quan Z.},
  journal = {arXiv preprint arXiv:2509.08463},
  year    = {2025}
}
```

---

## 🙏 Acknowledgements

| Resource | Contribution |
|---|---|
| [AI4Bharat](https://ai4bharat.org) | Sangraha Tamil corpus (478k docs) |
| [Tamil Wikipedia](https://ta.wikipedia.org) | Encyclopedic knowledge base (188k articles) |
| [WikiANN](https://huggingface.co/datasets/wikiann) | NER annotations (12k docs) |
| [CC100](https://huggingface.co/datasets/cc100) | Web corpus (91k docs) |
| [Dinamalar](https://www.dinamalar.com) | Tamil news articles |
| [BBC Tamil](https://www.bbc.com/tamil) | International Tamil news |

---

<div align="center">

**Built with ❤️ for Tamil NLP research**

*Lovely Professional University • B.Tech CSE (AI/ML) • 2026*

[![GitHub](https://img.shields.io/badge/GitHub-akashka005-black?style=for-the-badge&logo=github)](https://github.com/akashka005)

</div>