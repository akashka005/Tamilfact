"""
WikisourceCollector — Tamil Wikisource (historical documents, classical literature).
Uses MediaWiki API. Namespace 0 = main texts.
"""

import time
import requests
from collectors.base import BaseCollector
from collectors.utils import clean_text, generate_id

WIKISOURCE_API = "https://ta.wikisource.org/w/api.php"
WIKISOURCE_BASE = "https://ta.wikisource.org/wiki/"


class WikisourceCollector(BaseCollector):

    def __init__(self, output_dir="raw", delay=0.5, batch_size=50):
        super().__init__("wikisource", output_dir)
        self.delay = delay
        self.batch_size = batch_size
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "TamilFactBot/1.0"

    def collect(self, limit=None):
        self.logger.info("Starting Tamil Wikisource collection")
        titles = self._stream_titles(limit)
        self.logger.info(f"{len(titles)} titles found")

        for i in range(0, len(titles), self.batch_size):
            batch = titles[i: i + self.batch_size]
            self._fetch_batch(batch)
            self.logger.info(f"Progress: {min(i + self.batch_size, len(titles))}/{len(titles)}")
            time.sleep(self.delay)

        self.log_stats()

    def _stream_titles(self, limit=None):
        titles = []
        params = {
            "action": "query", "list": "allpages",
            "apnamespace": 0, "aplimit": 500,
            "apfilterredir": "nonredirects", "format": "json",
        }
        while True:
            data = self.session.get(WIKISOURCE_API, params=params, timeout=30).json()
            for p in data.get("query", {}).get("allpages", []):
                titles.append(p["title"])
                if limit and len(titles) >= limit:
                    return titles
            cont = data.get("continue", {}).get("apcontinue")
            if not cont:
                break
            params["apcontinue"] = cont
            time.sleep(self.delay)
        return titles

    def _fetch_batch(self, titles):
        params = {
            "action": "query", "titles": "|".join(titles),
            "prop": "extracts|info", "explaintext": True,
            "inprop": "url", "format": "json", "utf8": True,
        }
        try:
            data = self.session.get(WIKISOURCE_API, params=params, timeout=30).json()
        except Exception as e:
            self.logger.warning(f"Batch failed: {e}")
            return

        for pid, page in data.get("query", {}).get("pages", {}).items():
            if pid == "-1":
                continue
            try:
                text = page.get("extract", "")
                if not text or len(text.strip()) < 100:
                    continue
                self.save_document({
                    "id": f"wikisource_{page.get('pageid', generate_id(page['title']))}",
                    "source": "wikisource",
                    "category": "historical",
                    "url": page.get("fullurl", WIKISOURCE_BASE + page["title"].replace(" ", "_")),
                    "title": page["title"],
                    "date": page.get("touched", "")[:10],
                    "language": "ta",
                    "text": clean_text(text),
                    "metadata": {"pageid": page.get("pageid"), "length": len(text)},
                })
            except Exception as e:
                self.logger.debug(f"Skip page: {e}")
