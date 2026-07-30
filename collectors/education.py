"""
Education collectors — Tamil Virtual Academy, TN School Books, NCERT Tamil.
High trust, structured factual content. Ideal for evidence.
"""

import time
import requests
from pathlib import Path
from bs4 import BeautifulSoup

from collectors.base import BaseCollector
from collectors.pdf import PDFCollector
from collectors.utils import url_to_id, clean_text, parse_date


# ── Tamil Virtual Academy ──────────────────────────────────────────

class TamilVirtualAcademyCollector(BaseCollector):
    """
    Tamil Virtual Academy (tamilvu.org) — lessons, grammar, literature.
    Structured HTML content. No PDF needed.
    """

    BASE_URL = "https://www.tamilvu.org"

    SECTION_URLS = [
        "https://www.tamilvu.org/courses/",
        "https://www.tamilvu.org/library/",
        "https://www.tamilvu.org/ta/p000-p000-html",
    ]

    def __init__(self, output_dir="raw", delay=1.5):
        super().__init__("tamil_virtual_academy", output_dir)
        self.delay = delay
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "TamilFactBot/1.0"

    def collect(self, limit=None):
        self.logger.info("Collecting Tamil Virtual Academy content")
        article_urls = []

        for section in self.SECTION_URLS:
            links = self._extract_links(section)
            article_urls.extend(links)
            self.logger.info(f"Section {section}: {len(links)} links")
            time.sleep(self.delay)

        article_urls = list(dict.fromkeys(article_urls))
        if limit:
            article_urls = article_urls[:limit]

        for url in article_urls:
            try:
                doc = self._fetch_page(url)
                if doc:
                    self.save_document(doc)
            except Exception as e:
                self.logger.debug(f"Failed: {url} — {e}")
            time.sleep(self.delay)

        self.log_stats()

    def _extract_links(self, section_url):
        try:
            resp = self.session.get(section_url, timeout=15)
            soup = BeautifulSoup(resp.text, "lxml")
            links = []
            for a in soup.find_all("a", href=True):
                href = a["href"]
                if not href.startswith("http"):
                    href = self.BASE_URL + "/" + href.lstrip("/")
                if self.BASE_URL in href and len(href) > len(self.BASE_URL) + 5:
                    links.append(href)
            return links
        except Exception:
            return []

    def _fetch_page(self, url):
        resp = self.session.get(url, timeout=15)
        soup = BeautifulSoup(resp.text, "lxml")
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()

        title_tag = soup.find("h1") or soup.find("h2")
        title = title_tag.get_text(strip=True) if title_tag else ""
        content = soup.find("main") or soup.find("article") or soup.find("div", class_=lambda c: c and "content" in str(c).lower())
        text = (content or soup).get_text(separator="\n")

        if not text or len(text.strip()) < 100:
            return None

        return {
            "id": url_to_id(url),
            "source": "tamil_virtual_academy",
            "category": "education",
            "url": url,
            "title": clean_text(title),
            "date": "",
            "language": "ta",
            "text": clean_text(text),
            "metadata": {"type": "lesson"},
        }


# ── TN School Textbooks ────────────────────────────────────────────

class TNTextbookCollector(PDFCollector):
    """
    Tamil Nadu school textbooks from textbooksonline.tn.gov.in
    Manually curated PDF URLs — download once, extract forever.
    """

    # Curated list — add more as needed
    TEXTBOOKS = [
        {
            "url": "https://textbooksonline.tn.gov.in/Books/12/Std12-Tamil-EM.pdf",
            "title": "12th Standard Tamil",
            "date": "2023-01-01",
            "metadata": {"grade": 12, "subject": "Tamil", "board": "TN State Board"},
        },
        {
            "url": "https://textbooksonline.tn.gov.in/Books/11/Std11-Tamil-EM.pdf",
            "title": "11th Standard Tamil",
            "date": "2023-01-01",
            "metadata": {"grade": 11, "subject": "Tamil", "board": "TN State Board"},
        },
        {
            "url": "https://textbooksonline.tn.gov.in/Books/10/Std10-Tamil-EM.pdf",
            "title": "10th Standard Tamil",
            "date": "2023-01-01",
            "metadata": {"grade": 10, "subject": "Tamil", "board": "TN State Board"},
        },
        {
            "url": "https://textbooksonline.tn.gov.in/Books/10/Std10-Social-TM.pdf",
            "title": "10th Standard Social Science (Tamil Medium)",
            "date": "2023-01-01",
            "metadata": {"grade": 10, "subject": "Social Science", "board": "TN State Board"},
        },
        {
            "url": "https://textbooksonline.tn.gov.in/Books/10/Std10-Science-TM.pdf",
            "title": "10th Standard Science (Tamil Medium)",
            "date": "2023-01-01",
            "metadata": {"grade": 10, "subject": "Science", "board": "TN State Board"},
        },
        {
            "url": "https://textbooksonline.tn.gov.in/Books/9/Std9-Tamil-EM.pdf",
            "title": "9th Standard Tamil",
            "date": "2023-01-01",
            "metadata": {"grade": 9, "subject": "Tamil", "board": "TN State Board"},
        },
    ]

    def __init__(self, output_dir="raw"):
        super().__init__("tn_textbooks", category="education", output_dir=output_dir)

    def collect(self, limit=None):
        self.logger.info(f"Downloading {len(self.TEXTBOOKS)} TN textbooks")
        self.collect_from_list(self.TEXTBOOKS, limit=limit)


# ── NCERT Tamil ────────────────────────────────────────────────────

class NCERTTamilCollector(PDFCollector):
    """
    NCERT Tamil-medium textbooks from ncert.nic.in
    """

    TEXTBOOKS = [
        {
            "url": "https://ncert.nic.in/textbook/pdf/jeta1dd.zip",
            "title": "NCERT Class 10 Tamil",
            "date": "2023-01-01",
            "metadata": {"grade": 10, "subject": "Tamil", "board": "NCERT"},
        },
        {
            "url": "https://ncert.nic.in/textbook/pdf/ieta1dd.zip",
            "title": "NCERT Class 9 Tamil",
            "date": "2023-01-01",
            "metadata": {"grade": 9, "subject": "Tamil", "board": "NCERT"},
        },
    ]

    def __init__(self, output_dir="raw"):
        super().__init__("ncert_tamil", category="education", output_dir=output_dir)

    def collect(self, limit=None):
        self.logger.info(f"Downloading {len(self.TEXTBOOKS)} NCERT Tamil books")
        self.collect_from_list(self.TEXTBOOKS, limit=limit)
