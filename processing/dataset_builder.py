"""
TamilFact — Dataset Builder
============================
Splits claims into train/val/test + exports JSONL + metrics

Usage:
    python processing/dataset_builder.py
"""

import json
import csv
import random
from pathlib import Path
from collections import Counter
from datetime import datetime
import pandas as pd


INPUT_CSV  = Path("final/tamilfact_v2.csv")
OUTPUT_DIR = Path("final")

TRAIN_RATIO = 0.80
VAL_RATIO   = 0.10
TEST_RATIO  = 0.10
SEED        = 42


def load_claims(path: Path) -> pd.DataFrame:
    print(f"Loading {path}...")
    df = pd.read_csv(path, low_memory=False)
    print(f"  Loaded {len(df):,} claims")
    return df


def split_dataset(df: pd.DataFrame) -> tuple:
    df = df.sample(frac=1, random_state=SEED).reset_index(drop=True)
    n = len(df)
    train_end = int(n * TRAIN_RATIO)
    val_end   = int(n * (TRAIN_RATIO + VAL_RATIO))

    train = df.iloc[:train_end]
    val   = df.iloc[train_end:val_end]
    test  = df.iloc[val_end:]

    return train, val, test


def save_split_csv(df: pd.DataFrame, path: Path):
    df.to_csv(path, index=False, encoding="utf-8-sig")
    print(f"  Saved {len(df):,} rows → {path}")


def save_jsonl(df: pd.DataFrame, path: Path):
    with open(path, "w", encoding="utf-8") as f:
        for _, row in df.iterrows():
            record = row.to_dict()
            # Parse entities back to list
            try:
                record["entities"] = json.loads(record["entities"])
            except Exception:
                record["entities"] = []
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    print(f"  Saved JSONL → {path}")


def compute_metrics(df: pd.DataFrame, train, val, test) -> dict:
    return {
        "dataset": "TamilFact",
        "version": "2.0",
        "generated_at": datetime.utcnow().isoformat(),
        "total_claims": len(df),
        "splits": {
            "train": len(train),
            "val":   len(val),
            "test":  len(test),
        },
        "quality": {
            "mean":  round(df["quality_score"].mean(), 2),
            "std":   round(df["quality_score"].std(), 2),
            "min":   int(df["quality_score"].min()),
            "max":   int(df["quality_score"].max()),
            "p25":   round(df["quality_score"].quantile(0.25), 2),
            "p50":   round(df["quality_score"].quantile(0.50), 2),
            "p75":   round(df["quality_score"].quantile(0.75), 2),
        },
        "confidence": {
            "mean": round(df["confidence"].mean(), 3),
            "std":  round(df["confidence"].std(), 3),
        },
        "source_distribution": df["source"].value_counts().to_dict(),
        "claim_type_distribution": df["claim_type"].value_counts().to_dict(),
        "source_type_distribution": df["source_type"].value_counts().to_dict(),
        "language": "ta",
        "label_distribution": df["label"].value_counts().to_dict(),
        "avg_claim_length": round(df["claim"].str.len().mean(), 1),
        "avg_words_per_claim": round(df["claim"].str.split().str.len().mean(), 1),
    }


def save_source_distribution(df: pd.DataFrame, path: Path):
    dist = df.groupby("source").agg(
        claims=("id", "count"),
        avg_quality=("quality_score", "mean"),
        avg_confidence=("confidence", "mean"),
        credibility=("credibility", "first"),
        source_type=("source_type", "first"),
    ).round(3).reset_index()
    dist.to_csv(path, index=False, encoding="utf-8-sig")
    print(f"  Saved source distribution → {path}")


def save_quality_distribution(df: pd.DataFrame, path: Path):
    bins = [0, 50, 60, 70, 80, 90, 100]
    labels = ["<50", "50-60", "60-70", "70-80", "80-90", "90-100"]
    df["quality_bin"] = pd.cut(
        df["quality_score"], bins=bins, labels=labels, right=True
    )
    dist = df["quality_bin"].value_counts().sort_index().reset_index()
    dist.columns = ["quality_range", "count"]
    dist["percentage"] = (dist["count"] / len(df) * 100).round(2)
    dist.to_csv(path, index=False, encoding="utf-8-sig")
    print(f"  Saved quality distribution → {path}")


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    print("\n══════════════════════════════════════════")
    print("  TamilFact Dataset Builder")
    print("══════════════════════════════════════════\n")

    # Load
    df = load_claims(INPUT_CSV)

    # Split
    print("\nSplitting dataset...")
    train, val, test = split_dataset(df)
    print(f"  Train : {len(train):,}")
    print(f"  Val   : {len(val):,}")
    print(f"  Test  : {len(test):,}")

    # Save splits
    print("\nSaving CSV splits...")
    save_split_csv(train, OUTPUT_DIR / "train.csv")
    save_split_csv(val,   OUTPUT_DIR / "val.csv")
    save_split_csv(test,  OUTPUT_DIR / "test.csv")

    # Save full JSONL
    print("\nSaving JSONL...")
    save_jsonl(df, OUTPUT_DIR / "tamilfact_v2.jsonl")

    # Save metrics
    print("\nComputing metrics...")
    metrics = compute_metrics(df, train, val, test)
    with open(OUTPUT_DIR / "metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics, f, ensure_ascii=False, indent=2)
    print(f"  Saved metrics → {OUTPUT_DIR / 'metrics.json'}")

    # Save distributions
    print("\nSaving distributions...")
    save_source_distribution(df, OUTPUT_DIR / "source_distribution.csv")
    save_quality_distribution(df, OUTPUT_DIR / "quality_distribution.csv")

    # Print summary
    print("\n══════════════════════════════════════════")
    print("  TamilFact v2.0 — Final Summary")
    print("══════════════════════════════════════════")
    print(f"  Total claims     : {len(df):,}")
    print(f"  Train            : {len(train):,}")
    print(f"  Val              : {len(val):,}")
    print(f"  Test             : {len(test):,}")
    print(f"  Avg quality      : {df['quality_score'].mean():.1f}/100")
    print(f"  Avg confidence   : {df['confidence'].mean():.3f}")
    print(f"  Avg claim length : {df['claim'].str.len().mean():.0f} chars")
    print(f"  Languages        : Tamil (ta)")
    print(f"  Sources          : {df['source'].nunique()}")
    print(f"  Claim types      : {df['claim_type'].nunique()}")
    print("══════════════════════════════════════════")
    print("\n  Output files:")
    print(f"    final/tamilfact_v2.csv")
    print(f"    final/tamilfact_v2.jsonl")
    print(f"    final/train.csv")
    print(f"    final/val.csv")
    print(f"    final/test.csv")
    print(f"    final/metrics.json")
    print(f"    final/source_distribution.csv")
    print(f"    final/quality_distribution.csv")
    print("\n  Ready for GitHub + HuggingFace 🚀\n")


if __name__ == "__main__":
    main()