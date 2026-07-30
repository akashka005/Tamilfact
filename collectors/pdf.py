"""
PDFCollector — downloads PDFs and extracts text.
Used by: TN Textbooks, NCERT Tamil, WHO, Government reports.
"""

import time
import requests
from pathlib import Path
import pdfplumber

from collectors.base import BaseCollector
from collectors.utils import url_to_id, clean_text, parse_date


class PDFCollector(BaseCollector):

    def __init__(
        self,
        source_name: str,
        category: str = "education",
        output_dir: str = "raw",
        pdf_cache_dir: str = "raw/_pdf_cache",
        delay: float = 1.0,
    ):
        super().__init__(source_name, output_dir)
        self.category = category
        self.delay = delay
        self.pdf_cache = Path(pdf_cache_dir)
        self.pdf_cache.mkdir(parents=True, exist_ok=True)

    def collect(self, limit: int = None):
        """
        Override in subclass — provide a list of (url, metadata) tuples.
        Or call collect_from_list() directly.
        """
        raise NotImplementedError("Subclass must implement collect() or call collect_from_list()")

    def collect_from_list(self, pdf_sources: list[dict], limit: int = None):
        """
        pdf_sources: list of dicts with keys: url, title, date (optional), metadata (optional)
        """
        if limit:
            pdf_sources = pdf_sources[:limit]

        for source in pdf_sources:
            try:
                doc = self._process_pdf(source)
                if doc:
                    self.save_document(doc)
            except Exception as e:
                self.logger.warning(f"Failed PDF {source.get('url')}: {e}")
            time.sleep(self.delay)

        self.log_stats()

    def _process_pdf(self, source: dict) -> dict | None:
        url = source.get("url", "")
        if not url:
            return None

        pdf_path = self._download_pdf(url)
        if not pdf_path:
            return None

        text = self._extract_text(pdf_path)
        if not text or len(text.strip()) < 100:
            self.logger.debug(f"No text extracted from: {url}")
            return None

        return {
            "id": url_to_id(url),
            "source": self.source_name,
            "category": self.category,
            "url": url,
            "title": clean_text(source.get("title", pdf_path.stem)),
            "date": parse_date(source.get("date", "")),
            "language": "ta",
            "text": clean_text(text),
            "metadata": {
                "pdf_path": str(pdf_path),
                "pages": source.get("pages"),
                **source.get("metadata", {}),
            },
        }

    def _download_pdf(self, url: str) -> Path | None:
        filename = url_to_id(url) + ".pdf"
        cache_path = self.pdf_cache / filename

        if cache_path.exists():
            self.logger.debug(f"PDF cached: {cache_path}")
            return cache_path

        try:
            self.logger.info(f"Downloading PDF: {url}")
            resp = requests.get(
                url,
                timeout=60,
                headers={"User-Agent": "TamilFactBot/1.0"},
                stream=True,
            )
            resp.raise_for_status()

            with open(cache_path, "wb") as f:
                for chunk in resp.iter_content(chunk_size=8192):
                    f.write(chunk)

            return cache_path
        except Exception as e:
            self.logger.warning(f"PDF download failed: {url} — {e}")
            return None

    def _extract_text(self, pdf_path: Path) -> str:
        """Extract text from PDF using pdfplumber (handles Tamil Unicode well)."""
        pages_text = []
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    text = page.extract_text()
                    if text:
                        pages_text.append(text)
        except Exception as e:
            self.logger.warning(f"PDF extraction failed: {pdf_path} — {e}")
        return "\n\n".join(pages_text)
