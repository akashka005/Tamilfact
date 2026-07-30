"""
Shared utilities for all collectors.
"""

import hashlib
import re
import unicodedata
from datetime import datetime
from urllib.parse import urlparse


# ------------------------------------------------------------------
# ID generation
# ------------------------------------------------------------------

def generate_id(text: str) -> str:
    """Stable MD5 hash of any string — used as doc ID."""
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def url_to_id(url: str) -> str:
    """Derive a stable ID from a URL."""
    return generate_id(url.strip().lower())


# ------------------------------------------------------------------
# Text cleaning
# ------------------------------------------------------------------

def normalize_unicode(text: str) -> str:
    """NFC normalize — important for Tamil Unicode consistency."""
    return unicodedata.normalize("NFC", text)


def clean_whitespace(text: str) -> str:
    text = re.sub(r"\r\n|\r", "\n", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def clean_text(text: str) -> str:
    """Full clean pipeline."""
    text = normalize_unicode(text)
    text = clean_whitespace(text)
    return text


# ------------------------------------------------------------------
# Date parsing
# ------------------------------------------------------------------

DATE_FORMATS = [
    "%Y-%m-%dT%H:%M:%SZ",
    "%Y-%m-%dT%H:%M:%S",
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%d",
    "%d/%m/%Y",
    "%d-%m-%Y",
    "%a, %d %b %Y %H:%M:%S %z",   # RSS format
    "%a, %d %b %Y %H:%M:%S GMT",
]


def parse_date(raw: str) -> str:
    """
    Try to parse any date string → ISO 8601 (YYYY-MM-DD).
    Returns raw string if parsing fails.
    """
    if not raw:
        return ""
    raw = raw.strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(raw, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return raw  # fallback: return as-is


# ------------------------------------------------------------------
# Language detection (lightweight, no model)
# ------------------------------------------------------------------

TAMIL_UNICODE_RANGE = range(0x0B80, 0x0BFF + 1)


def is_tamil(text: str, threshold: float = 0.3) -> bool:
    """
    Returns True if >threshold fraction of chars are Tamil Unicode.
    Quick heuristic — no model needed.
    """
    if not text:
        return False
    tamil_chars = sum(1 for c in text if ord(c) in TAMIL_UNICODE_RANGE)
    return (tamil_chars / len(text)) >= threshold


# ------------------------------------------------------------------
# URL helpers
# ------------------------------------------------------------------

def get_domain(url: str) -> str:
    try:
        return urlparse(url).netloc
    except Exception:
        return ""


def is_valid_url(url: str) -> bool:
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except Exception:
        return False
