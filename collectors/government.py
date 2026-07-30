"""
Government collectors — highest trust sources.
PIB Tamil (RSS), data.gov.in (API), Tamil Nadu Government (HTML), Election Commission (HTML).
"""

import time
import requests
import feedparser
from bs4 import BeautifulSoup

from collectors.base import BaseCollector
from collectors.utils import url_to_id, clean_text, parse_date, is_tamil


# ── PIB Tamil ──────────────────────────────────────────────────────

class PIBCollector(BaseCollector):
    """Press Information Bureau — Tamil press releases via RSS."""

    FEED_URL = "https://pib.gov.in/RssMain.aspx?ModId=6&Lang=5"

    def __init__(self, output_dir="raw", delay=1.0):
        super().__init__("pib_tamil", output_dir)
        self.delay = delay
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "TamilFactBot/1.0"

    def collect(self, limit=None):
        self.logger.info("Fetching PIB Tamil RSS")
        feed = feedparser.parse(self.FEED_URL)
        entries = feed.entries[:limit] if limit else feed.entries
        self.logger.info(f"{len(entries)} entries")

        for entry in entries:
            try:
                url = entry.get("link", "")
                if not url:
                    continue
                text = self._fetch_text(url)
                if not text:
                    continue

                self.save_document({
                    "id": url_to_id(url),
                    "source": "pib_tamil",
                    "category": "government",
                    "url": url,
                    "title": clean_text(entry.get("title", "")),
                    "date": parse_date(entry.get("published", "")),
                    "language": "ta",
                    "text": clean_text(text),
                    "metadata": {"ministry": entry.get("author", ""), "type": "press_release"},
                })
            except Exception as e:
                self.logger.debug(f"Failed entry: {e}")
            time.sleep(self.delay)

        self.log_stats()

    def _fetch_text(self, url):
        try:
            resp = self.session.get(url, timeout=15)
            soup = BeautifulSoup(resp.text, "lxml")
            # PIB article body
            content = soup.find("div", {"id": "WriteReadData"}) or soup.find("div", class_="innner-page-main-about-us-content-right-part")
            if content:
                return content.get_text(separator="\n")
            return soup.get_text(separator="\n")
        except Exception:
            return ""


# ── data.gov.in API ────────────────────────────────────────────────

class DataGovCollector(BaseCollector):
    """
    data.gov.in Open Government Data.
    Requires free API key from https://data.gov.in/user/register
    Fetches Tamil-language datasets as evidence documents.
    """

    API_BASE = "https://api.data.gov.in/resource"

    # Curated Tamil-relevant dataset resource IDs
    DATASET_IDS = [
        "6176ee09-3d56-4a3b-8115-21841dce2b60",  # Census Tamil Nadu
        "7eca2fa3-d6f3-44f1-ac1f-7d8ebeb40abb",  # Health data TN
    ]

    def __init__(self, api_key: str, output_dir="raw", delay=1.0):
        super().__init__("data_gov_in", output_dir)
        self.api_key = api_key
        self.delay = delay
        self.session = requests.Session()

    def collect(self, limit=None):
        for dataset_id in self.DATASET_IDS:
            self._fetch_dataset(dataset_id, limit)
            time.sleep(self.delay)
        self.log_stats()

    def _fetch_dataset(self, resource_id: str, limit=None):
        params = {
            "api-key": self.api_key,
            "format": "json",
            "limit": min(limit or 1000, 1000),
            "offset": 0,
        }
        try:
            resp = self.session.get(
                f"{self.API_BASE}/{resource_id}",
                params=params, timeout=30
            )
            data = resp.json()
            records = data.get("records", [])
            self.logger.info(f"Dataset {resource_id}: {len(records)} records")

            for rec in records:
                # Convert record dict to text blob
                text = "\n".join(f"{k}: {v}" for k, v in rec.items() if v)
                doc_id = url_to_id(resource_id + str(rec))
                self.save_document({
                    "id": f"datagov_{doc_id}",
                    "source": "data_gov_in",
                    "category": "government",
                    "url": f"https://data.gov.in/resource/{resource_id}",
                    "title": f"Government Record — {resource_id[:8]}",
                    "date": "",
                    "language": "ta",
                    "text": clean_text(text),
                    "metadata": {"resource_id": resource_id, "record": rec},
                })
        except Exception as e:
            self.logger.warning(f"Dataset {resource_id} failed: {e}")


# ── Tamil Nadu Government ──────────────────────────────────────────

