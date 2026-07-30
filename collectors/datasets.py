"""
Existing Datasets Collector — downloads from HuggingFace Hub.
AI4Bharat, IndicCorp, OSCAR, CC100, FLORES, WikiANN.

These are secondary corpus sources — used for language coverage,
entity recognition, and adversarial robustness.
NOT for claim/evidence extraction (too noisy/unlabeled).

Install: pip install datasets
"""

from collectors.base import BaseCollector
from collectors.utils import generate_id, clean_text, is_tamil


DATASET_REGISTRY = {
    "ai4bharat": {
        "hf_path": "ai4bharat/sangraha",
        "config": "verified",
        "split": "tam",
        "text_field": "text",
        "trust": 5,
        "note": "Sangraha verified — filter Tamil via is_tamil()",
    },
    "indiccorp": {
        "hf_path": "uonlp/CulturaX",
        "config": "ta",
        "split": "train",
        "text_field": "text",
        "trust": 4,
        "note": "CulturaX Tamil — cleaned multilingual corpus",
        },
    "oscar": {
        "hf_path": "oscar-corpus/OSCAR-2301",
        "config": "ta",
        "split": "train",
        "text_field": "content",
        "trust": 3,
        "note": "Web crawl — noisy",
    },
    "cc100": {
        "hf_path": "cc100",
        "config": "ta",
        "split": "train",
        "text_field": "text",
        "trust": 3,
        "note": "CommonCrawl Tamil — very large",
    },
    "flores": {
        "hf_path": "mteb/flores",
        "config": None,
        "split": "devtest",
        "text_field": "sentence",
        "lang_filter": "tam_Taml",
        "trust": 5,
    },
    "wikiann": {
        "hf_path": "wikiann",
        "config": "ta",
        "split": "train",
        "text_field": "tokens",
        "trust": 5,
        "note": "NER — entity spans with IOB tags",
    },
}


class DatasetCollector(BaseCollector):

    def __init__(self, dataset_name: str, output_dir="raw", shard_size=10_000):
        if dataset_name not in DATASET_REGISTRY:
            raise ValueError(f"Unknown dataset: {dataset_name}. Choose from: {list(DATASET_REGISTRY)}")
        super().__init__(dataset_name, output_dir)
        self.cfg = DATASET_REGISTRY[dataset_name]
        self.shard_size = shard_size

    def collect(self, limit=None):
        try:
            from datasets import load_dataset
        except ImportError:
            self.logger.error("Run: pip install datasets")
            return

        self.logger.info(f"Loading {self.cfg['hf_path']} [{self.cfg['config']}] split={self.cfg['split']}")

        try:
            config = self.cfg.get("config")
            ds = load_dataset(
                self.cfg["hf_path"],
                *([config] if config else []),
                split=self.cfg["split"],
                streaming=True,
                trust_remote_code=True,
            )
        except Exception as e:
            self.logger.error(f"Dataset load failed: {e}")
            return

        count = 0
        for example in ds:
            text = self._extract_text(example)
            if not text or len(text.strip()) < 20:
                continue

            if self.source_name not in ("wikiann",) and not is_tamil(text, threshold=0.3):
                continue

            doc_id = generate_id(text[:200])
            try:
                self.save_document({
                    "id": f"{self.source_name}_{doc_id}",
                    "source": self.source_name,
                    "category": "corpus",
                    "url": f"https://huggingface.co/datasets/{self.cfg['hf_path']}",
                    "title": "",
                    "date": "",
                    "language": "ta",
                    "text": clean_text(text),
                    "metadata": self._extract_metadata(example),
                })
            except Exception:
                pass

            count += 1
            if count % self.shard_size == 0:
                self.logger.info(f"Processed {count} examples...")
            if limit and count >= limit:
                break

        self.log_stats()

    def _extract_text(self, example: dict) -> str:
        field = self.cfg["text_field"]
        value = example.get(field, "")
        if isinstance(value, list):
            return " ".join(str(t) for t in value)
        return str(value)

    def _extract_metadata(self, example: dict) -> dict:
        meta = {"hf_path": self.cfg["hf_path"], "config": self.cfg["config"]}
        if self.source_name == "wikiann":
            meta["ner_tags"] = example.get("ner_tags", [])
            meta["langs"] = example.get("langs", [])
        if self.source_name == "flores":
            meta["id"] = example.get("id")
        return meta


def collect_all_datasets(output_dir="raw", limits: dict = None):
    limits = limits or {}
    for name in DATASET_REGISTRY:
        collector = DatasetCollector(name, output_dir=output_dir)
        collector.collect(limit=limits.get(name))