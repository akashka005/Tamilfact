"""
Step 9 — Cleaner + Sentence Splitter (v2)

Reads raw/*.json
    ↓
Normalizes Unicode
    ↓
Removes noise
    ↓
Splits into Tamil sentences
    ↓
Filters garbage
    ↓
Saves cleaned/*.json

Features
--------
✓ Resume support
✓ Atomic writes
✓ Sentence deduplication
✓ Better statistics
✓ Parallel processing
"""

import argparse
import hashlib
import json
import os
import re
import time
import unicodedata

from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from tqdm import tqdm


# ==========================================================
# CONSTANTS
# ==========================================================

RAW_DIR = Path("raw")
CLEAN_DIR = Path("cleaned")

MIN_SENTENCE_LENGTH = 15
MAX_SENTENCE_LENGTH = 1000

MIN_WORDS = 3
TAMIL_THRESHOLD = 0.10


# ==========================================================
# REGEX
# ==========================================================

# Tamil sentence delimiters
SENTENCE_SPLIT_RE = re.compile(
    r"[।॥!?]|(?<=[^0-9])\.(?=[^0-9])"
)

# Multiple whitespace
SPACE_RE = re.compile(r"[ \t]+")

# Multiple blank lines
NEWLINE_RE = re.compile(r"\n{3,}")

# Noise removal
NOISE_PATTERNS = [

    # URLs
    re.compile(r"https?://\S+"),
    re.compile(r"www\.\S+"),

    # emails
    re.compile(r"\S+@\S+\.\S+"),

    # markdown
    re.compile(r"#{1,6}\s"),
    re.compile(r"\*{2,}"),
    re.compile(r"_{2,}"),
    re.compile(r"\[([^\]]+)\]\([^)]+\)"),

    # html
    re.compile(r"<[^>]+>"),
    re.compile(r"&[a-z]+;"),

    # wikipedia
    re.compile(r"\{\{[^}]*\}\}"),
    re.compile(r"\[\[(?:File|Image|படிமம்):[^\]]*\]\]"),
    re.compile(r"={2,}[^=]*={2,}"),
    re.compile(r"\|[^\n]*"),
    re.compile(r"thumb\|[^\]]*"),

    # IPv4
    re.compile(r"\d{1,3}(?:\.\d{1,3}){3}"),

    # Keep ASCII + Tamil + punctuation
    re.compile(
        r"[^\u0000-\u007F\u0B80-\u0BFF\u0964\u0965\s.,!?;:\-\'\"()]"
    ),
]


# ==========================================================
# TAMIL
# ==========================================================

TAMIL_RANGE = range(0x0B80, 0x0C00)


# ==========================================================
# HELPERS
# ==========================================================

def normalize(text: str) -> str:
    """Normalize Tamil Unicode."""
    return unicodedata.normalize("NFC", text)


