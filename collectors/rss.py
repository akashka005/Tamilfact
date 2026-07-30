"""
RSSCollector — works for any RSS/Atom feed.
Used by: BBC Tamil, The Hindu Tamil, News18, PIB, etc.
"""

import time
import feedparser
import requests
from bs4 import BeautifulSoup
import trafilatura

from collectors.base import BaseCollector
from collectors.utils import url_to_id, clean_text, parse_date, is_tamil


class RSSCollector(BaseCollector):

    def __init__(
        self,
        source_name: str,
        feed_url: str,
        category: str = "news",
        delay: float = 1.0,          # seconds between requests (be polite)
        output_dir: str = "raw",
    ):
        super().__init__(source_name, output_dir)
        self.feed_url = feed_url
        self.category = category
        self.delay = delay

    def collect(self, limit: int = None):
        self.logger.info(f"Fetching RSS feed: {self.feed_url}")
        feed = feedparser.parse(self.feed_url)

        entries = feed.entries
        if limit:
            entries = entries[:limit]

        self.logger.info(f"Found {len(entries)} entries")

        for entry in entries:
            try:
                doc = self._process_entry(entry)
                if doc:
                    self.save_document(doc)
            except Exception as e:
                self.logger.warning(f"Failed entry: {e}")
            time.sleep(self.delay)

        self.log_stats()

    def _process_entry(self, entry) -> dict | None:
        url = entry.get("link", "")
        if not url:
            return None

        title = entry.get("title", "").strip()
        raw_date = entry.get("published", entry.get("updated", ""))
        date = parse_date(raw_date)

        # Fetch full article text
        text = self._fetch_article_text(url)
        if not text:
            self.logger.debug(f"No text extracted: {url}")
            return None

        if self.require_tamil and not is_tamil(text):
            return None

        return {
            "id": url_to_id(url),
            "source": self.source_name,
            "category": self.category,
            "url": url,
            "title": clean_text(title),
            "date": date,
            "language": "ta",
            "text": clean_text(text),
            "metadata": {
                "feed_url": self.feed_url,
                "summary": clean_text(entry.get("summary", "")),
                "tags": [t.get("term", "") for t in entry.get("tags", [])],
            },
        }

    def _fetch_article_text(self, url: str) -> str:
        """
        Try trafilatura first (best for news), fallback to BeautifulSoup.
        """
        try:
            downloaded = trafilatura.fetch_url(url)
            if downloaded:
                text = trafilatura.extract(downloaded, include_comments=False, include_tables=False)
                if text and len(text.strip()) > 100:
                    return text
        except Exception:
            pass

        # Fallback: raw requests + bs4
        try:
            resp = requests.get(url, timeout=10, headers={"User-Agent": "TamilFactBot/1.0"})
            soup = BeautifulSoup(resp.text, "lxml")
            # Remove nav, header, footer, script, style
            for tag in soup(["script", "style", "nav", "header", "footer", "aside"]):
                tag.decompose()
            return soup.get_text(separator="\n")
        except Exception:
            return ""
