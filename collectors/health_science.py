"""
Health + Science collectors.
WHO Tamil, Ministry of Health, UNICEF Tamil, ISRO, Vigyan Prasar, DST India.
"""

import time
import feedparser
import requests
from bs4 import BeautifulSoup
import trafilatura

from collectors.base import BaseCollector
from collectors.utils import url_to_id, clean_text, parse_date, is_tamil


# ── Shared helper ──────────────────────────────────────────────────

def _html_to_text(url, session):
    try:
        downloaded = trafilatura.fetch_url(url)
        if downloaded:
            text = trafilatura.extract(downloaded, include_comments=False, include_tables=False)
            if text and len(text.strip()) > 100:
                return text
        resp = session.get(url, timeout=15)
        soup = BeautifulSoup(resp.text, "lxml")
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()
        return soup.get_text(separator="\n")
    except Exception:
        return ""


# ── WHO Tamil ──────────────────────────────────────────────────────

class WHOTamilCollector(BaseCollector):
    """WHO South-East Asia — health articles in Tamil."""

    URLS = [
        "https://www.who.int/southeastasia/news/all-news",
        "https://www.who.int/india/news/all-news",
    ]
    # WHO has Tamil content in their India/SEARO offices
    RSS_FEEDS = [
        "https://www.who.int/rss-feeds/news-releases.xml",
    ]

    def __init__(self, output_dir="raw", delay=2.0):
        super().__init__("who_tamil", output_dir)
        self.delay = delay
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "TamilFactBot/1.0"

    def collect(self, limit=None):
        self.logger.info("Collecting WHO Tamil health content")
        collected = 0

        for feed_url in self.RSS_FEEDS:
            feed = feedparser.parse(feed_url)
            entries = feed.entries[:limit] if limit else feed.entries

            for entry in entries:
                url = entry.get("link", "")
                if not url:
                    continue
                try:
                    text = _html_to_text(url, self.session)
                    if not text:
                        continue
                    self.save_document({
                        "id": url_to_id(url),
                        "source": "who_tamil",
                        "category": "health",
                        "url": url,
                        "title": clean_text(entry.get("title", "")),
                        "date": parse_date(entry.get("published", "")),
                        "language": "ta",
                        "text": clean_text(text),
                        "metadata": {"type": "health_article", "org": "WHO"},
                    })
                    collected += 1
                except Exception as e:
                    self.logger.debug(f"Failed: {url} — {e}")
                time.sleep(self.delay)
                if limit and collected >= limit:
                    break

        self.log_stats()


# ── Ministry of Health ─────────────────────────────────────────────

class MoHFWCollector(BaseCollector):
    """Ministry of Health & Family Welfare — press releases and circulars."""

    RSS_URL = "https://pib.gov.in/RssMain.aspx?ModId=3&Lang=5&Regid=3"  # MoHFW Tamil PIB

    def __init__(self, output_dir="raw", delay=1.5):
        super().__init__("mohfw_tamil", output_dir)
        self.delay = delay
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "TamilFactBot/1.0"

    def collect(self, limit=None):
        self.logger.info("Collecting MoHFW Tamil content")
        feed = feedparser.parse(self.RSS_URL)
        entries = feed.entries[:limit] if limit else feed.entries

        for entry in entries:
            url = entry.get("link", "")
            if not url:
                continue
            try:
                text = _html_to_text(url, self.session)
                if not text:
                    continue
                self.save_document({
                    "id": url_to_id(url),
                    "source": "mohfw_tamil",
                    "category": "health",
                    "url": url,
                    "title": clean_text(entry.get("title", "")),
                    "date": parse_date(entry.get("published", "")),
                    "language": "ta",
                    "text": clean_text(text),
                    "metadata": {"type": "health_press_release", "ministry": "MoHFW"},
                })
            except Exception as e:
                self.logger.debug(f"Failed: {e}")
            time.sleep(self.delay)

        self.log_stats()


# ── UNICEF Tamil ───────────────────────────────────────────────────

class UNICEFTamilCollector(BaseCollector):
    """UNICEF India — press releases relevant to Tamil Nadu."""

    RSS_URL = "https://www.unicef.org/india/press-releases"

    def __init__(self, output_dir="raw", delay=2.0):
        super().__init__("unicef_tamil", output_dir)
        self.delay = delay
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "TamilFactBot/1.0"

    def collect(self, limit=None):
        self.logger.info("Collecting UNICEF Tamil content")
        try:
            resp = self.session.get(self.RSS_URL, timeout=15)
            soup = BeautifulSoup(resp.text, "lxml")
            links = []
            for a in soup.find_all("a", href=True):
                href = a["href"]
                if "/press-releases/" in href or "/stories/" in href:
                    full = href if href.startswith("http") else "https://www.unicef.org" + href
                    links.append((full, a.get_text(strip=True)))

            links = list(dict.fromkeys(links))
            if limit:
                links = links[:limit]

            for url, title in links:
                try:
                    text = _html_to_text(url, self.session)
                    if not text:
                        continue
                    self.save_document({
                        "id": url_to_id(url),
                        "source": "unicef_tamil",
                        "category": "health",
                        "url": url,
                        "title": clean_text(title),
                        "date": "",
                        "language": "ta",
                        "text": clean_text(text),
                        "metadata": {"type": "press_release", "org": "UNICEF"},
                    })
                except Exception as e:
                    self.logger.debug(f"Failed: {url} — {e}")
                time.sleep(self.delay)
        except Exception as e:
            self.logger.warning(f"UNICEF collection failed: {e}")

        self.log_stats()