def document_hash(text: str) -> str:
    """SHA256 hash used later for deduplication."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def atomic_write(path: Path, obj: dict):
    """
    Safe JSON write.

    Prevents corrupted JSON if interrupted.
    """

    tmp = path.with_suffix(".tmp")

    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(
            obj,
            f,
            ensure_ascii=False,
            indent=2
        )

    os.replace(tmp, path)


def is_tamil_sentence(
    text: str,
    threshold: float = TAMIL_THRESHOLD
) -> bool:

    if not text:
        return False

    text = text.strip()

    if len(text) < 10:
        return False

    tamil_chars = sum(
        1
        for c in text
        if ord(c) in TAMIL_RANGE
    )

    return (tamil_chars / len(text)) >= threshold

# ==========================================================
# TEXT CLEANING
# ==========================================================

def remove_noise(text: str) -> str:
    """
    Remove URLs, HTML, wiki markup, markdown and normalize whitespace.
    """

    if not text:
        return ""

    for pattern in NOISE_PATTERNS:
        text = pattern.sub(" ", text)

    text = SPACE_RE.sub(" ", text)
    text = NEWLINE_RE.sub("\n\n", text)

    return text.strip()


# ==========================================================
# SENTENCE SPLITTING
# ==========================================================

def split_sentences(text: str) -> list[str]:
    """
    Split Tamil text into sentences.

    Splits on:
        .
        ?
        !
        ।
        ॥

    Also respects paragraph boundaries.
    """

    sentences = []

    for paragraph in text.splitlines():

        paragraph = paragraph.strip()

        if not paragraph:
            continue

        parts = SENTENCE_SPLIT_RE.split(paragraph)

        for sentence in parts:

            sentence = sentence.strip()

            if sentence:
                sentences.append(sentence)

    return sentences


# ==========================================================
# FILTERS
# ==========================================================

def filter_sentence(sentence: str) -> bool:

    sentence = sentence.strip()

    # length
    if len(sentence) < MIN_SENTENCE_LENGTH:
        return False

    if len(sentence) > MAX_SENTENCE_LENGTH:
        return False

    # minimum words
    if len(sentence.split()) < MIN_WORDS:
        return False

    # tamil ratio
    if not is_tamil_sentence(sentence):
        return False

    # alphabet ratio
    alpha = sum(c.isalpha() for c in sentence)

    if alpha == 0:
        return False

    if alpha / len(sentence) < 0.40:
        return False

    garbage = (
        "http",
        "www.",
        "{{",
        "}}",
        "[[",
        "]]",
        "|colspan",
        "bgcolor",
        "thumb|",
    )

    lower = sentence.lower()

    if any(x in lower for x in garbage):
        return False

    return True


# ==========================================================
# DOCUMENT CLEANING
# ==========================================================

def clean_document(doc: dict) -> dict | None:

    text = doc.get("text", "")

    if not text:
        return None

    # Unicode normalization
    text = normalize(text)

    # Remove junk
    text = remove_noise(text)

    if len(text) < 20:
        return None

    # Split
    sentences = split_sentences(text)

    # Filter
    sentences = [
        s.strip()
        for s in sentences
        if filter_sentence(s)
    ]

    # Remove duplicate sentences while preserving order
    sentences = list(dict.fromkeys(sentences))

    if not sentences:
        return None

    cleaned = {

        "id": doc["id"],

        "source": doc["source"],

        "category": doc["category"],

        "url": doc.get("url", ""),

        "title": doc.get("title", ""),

        "date": doc.get("date", ""),

        "language": doc.get("language", "ta"),

        "sentences": sentences,

        "sentence_count": len(sentences),

        "metadata": {

            **doc.get("metadata", {}),

            "cleaned": True,

            "version": 2,

            "document_hash": document_hash(
                " ".join(sentences)
            ),
        },
    }

    return cleaned

# ==========================================================
# FILE PROCESSING
# ==========================================================

def process_file(filepath: Path, output_dir: Path) -> tuple[int, int]:
    """
    Process one raw JSON file.

    Returns:
        (saved, skipped)

    Features
    --------
    ✓ Resume support
    ✓ Atomic writes
    ✓ Better error handling
    """

    out_path = output_dir / filepath.name

    # ------------------------------------------
    # Resume support
    # ------------------------------------------

    if out_path.exists():
        return 0, 1

    # ------------------------------------------
    # Load JSON
    # ------------------------------------------

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            document = json.load(f)

    except Exception:
        return 0, 1

    # ------------------------------------------
    # Clean
    # ------------------------------------------

    cleaned = clean_document(document)

    if cleaned is None:
        return 0, 1

    # ------------------------------------------
    # Atomic save
    # ------------------------------------------

    try:

        atomic_write(out_path, cleaned)

        return 1, 0

    except Exception:

        try:
            tmp = out_path.with_suffix(".tmp")

            if tmp.exists():
                tmp.unlink()

        except Exception:
            pass

        return 0, 1
# ==========================================================
# SOURCE PROCESSING
# ==========================================================

def process_source(
    source_name: str,
    raw_dir: Path,
    cleaned_dir: Path,
    workers: int = 4,
):
    """
    Process every document from one source.

    Features
    --------
    ✓ Resume support
    ✓ Low memory usage
    ✓ Streaming parallel processing
    ✓ Accurate progress
    """

    source_raw = raw_dir / source_name
    source_cleaned = cleaned_dir / source_name

    source_cleaned.mkdir(
        parents=True,
        exist_ok=True
    )

    files = sorted(source_raw.glob("*.json"))

    total = len(files)

    if total == 0:
        print(f"  [{source_name}] No files found")
        return 0, 0

    print(
        f"  [{source_name}] Processing {total:,} files..."
    )

    saved = 0
    skipped = 0

    with ProcessPoolExecutor(
        max_workers=workers
    ) as executor:

        results = executor.map(

            process_file,

            files,

            [source_cleaned] * total,

            chunksize=100

        )

        for s, sk in tqdm(

            results,

            total=total,

            desc=source_name,

            unit="docs"

        ):

            saved += s
            skipped += sk

    print(
        f"  [{source_name}] "
        f"saved={saved:,} "
        f"skipped={skipped:,}"
    )

    return saved, skipped

# ==========================================================
# CLEANED DATASET REPORT
# ==========================================================

def show_cleaned_stats(cleaned_dir: Path):
    import random

    print("\n" + "=" * 75)
    print("                 TamilFact Cleaning Report")
    print("=" * 75)

    total_docs = 0
    total_sentences = 0
    total_size = 0

    print(f"  {'Source':<30} {'Docs':>8}  {'Est.Sentences':>14}  {'Size(MB)':>10}")
    print("-" * 70)

    for source_dir in sorted(cleaned_dir.iterdir()):
        if not source_dir.is_dir():
            continue

        files = list(source_dir.glob("*.json"))
        if not files:
            continue

        # Size — fast, no file reading
        size = sum(f.stat().st_size for f in files)

        # Sample 50 files to estimate sentence count
        sample = random.sample(files, min(50, len(files)))
        sample_sents = 0
        for f in sample:
            try:
                with open(f, encoding="utf-8") as fp:
                    obj = json.load(fp)
                sample_sents += obj.get("sentence_count", 0)
            except Exception:
                pass

        avg = sample_sents / len(sample) if sample else 0
        est_sents = int(avg * len(files))

        total_docs += len(files)
        total_sentences += est_sents
        total_size += size

        print(f"  {source_dir.name:<30} {len(files):>8,}  {est_sents:>14,}  {size/(1024*1024):>10.1f}")

    print("-" * 70)
    print(f"  {'TOTAL':<30} {total_docs:>8,}  {total_sentences:>14,}  {total_size/(1024**3):>9.2f}GB")
    print("=" * 75)
    print(f"\n  Docs      : {total_docs:,}")
    print(f"  Sentences : {total_sentences:,}  (estimated from 50-file sample)")
    print(f"  Size      : {total_size/(1024**3):.2f} GB")
    print("=" * 75)

# ==========================================================
# MAIN
# ==========================================================

def main():

    parser = argparse.ArgumentParser(
        description="TamilFact Cleaner + Sentence Splitter v2"
    )

    parser.add_argument(
        "--source",
        type=str,
        default=None,
        help="Process a single source"
    )

    parser.add_argument(
        "--workers",
        type=int,
        default=max(1, os.cpu_count() // 2),
        help="Parallel workers"
    )

    parser.add_argument(
        "--stats",
        action="store_true",
        help="Show cleaned dataset statistics"
    )

    args = parser.parse_args()

    CLEAN_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # ----------------------------------------------
    # Stats only
    # ----------------------------------------------

    if args.stats:

        if not CLEAN_DIR.exists():
            print("No cleaned dataset found.")
            return

        show_cleaned_stats(CLEAN_DIR)
        return

    # ----------------------------------------------
    # Sources
    # ----------------------------------------------

    if args.source:

        sources = [args.source]

    else:

        sources = sorted(
            d.name
            for d in RAW_DIR.iterdir()
            if d.is_dir() and not d.name.startswith("_")
        )

    print("\n" + "=" * 70)
    print("TamilFact Cleaner v2")
    print("=" * 70)

    print(f"Sources : {len(sources)}")
    print(f"Workers : {args.workers}")

    total_saved = 0
    total_skipped = 0

    start = time.perf_counter()

    try:

        for source in sources:

            saved, skipped = process_source(
                source_name=source,
                raw_dir=RAW_DIR,
                cleaned_dir=CLEAN_DIR,
                workers=args.workers
            )

            total_saved += saved
            total_skipped += skipped

    except KeyboardInterrupt:

        print("\n\nInterrupted by user.")
        print("Already-cleaned files are preserved.")
        print("You can safely rerun the command later.")
        return

    elapsed = time.perf_counter() - start

    print("\n" + "=" * 70)
    print("Cleaning Finished")
    print("=" * 70)

    print(f"Saved     : {total_saved:,}")
    print(f"Skipped   : {total_skipped:,}")
    print(f"Time      : {elapsed:.2f} sec")

    if elapsed > 0:

        speed = total_saved / elapsed

        print(f"Speed     : {speed:.2f} docs/sec")

    print("=" * 70)

    show_cleaned_stats(CLEAN_DIR)
    
# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":
    main()