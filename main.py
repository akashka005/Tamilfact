"""
TamilFact — Main Runner
Usage:
    python main.py                         # run all enabled sources
    python main.py --source wikipedia      # single source
    python main.py --source cc100 --limit 100000
    python main.py --stats                 # doc counts
    python main.py --list                  # list all sources + status
"""

import argparse, os
from pathlib import Path
import yaml

from collectors.wikipedia    import WikipediaCollector
from collectors.wikisource   import WikisourceCollector
from collectors.wiktionary   import WiktionaryCollector
from collectors.rss          import RSSCollector
from collectors.html         import (
    DinalmarCollector, DinathanthiCollector, DinmaniCollector,
    OneIndiaTamilCollector, PuthiyaThalaimuraiCollector,
)
from collectors.government   import (
    PIBCollector, DataGovCollector, TNGovCollector, ElectionCommissionCollector,
)
from collectors.education    import (
    TamilVirtualAcademyCollector, TNTextbookCollector, NCERTTamilCollector,
)
from collectors.health_science import (
    WHOTamilCollector, MoHFWCollector, UNICEFTamilCollector,
    ISROCollector, VigyanPrasarCollector, DSTCollector,
)
from collectors.datasets import DatasetCollector

# RSS feed URLs for sources that use RSSCollector
RSS_FEEDS = {
    "bbc_tamil":          "https://feeds.bbci.co.uk/tamil/rss.xml",
    "hindu_tamil":        "https://www.thehindu.com/news/national/tamil-nadu/?service=rss",
    "news18_tamil":       "https://tamil.news18.com/feed/",
    "puthiya_thalaimurai":"https://www.puthiyathalaimurai.com/feed/",
}

DATASET_NAMES = {"ai4bharat", "indiccorp", "oscar", "cc100", "flores", "wikiann"}


def build_collector(name: str, cfg: dict):
    # Category 1 — Encyclopedias
    if name == "wikipedia":             return WikipediaCollector()
    if name == "wikipedia":             return WikipediaCollector()
    if name == "wikipedia_dump":
        from collectors.wikipedia import WikipediaDumpCollector
        return WikipediaDumpCollector()
    if name == "wikisource":            return WikisourceCollector()
    if name == "wiktionary":            return WiktionaryCollector()
    # Category 2 — News (RSS)
    if name in RSS_FEEDS:
        return RSSCollector(name, RSS_FEEDS[name], category="news")

    # Category 2 — News (HTML)
    if name == "dinamalar":             return DinalmarCollector()
    if name == "dinathanthi":           return DinathanthiCollector()
    if name == "dinamani":              return DinmaniCollector()
    if name == "oneindia_tamil":        return OneIndiaTamilCollector()

    # Category 3 — Government
    if name == "pib_tamil":             return PIBCollector()
    if name == "data_gov_in":
        key = os.environ.get("DATA_GOV_API_KEY", "")
        if not key:
            raise ValueError("Set DATA_GOV_API_KEY env var first")
        return DataGovCollector(api_key=key)
    if name == "tn_government":         return TNGovCollector()
    if name == "election_commission":   return ElectionCommissionCollector()

    # Category 4 — Education
    if name == "tamil_virtual_academy": return TamilVirtualAcademyCollector()
    if name == "tn_textbooks":          return TNTextbookCollector()
    if name == "ncert_tamil":           return NCERTTamilCollector()

    # Category 5 — Health
    if name == "who_tamil":             return WHOTamilCollector()
    if name == "mohfw_tamil":           return MoHFWCollector()
    if name == "unicef_tamil":          return UNICEFTamilCollector()

    # Category 6 — Science
    if name == "isro":                  return ISROCollector()
    if name == "vigyan_prasar":         return VigyanPrasarCollector()
    if name == "dst_india":             return DSTCollector()

    # Category 7 — Existing Datasets
    if name in DATASET_NAMES:           return DatasetCollector(name)

    raise NotImplementedError(f"No collector implemented for: '{name}'")


