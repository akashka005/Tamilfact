"""
HTMLCollector — for news sites with no RSS / API.
Dinamalar, Dinathanthi, Dinamani, OneIndia Tamil, etc.

Strategy:
  1. Crawl sitemap (if exists) → article URLs
  2. Fallback: crawl category/section pages → article URLs
  3. Fetch each article → trafilatura extract
"""

import time
import re
import requests
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
import trafilatura
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
from collectors.base import BaseCollector
from collectors.utils import url_to_id, clean_text, parse_date, is_tamil, is_valid_url


class HTMLCollector(BaseCollector):

    def __init__(
        self,
        source_name: str,
        base_url: str,
        section_urls: list[str],      # category/section pages to crawl
        category: str = "news",
        sitemap_url: str = None,
        delay: float = 1.5,           # polite crawl delay
        output_dir: str = "raw",
        max_articles_per_section: int = 50,
    ):
        super().__init__(source_name, output_dir)
        self.base_url = base_url.rstrip("/")
        self.section_urls = section_urls
        self.category = category
        self.sitemap_url = sitemap_url
        self.delay = delay
        self.max_per_section = max_articles_per_section
        self.session = requests.Session()
        self.session.headers["User-Agent"] = "TamilFactBot/1.0 (research)"
        self.session.verify = False
        self._seen_urls: set = set()

    def collect(self, limit=None):
        self.logger.info(f"Starting HTML collection: {self.base_url}")
        article_urls = []

        # Try sitemap first
        if self.sitemap_url:
            article_urls = self._parse_sitemap(self.sitemap_url)
            self.logger.info(f"Sitemap: {len(article_urls)} URLs")

        # Fallback: crawl sections
        if not article_urls:
            for section in self.section_urls:
                urls = self._extract_article_urls(section)
                article_urls.extend(urls[:self.max_per_section])
                self.logger.info(f"Section {section}: {len(urls)} URLs")
                time.sleep(self.delay)

        # Deduplicate
        article_urls = list(dict.fromkeys(article_urls))
        if limit:
            article_urls = article_urls[:limit]

        self.logger.info(f"Fetching {len(article_urls)} articles")
        for url in article_urls:
            try:
                doc = self._fetch_article(url)
                if doc:
                    self.save_document(doc)
            except Exception as e:
                self.logger.debug(f"Failed: {url} — {e}")
            time.sleep(self.delay)

        self.log_stats()

    # ------------------------------------------------------------------

    def _parse_sitemap(self, sitemap_url: str) -> list[str]:
        """Extract article URLs from XML sitemap."""
        try:
            resp = self.session.get(sitemap_url, timeout=15)
            soup = BeautifulSoup(resp.content, "lxml-xml")
            urls = [loc.text.strip() for loc in soup.find_all("loc")]
            # Filter to article-like URLs (heuristic: has date pattern or /article/)
            return [u for u in urls if self._looks_like_article(u)]
        except Exception as e:
            self.logger.warning(f"Sitemap failed: {e}")
            return []

    def _extract_article_urls(self, section_url: str) -> list[str]:
        """Crawl a section/category page and extract article links."""
        try:
            resp = self.session.get(section_url, timeout=15)
            soup = BeautifulSoup(resp.text, "lxml")
            links = []
            for a in soup.find_all("a", href=True):
                href = a["href"]
                full_url = urljoin(self.base_url, href)
                if self._looks_like_article(full_url) and full_url not in self._seen_urls:
                    links.append(full_url)
                    self._seen_urls.add(full_url)
            return links
        except Exception as e:
            self.logger.warning(f"Section crawl failed: {section_url} — {e}")
            return []

    def _fetch_article(self, url: str) -> dict | None:
        """Fetch and extract a single article."""
        try:
            downloaded = trafilatura.fetch_url(url)
            if not downloaded:
                return None
            text = trafilatura.extract(
                downloaded,
                include_comments=False,
                include_tables=False,
                favor_precision=True,
            )
            if not text or len(text.strip()) < 100:
                return None
            if not is_tamil(text):
                return None

            # Extract metadata
            meta = trafilatura.extract_metadata(downloaded)
            title = (meta.title or "").strip() if meta else ""
            date = parse_date((meta.date or "") if meta else "")
            author = (meta.author or "") if meta else ""

            return {
                "id": url_to_id(url),
                "source": self.source_name,
                "category": self.category,
                "url": url,
                "title": clean_text(title),
                "date": date,
                "language": "ta",
                "text": clean_text(text),
                "metadata": {"author": author, "domain": urlparse(url).netloc},
            }
        except Exception as e:
            self.logger.debug(f"Fetch failed {url}: {e}")
            return None

    def _looks_like_article(self, url: str) -> bool:
        if not is_valid_url(url):
            return False
        if urlparse(url).netloc not in self.base_url:
            return False
        patterns = [r"/\d{4}/\d{2}/",r"-\d{5,}",r"/article",r"/news/",r"/story",r"/\d+\.html",r"/ta/"]
        return any(re.search(p, url) for p in patterns)

# ── Pre-configured source subclasses ───────────────────────────────

class DinalmarCollector(HTMLCollector):
    def __init__(self, **kwargs):
        super().__init__(
            source_name="dinamalar",
            base_url="https://www.dinamalar.com",
            section_urls=[
                "https://www.dinamalar.com/news_detail.asp?cat=1",   # Tamil Nadu
                "https://www.dinamalar.com/news_detail.asp?cat=2",   # India
                "https://www.dinamalar.com/news_detail.asp?cat=3",   # World
            ],
            sitemap_url="https://www.dinamalar.com/sitemap.xml",
            category="news",
            **kwargs,
        )


class DinathanthiCollector(HTMLCollector):
    def __init__(self, **kwargs):
        super().__init__(
            source_name="dinathanthi",
            base_url="https://www.dinathanthi.com",
            section_urls=[
                "https://www.dinathanthi.com/category/tamilnadu/",
                "https://www.dinathanthi.com/category/india/",
                "https://www.dinathanthi.com/category/world/",
            ],
            sitemap_url="https://www.dinathanthi.com/sitemap_index.xml",
            category="news",
            **kwargs,
        )


class DinmaniCollector(HTMLCollector):
    def __init__(self, **kwargs):
        super().__init__(
            source_name="dinamani",
            base_url="https://www.dinamani.com",
            section_urls=[
                "https://www.dinamani.com/latest-news/",
                "https://www.dinamani.com/tamilnadu/",
                "https://www.dinamani.com/india/",
                "https://www.dinamani.com/sport/",
                "https://www.dinamani.com/business/",
                "https://www.dinamani.com/entertainment/",
            ],
            sitemap_url=None,
            category="news",
            **kwargs,
        )


class OneIndiaTamilCollector(HTMLCollector):
    def __init__(self, **kwargs):
        super().__init__(
            source_name="oneindia_tamil",
            base_url="https://tamil.oneindia.com",
            section_urls=[
                "https://tamil.oneindia.com/news/india/",
                "https://tamil.oneindia.com/news/tamilnadu/",
            ],
            category="news",
            **kwargs,
        )


class PuthiyaThalaimuraiCollector(HTMLCollector):
    def __init__(self, **kwargs):
        super().__init__(
            source_name="puthiya_thalaimurai",
            base_url="https://www.puthiyathalaimurai.com",
            section_urls=[
                "https://www.puthiyathalaimurai.com/news/tamilnadu",
                "https://www.puthiyathalaimurai.com/news/india",
            ],
            category="news",
            **kwargs,
        )