# ── ISRO ───────────────────────────────────────────────────────────

class ISROCollector(BaseCollector):
    """ISRO press releases and mission updates."""

    URLS = [
        "https://www.isro.gov.in/pressRelease.html",
        "https://www.isro.gov.in/update/latest-update.html",
    ]

    def __init__(self, output_dir="raw", delay=2.0):
        super().__init__("isro", output_dir)
        self.delay = delay
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "TamilFactBot/1.0"

    def collect(self, limit=None):
        self.logger.info("Collecting ISRO content")
        all_links = []
        for section in self.URLS:
            all_links.extend(self._get_links(section))
            time.sleep(self.delay)

        all_links = list(dict.fromkeys(all_links))
        if limit:
            all_links = all_links[:limit]

        for url, title, date in all_links:
            try:
                text = _html_to_text(url, self.session)
                if not text:
                    continue
                self.save_document({
                    "id": url_to_id(url),
                    "source": "isro",
                    "category": "science",
                    "url": url,
                    "title": clean_text(title),
                    "date": parse_date(date),
                    "language": "ta",
                    "text": clean_text(text),
                    "metadata": {"type": "press_release", "org": "ISRO"},
                })
            except Exception as e:
                self.logger.debug(f"Failed: {url} — {e}")
            time.sleep(self.delay)

        self.log_stats()

    def _get_links(self, section_url):
        try:
            resp = self.session.get(section_url, timeout=15)
            soup = BeautifulSoup(resp.text, "lxml")
            results = []
            for a in soup.find_all("a", href=True):
                href = a["href"]
                full = href if href.startswith("http") else "https://www.isro.gov.in/" + href.lstrip("/")
                title = a.get_text(strip=True)
                if title and len(title) > 5:
                    results.append((full, title, ""))
            return results
        except Exception:
            return []


# ── Vigyan Prasar ──────────────────────────────────────────────────

class VigyanPrasarCollector(BaseCollector):
    """Vigyan Prasar — Indian science communication body. Has Tamil content."""

    BASE_URL = "https://vigyanprasar.gov.in"
    SECTIONS = [
        "https://vigyanprasar.gov.in/science-portal/",
        "https://vigyanprasar.gov.in/dream-2047/",
    ]

    def __init__(self, output_dir="raw", delay=1.5):
        super().__init__("vigyan_prasar", output_dir)
        self.delay = delay
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "TamilFactBot/1.0"

    def collect(self, limit=None):
        self.logger.info("Collecting Vigyan Prasar content")
        all_links = []

        for section in self.SECTIONS:
            links = self._get_links(section)
            all_links.extend(links)
            time.sleep(self.delay)

        if limit:
            all_links = all_links[:limit]

        for url, title in all_links:
            try:
                text = _html_to_text(url, self.session)
                if not text:
                    continue
                self.save_document({
                    "id": url_to_id(url),
                    "source": "vigyan_prasar",
                    "category": "science",
                    "url": url,
                    "title": clean_text(title),
                    "date": "",
                    "language": "ta",
                    "text": clean_text(text),
                    "metadata": {"type": "science_article"},
                })
            except Exception as e:
                self.logger.debug(f"Failed: {url} — {e}")
            time.sleep(self.delay)

        self.log_stats()

    def _get_links(self, section_url):
        try:
            resp = self.session.get(section_url, timeout=15)
            soup = BeautifulSoup(resp.text, "lxml")
            results = []
            for a in soup.find_all("a", href=True):
                href = a["href"]
                full = href if href.startswith("http") else self.BASE_URL + "/" + href.lstrip("/")
                title = a.get_text(strip=True)
                if title and len(title) > 10 and self.BASE_URL in full:
                    results.append((full, title))
            return list(dict.fromkeys(results))
        except Exception:
            return []


# ── DST India ──────────────────────────────────────────────────────

class DSTCollector(BaseCollector):
    """Department of Science & Technology — reports and announcements."""

    RSS_URL = "https://dst.gov.in/rss.xml"
    FALLBACK_URL = "https://dst.gov.in/whats-new"

    def __init__(self, output_dir="raw", delay=1.5):
        super().__init__("dst_india", output_dir)
        self.delay = delay
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "TamilFactBot/1.0"

    def collect(self, limit=None):
        self.logger.info("Collecting DST India content")
        feed = feedparser.parse(self.RSS_URL)
        entries = feed.entries[:limit] if limit else feed.entries

        for entry in entries:
            url = entry.get("link", "")
            if not url:
                continue
            try:
                text = _html_to_text(url, self.session)
                if not text:
                    continue
                self.save_document({
                    "id": url_to_id(url),
                    "source": "dst_india",
                    "category": "science",
                    "url": url,
                    "title": clean_text(entry.get("title", "")),
                    "date": parse_date(entry.get("published", "")),
                    "language": "ta",
                    "text": clean_text(text),
                    "metadata": {"type": "science_announcement", "org": "DST"},
                })
            except Exception as e:
                self.logger.debug(f"Failed: {e}")
            time.sleep(self.delay)

        self.log_stats()
