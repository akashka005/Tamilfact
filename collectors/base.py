"""
BaseCollector — every source inherits from this.
Handles: output dir creation, JSON save, logging.
"""

from abc import ABC, abstractmethod
from pathlib import Path
from datetime import datetime
import json
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(name)s] %(levelname)s — %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


class BaseCollector(ABC):

    def __init__(self, source_name: str, output_dir: str = "raw"):
        self.source_name = source_name
        self.output_dir = Path(output_dir) / source_name
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.logger = logging.getLogger(source_name)
        self._collected = 0
        self._skipped = 0

    # ------------------------------------------------------------------
    # Must implement
    # ------------------------------------------------------------------

    @abstractmethod
    def collect(self, limit: int = None):
        """
        Collect documents from the source.
        limit: max docs to collect (None = all)
        """
        pass

    # ------------------------------------------------------------------
    # Helpers every collector can use
    # ------------------------------------------------------------------

    def save_document(self, document: dict) -> Path:
        """Save a single document as JSON. Returns filepath."""
        self._validate(document)
        doc_id = document["id"]
        filepath = self.output_dir / f"{doc_id}.json"

        if filepath.exists():
            self._skipped += 1
            return filepath  # skip duplicates

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(document, f, ensure_ascii=False, indent=2)

        self._collected += 1
        return filepath

    def stats(self) -> dict:
        return {
            "source": self.source_name,
            "collected": self._collected,
            "skipped": self._skipped,
            "timestamp": datetime.utcnow().isoformat(),
        }

    def log_stats(self):
        s = self.stats()
        self.logger.info(
            f"Done. collected={s['collected']} skipped={s['skipped']}"
        )

    # ------------------------------------------------------------------
    # Internal
    # ------------------------------------------------------------------

    REQUIRED_FIELDS = {"id", "source", "category", "url", "title", "date", "language", "text"}

    def _validate(self, doc: dict):
        missing = self.REQUIRED_FIELDS - set(doc.keys())
        if missing:
            raise ValueError(f"Document missing fields: {missing}")
        if not doc.get("text", "").strip():
            raise ValueError(f"Document {doc.get('id')} has empty text")