class TNGovCollector(BaseCollector):
    """Tamil Nadu Government official notifications and GOs."""

    SECTION_URLS = [
        "https://www.tn.gov.in/gorders/list",
        "https://www.tn.gov.in/pressrelease/list",
    ]

    def __init__(self, output_dir="raw", delay=2.0):
        super().__init__("tn_government", output_dir)
        self.delay = delay
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "TamilFactBot/1.0"

    def collect(self, limit=None):
        self.logger.info("Collecting TN Government documents")
        doc_links = []

        for section in self.SECTION_URLS:
            links = self._extract_links(section)
            doc_links.extend(links)
            time.sleep(self.delay)

        if limit:
            doc_links = doc_links[:limit]

        for url, title, date in doc_links:
            try:
                text = self._fetch_text(url)
                if not text:
                    continue
                self.save_document({
                    "id": url_to_id(url),
                    "source": "tn_government",
                    "category": "government",
                    "url": url,
                    "title": clean_text(title),
                    "date": parse_date(date),
                    "language": "ta",
                    "text": clean_text(text),
                    "metadata": {"type": "government_order"},
                })
            except Exception as e:
                self.logger.debug(f"Failed: {url} — {e}")
            time.sleep(self.delay)

        self.log_stats()

    def _extract_links(self, url):
        try:
            resp = self.session.get(url, timeout=15)
            soup = BeautifulSoup(resp.text, "lxml")
            results = []
            for row in soup.select("table tr, .list-item, article"):
                a = row.find("a", href=True)
                if not a:
                    continue
                link = a["href"]
                if not link.startswith("http"):
                    link = "https://www.tn.gov.in" + link
                title = a.get_text(strip=True)
                date_tag = row.find(class_=lambda c: c and "date" in c.lower())
                date = date_tag.get_text(strip=True) if date_tag else ""
                results.append((link, title, date))
            return results
        except Exception as e:
            self.logger.warning(f"Link extraction failed: {url} — {e}")
            return []

    def _fetch_text(self, url):
        try:
            resp = self.session.get(url, timeout=15)
            soup = BeautifulSoup(resp.text, "lxml")
            for tag in soup(["script", "style", "nav", "footer", "header"]):
                tag.decompose()
            return soup.get_text(separator="\n")
        except Exception:
            return ""


# ── Election Commission ────────────────────────────────────────────

class ElectionCommissionCollector(BaseCollector):
    """ECI — press notes, results, statistical reports."""

    PRESS_NOTES_URL = "https://eci.gov.in/press-release/press-release-detail/"

    def __init__(self, output_dir="raw", delay=2.0):
        super().__init__("election_commission", output_dir)
        self.delay = delay
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "TamilFactBot/1.0"

    def collect(self, limit=None):
        self.logger.info("Collecting Election Commission documents")
        links = self._fetch_press_note_links(limit)

        for url, title, date in links:
            try:
                text = self._fetch_text(url)
                if not text:
                    continue
                self.save_document({
                    "id": url_to_id(url),
                    "source": "election_commission",
                    "category": "government",
                    "url": url,
                    "title": clean_text(title),
                    "date": parse_date(date),
                    "language": "ta",
                    "text": clean_text(text),
                    "metadata": {"type": "press_note"},
                })
            except Exception as e:
                self.logger.debug(f"Failed: {url} — {e}")
            time.sleep(self.delay)

        self.log_stats()

    def _fetch_press_note_links(self, limit=None):
        try:
            resp = self.session.get(self.PRESS_NOTES_URL, timeout=15)
            soup = BeautifulSoup(resp.text, "lxml")
            results = []
            for a in soup.find_all("a", href=True):
                href = a["href"]
                if "press" in href.lower() or "release" in href.lower():
                    full = href if href.startswith("http") else "https://eci.gov.in" + href
                    results.append((full, a.get_text(strip=True), ""))
                if limit and len(results) >= limit:
                    break
            return results
        except Exception as e:
            self.logger.warning(f"Link fetch failed: {e}")
            return []

    def _fetch_text(self, url):
        try:
            resp = self.session.get(url, timeout=15)
            soup = BeautifulSoup(resp.text, "lxml")
            for tag in soup(["script", "style", "nav", "footer"]):
                tag.decompose()
            content = soup.find("div", class_=lambda c: c and "content" in c.lower()) or soup.find("main")
            return (content or soup).get_text(separator="\n")
        except Exception:
            return ""