# ── Stats ──────────────────────────────────────────────────────────

CATEGORY_MAP = {
    "wikipedia": "1 — Encyclopedia", "wikisource": "1 — Encyclopedia", "wiktionary": "1 — Encyclopedia",
    "bbc_tamil": "2 — News", "hindu_tamil": "2 — News", "news18_tamil": "2 — News",
    "dinamalar": "2 — News", "dinathanthi": "2 — News", "dinamani": "2 — News",
    "puthiya_thalaimurai": "2 — News", "oneindia_tamil": "2 — News",
    "pib_tamil": "3 — Government", "data_gov_in": "3 — Government",
    "tn_government": "3 — Government", "election_commission": "3 — Government",
    "tamil_virtual_academy": "4 — Education", "tn_textbooks": "4 — Education", "ncert_tamil": "4 — Education",
    "who_tamil": "5 — Health", "mohfw_tamil": "5 — Health", "unicef_tamil": "5 — Health",
    "isro": "6 — Science", "vigyan_prasar": "6 — Science", "dst_india": "6 — Science",
    "ai4bharat": "7 — Datasets", "indiccorp": "7 — Datasets", "flores": "7 — Datasets",
    "wikiann": "7 — Datasets", "oscar": "7 — Datasets", "cc100": "7 — Datasets",
}

def show_stats():
    raw = Path("raw")
    if not raw.exists():
        print("No raw/ directory yet. Run a collector first."); return

    by_cat, total = {}, 0
    for d in sorted(raw.iterdir()):
        if not d.is_dir() or d.name.startswith("_"): continue
        count = len(list(d.glob("*.json")))
        if count == 0: continue
        total += count
        cat = CATEGORY_MAP.get(d.name, "Other")
        by_cat.setdefault(cat, []).append((d.name, count))

    print("\n── TamilFact Collection Stats ──")
    for cat in sorted(by_cat):
        print(f"\n  [{cat}]")
        for name, count in by_cat[cat]:
            print(f"    {name:<30} {count:>8,} docs")
    print(f"\n  {'TOTAL':<30} {total:>8,} docs\n")


def list_sources():
    with open("configs/sources.yaml") as f:
        cfg = yaml.safe_load(f)
    cats = {}
    for name, s in cfg["sources"].items():
        cat = CATEGORY_MAP.get(name, "Other")
        cats.setdefault(cat, []).append((name, s))

    print("\n── TamilFact Source Registry ──")
    for cat in sorted(cats):
        print(f"\n  [{cat}]")
        for name, s in cats[cat]:
            status = "✅" if s.get("enabled") else "⬜"
            trust  = "★" * s.get("trust", 0)
            prio   = s.get("priority", "?")
            note   = f"  # {s['note']}" if s.get("note") else ""
            print(f"    {status} {prio}  {trust:<5}  {name}{note}")
    print()


# ── Main ───────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="TamilFact Data Collector")
    parser.add_argument("--source", type=str,  default=None)
    parser.add_argument("--limit",  type=int,  default=None)
    parser.add_argument("--stats",  action="store_true")
    parser.add_argument("--list",   action="store_true")
    args = parser.parse_args()

    if args.stats: show_stats(); return
    if args.list:  list_sources(); return

    with open("configs/sources.yaml") as f:
        config = yaml.safe_load(f)
    sources = config["sources"]

    if args.source:
        if args.source not in sources:
            print(f"Unknown: {args.source}. Run --list to see all sources.")
            return
        sources = {args.source: {**sources[args.source], "enabled": True}}

    for name, cfg in sources.items():
        if not cfg.get("enabled", False):
            continue
        print(f"\n── [{name}] ──")
        try:
            collector = build_collector(name, cfg)
            collector.collect(limit=args.limit)
        except (NotImplementedError, ValueError) as e:
            print(f"  SKIP: {e}")
        except Exception as e:
            print(f"  ERROR: {e}")

    print()
    show_stats()

if __name__ == "__main__":
    main()
