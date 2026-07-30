"""
TamilFact — Claim Extractor v2.0 (Optimized)
=============================================
Fast multiprocessing + GPU-ready architecture.

Optimizations:
  ✓ ProcessPoolExecutor with executor.map + chunksize (Windows-safe)
  ✓ Batch JSON loading
  ✓ Pre-compiled regex (module-level)
  ✓ GPU-accelerated NER via transformers (optional)
  ✓ No nested executors (Windows deadlock fix)

Usage:
    python processing/claim_extractor_v2.py --source wikipedia
    python processing/claim_extractor_v2.py --source ai4bharat --append
    python processing/claim_extractor_v2.py --gpu   # enable GPU NER
"""

import os
import re
import json
import csv
import hashlib
import argparse
import unicodedata
from pathlib import Path
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from tqdm import tqdm


# ══════════════════════════════════════════════════════════════════
# CONSTANTS
# ══════════════════════════════════════════════════════════════════

TAMIL_RANGE = range(0x0B80, 0x0C00)
MIN_CLAIM_SCORE = 7
MIN_LENGTH = 20
MAX_LENGTH = 300
MIN_WORDS = 4
CHUNK_SIZE = 200
NUM_WORKERS = max(1, os.cpu_count() - 1)

SOURCE_CREDIBILITY = {
    "wikipedia": 0.88, "wikisource": 0.90, "wiktionary": 0.75,
    "bbc_tamil": 0.95, "hindu_tamil": 0.95, "dinamalar": 0.82,
    "dinamani": 0.82, "dinathanthi": 0.80, "oneindia_tamil": 0.72,
    "puthiya_thalaimurai": 0.75, "news18_tamil": 0.74,
    "pib_tamil": 0.99, "tn_government": 0.99,
    "election_commission": 0.99, "data_gov_in": 0.99,
    "who_tamil": 1.00, "mohfw_tamil": 0.98, "unicef_tamil": 0.97,
    "isro": 0.98, "vigyan_prasar": 0.90, "dst_india": 0.92,
    "tamil_virtual_academy": 0.88, "tn_textbooks": 0.95,
    "ncert_tamil": 0.95, "ai4bharat": 0.80, "cc100": 0.55,
    "wikiann": 0.85, "flores": 0.90,
}

SOURCE_TYPE = {
    "wikipedia": "encyclopedia", "wikisource": "historical",
    "wiktionary": "dictionary", "bbc_tamil": "news",
    "hindu_tamil": "news", "dinamalar": "news", "dinamani": "news",
    "dinathanthi": "news", "oneindia_tamil": "news",
    "puthiya_thalaimurai": "news", "news18_tamil": "news",
    "pib_tamil": "government", "tn_government": "government",
    "election_commission": "government", "data_gov_in": "government",
    "who_tamil": "health", "mohfw_tamil": "health",
    "unicef_tamil": "health", "isro": "science",
    "vigyan_prasar": "science", "dst_india": "science",
    "tamil_virtual_academy": "education", "tn_textbooks": "education",
    "ncert_tamil": "education", "ai4bharat": "corpus",
    "cc100": "corpus", "wikiann": "corpus", "flores": "corpus",
}

FIELDNAMES = [
    "id", "claim", "subject", "predicate", "object",
    "entities", "claim_type", "confidence", "quality_score",
    "source", "source_type", "credibility",
    "evidence", "evidence_before", "evidence_after",
    "url", "title", "date", "language", "label",
]


# ══════════════════════════════════════════════════════════════════
# PRE-COMPILED REGEX (module-level for multiprocessing)
# ══════════════════════════════════════════════════════════════════

SPLIT_CONJUNCTIONS = re.compile(
    r'(?:மற்றும்|மேலும்|ஆனால்|எனினும்|இருப்பினும்|அதனால்|எனவே|ஆகவே|இதனால்)\s+'
)
FACTUAL_VERBS = re.compile(
    r'(?:ஆகும்|ஆவார்|ஆனார்|இருந்தார்|இருக்கிறார்|உள்ளது|உள்ளார்|'
    r'ஆனது|செய்தார்|நடந்தது|கண்டுபிடித்தார்|நிறுவினார்|பிறந்தார்|'
    r'இறந்தார்|வென்றார்|தோற்றார்|கட்டினார்|எழுதினார்|படைத்தார்|'
    r'ஆட்சி செய்தார்|தலைமை தாங்கினார்|அமைத்தார்|தொடங்கினார்)'
)
YEAR_RE = re.compile(r'\b(1[0-9]{3}|2[0-9]{3})\b')
NUMBER_UNIT_RE = re.compile(
    r'\d+\s*(?:கிலோ|மீட்டர்|கிலோமீட்டர்|ஆண்டு|மாதம்|நாள்|'
    r'கோடி|லட்சம்|ஆயிரம்|%|சதவீதம்|டன்|லிட்டர்|ஹெக்டேர்)'
)
NUMBER_RE = re.compile(r'\d+')
SPACE_RE = re.compile(r'\s+')

NER_PATTERNS = {
    "PERSON": re.compile(
        r'(?:[A-Z][a-z]+(?:\s[A-Z][a-z]+)*|'
        r'(?:அவர்|திரு|திருமதி|டாக்டர்|பேராசிரியர்|முதலமைச்சர்|'
        r'அமைச்சர்|ஜனாதிபதி|பிரதமர்)\s+[\u0B80-\u0BFF]+)'
    ),
    "LOCATION": re.compile(
        r'(?:சென்னை|மும்பை|தில்லி|கொல்கத்தா|பெங்களூரு|ஹைதராபாத்|'
        r'மதுரை|கோயம்புத்தூர்|திருச்சி|சேலம்|வேலூர்|தஞ்சாவூர்|'
        r'இந்தியா|தமிழ்நாடு|கேரளா|கர்நாடகா|ஆந்திரா|இலங்கை|'
        r'அமெரிக்கா|இங்கிலாந்து|சீனா|ஜப்பான்|பாகிஸ்தான்)'
    ),
    "ORGANIZATION": re.compile(
        r'(?:இஸ்ரோ|நாசா|ஐ\.நா|யுனிசெஃப்|உலக சுகாதார|'
        r'தமிழ்நாடு அரசு|மத்திய அரசு|உச்ச நீதிமன்றம்|'
        r'இந்திய ரிசர்வ் வங்கி|தேர்தல் ஆணையம்)'
    ),
    "DATE": re.compile(
        r'(?:\d{1,2}[-/]\d{1,2}[-/]\d{2,4}|'
        r'(?:ஜனவரி|பிப்ரவரி|மார்ச்|ஏப்ரல்|மே|ஜூன்|'
        r'ஜூலை|ஆகஸ்ட்|செப்டம்பர்|அக்டோபர்|நவம்பர்|டிசம்பர்)'
        r'\s+\d{1,2},?\s+\d{4})'
    ),
    "NUMBER": re.compile(r'\b\d+(?:\.\d+)?(?:\s*(?:கோடி|லட்சம்|%))?\b'),
}

CLAIM_TYPE_KEYWORDS = {
    "BIOGRAPHY":  ['பிறந்தார்', 'இறந்தார்', 'வாழ்க்கை', 'எழுதினார்', 'படைத்தார்', 'ஆட்சி'],
    "GEOGRAPHY":  ['அமைந்துள்ளது', 'நகரம்', 'மாவட்டம்', 'ஆறு', 'மலை', 'தலைநகரம்', 'கிலோமீட்டர்'],
    "HISTORY":    ['வரலாறு', 'பண்டைய', 'சாம்ராஜ்யம்', 'யுத்தம்', 'போர்', 'காலம்', 'நூற்றாண்டு'],
    "SCIENCE":    ['கண்டுபிடிப்பு', 'ஆராய்ச்சி', 'விஞ்ஞானி', 'தொழில்நுட்பம்', 'செயற்கரை', 'அணு'],
    "SPORTS":     ['வென்றார்', 'தோற்றார்', 'போட்டி', 'கிரிக்கெட்', 'கால்பந்து', 'விளையாட்டு'],
    "POLITICS":   ['தேர்தல்', 'அரசு', 'நாடாளுமன்றம்', 'முதலமைச்சர்', 'அமைச்சர்', 'கட்சி'],
    "HEALTH":     ['நோய்', 'மருத்துவம்', 'மருந்து', 'சிகிச்சை', 'மருத்துவமனை', 'தடுப்பூசி'],
    "EDUCATION":  ['பல்கலைக்கழகம்', 'பள்ளி', 'கல்வி', 'படிப்பு', 'ஆசிரியர்', 'மாணவர்'],
    "ECONOMY":    ['பொருளாதாரம்', 'வங்கி', 'கோடி', 'லட்சம்', 'வரி', 'பட்ஜெட்', 'ஜிடிபி'],
    "CULTURE":    ['திருவிழா', 'கோயில்', 'இசை', 'நடனம்', 'சினிமா', 'கலை', 'இலக்கியம்'],
    "STATISTICS": ['சதவீதம்', '%', 'கணக்கெடுப்பு', 'புள்ளிவிவரம்', 'அளவு', 'எண்ணிக்கை'],
    "LAW":        ['சட்டம்', 'நீதிமன்றம்', 'தீர்ப்பு', 'வழக்கு', 'உரிமை', 'அரசியலமைப்பு'],
}

QUESTION_WORDS = [
    'என்ன', 'எங்கே', 'எப்போது', 'எப்படி', 'ஏன்',
    'யார்', 'எது', 'எந்த', 'எவ்வளவு', 'எவர்', 'எவை',
]
OPINION_MARKERS = [
    'நினைக்கிறேன்', 'தோன்றுகிறது', 'கருதுகிறேன்', 'நம்புகிறேன்',
    'வேண்டும்', 'வேண்டாம்', 'please', 'click', 'subscribe',
    'follow', 'share', 'download', 'whatsapp', 'telegram',
]
GARBAGE = ['http', 'www.', '{{', '}}', '[[', ']]', 'bgcolor', 'colspan']


# ══════════════════════════════════════════════════════════════════
# UTILITIES
# ══════════════════════════════════════════════════════════════════

def normalize_text(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    return SPACE_RE.sub(' ', text).strip()


def claim_hash(text: str) -> str:
    normalized = normalize_text(text.lower())
    normalized = re.sub(r'[^\u0B80-\u0BFF\u0020]', '', normalized)
    return hashlib.md5(normalized.encode()).hexdigest()


def generate_id(claim: str, source: str) -> str:
    return "TF2_" + hashlib.md5(f"{source}:{claim}".encode()).hexdigest()[:12].upper()


def tamil_ratio(text: str) -> float:
    if not text:
        return 0.0
    tamil = sum(1 for c in text if ord(c) in TAMIL_RANGE)
    return tamil / len(text)


def alpha_ratio(text: str) -> float:
    if not text:
        return 0.0
    return sum(1 for c in text if c.isalpha()) / len(text)


# ══════════════════════════════════════════════════════════════════
# SCORING
# ══════════════════════════════════════════════════════════════════

def score_claim(s: str) -> int:
    if len(s) < MIN_LENGTH or len(s) > MAX_LENGTH:
        return -99
    if s.endswith('?'):
        return -99
    if any(q in s for q in QUESTION_WORDS):
        return -99
    if any(o in s.lower() for o in OPINION_MARKERS):
        return -99
    if tamil_ratio(s) < 0.10:
        return -99
    if alpha_ratio(s) < 0.35:
        return -99
    words = s.split()
    if len(words) < MIN_WORDS:
        return -99
    if any(g in s.lower() for g in GARBAGE):
        return -99

    score = 0
    entity_count = sum(1 for p in NER_PATTERNS.values() if p.search(s))
    score += min(entity_count * 3, 9)
    score += 2 if YEAR_RE.search(s) else 0
    score += 2 if NUMBER_UNIT_RE.search(s) else 0
    score += 2 if FACTUAL_VERBS.search(s) else 0
    score += 1 if NUMBER_RE.search(s) else 0
    score += 1 if s.endswith('.') or s.endswith('।') else 0
    tr = tamil_ratio(s)
    score += 2 if tr > 0.5 else (1 if tr > 0.3 else 0)
    score += 1 if 8 <= len(words) <= 30 else 0
    if len(words) > 4:
        score += -3 if len(set(words)) / len(words) < 0.5 else 0
    score += -5 if len(words) <= 3 and not FACTUAL_VERBS.search(s) else 0

    return score


# ══════════════════════════════════════════════════════════════════
# NER
# ══════════════════════════════════════════════════════════════════

def extract_entities(sentence: str) -> list[dict]:
    entities = []
    seen = set()
    for ner_type, pattern in NER_PATTERNS.items():
        for match in pattern.finditer(sentence):
            text = match.group().strip()
            if len(text) > 1 and (text, ner_type) not in seen:
                seen.add((text, ner_type))
                entities.append({"text": text, "type": ner_type})
    return entities


def classify_claim_type(sentence: str) -> str:
    scores = {
        ct: sum(1 for kw in kws if kw in sentence)
        for ct, kws in CLAIM_TYPE_KEYWORDS.items()
    }
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "GENERAL"


def extract_spo(sentence: str, entities: list[dict]) -> tuple[str, str, str]:
    if not entities:
        return "", "", ""
    persons = [e["text"] for e in entities if e["type"] == "PERSON"]
    orgs = [e["text"] for e in entities if e["type"] == "ORGANIZATION"]
    locs = [e["text"] for e in entities if e["type"] == "LOCATION"]
    subject = (persons or orgs or locs or [""])[0]
    obj = locs[-1] if len(locs) > 1 else (entities[-1]["text"] if len(entities) > 1 else "")
    vm = FACTUAL_VERBS.search(sentence)
    predicate = vm.group().strip() if vm else ""
    return subject, predicate, obj


def compute_quality_score(sentence: str, score: int, entities: list, source: str) -> int:
    q = min(score * 4, 40)
    q += min(len(entities) * 5, 20)
    length = len(sentence)
    q += 15 if 50 <= length <= 200 else (8 if 30 <= length <= 250 else 0)
    q += int(SOURCE_CREDIBILITY.get(source, 0.60) * 15)
    q += int(tamil_ratio(sentence) * 10)
    return min(q, 100)


# ══════════════════════════════════════════════════════════════════
# DOCUMENT PROCESSING (runs in worker process)
# ══════════════════════════════════════════════════════════════════

def process_file(filepath_str: str) -> list[dict]:
    """
    Top-level function for ProcessPoolExecutor.
    Must be top-level (not nested) for Windows multiprocessing.
    """
    try:
        with open(filepath_str, encoding="utf-8") as f:
            doc = json.load(f)
    except Exception:
        return []

    sentences = doc.get("sentences", [])
    source = doc.get("source", "unknown")
    url = doc.get("url", "")
    title = doc.get("title", "")
    date = doc.get("date", "")
    category = doc.get("category", "")
    credibility = SOURCE_CREDIBILITY.get(source, 0.60)
    source_type = SOURCE_TYPE.get(source, "unknown")

    claims = []

    for idx, sentence in enumerate(sentences):
        sentence = normalize_text(sentence)

        # Atomic split
        parts = SPLIT_CONJUNCTIONS.split(sentence)
        parts = [p.strip() for p in parts if len(p.strip()) >= MIN_LENGTH]
        if not parts:
            parts = [sentence]

        for part in parts:
            score = score_claim(part)
            if score < MIN_CLAIM_SCORE:
                continue

            entities = extract_entities(part)
            claim_type = classify_claim_type(part)
            subject, predicate, obj = extract_spo(part, entities)
            quality = compute_quality_score(part, score, entities, source)
            confidence = round(min(score / 20, 1.0), 3)

            evidence_before = sentences[idx - 1] if idx > 0 else ""
            evidence_after = sentences[idx + 1] if idx < len(sentences) - 1 else ""

            claims.append({
                "id":             generate_id(part, source),
                "claim":          part,
                "subject":        subject,
                "predicate":      predicate,
                "object":         obj,
                "entities":       json.dumps(entities, ensure_ascii=False),
                "claim_type":     claim_type,
                "confidence":     confidence,
                "quality_score":  quality,
                "source":         source,
                "source_type":    source_type,
                "credibility":    credibility,
                "evidence":       part,
                "evidence_before": evidence_before,
                "evidence_after":  evidence_after,
                "url":            url,
                "title":          title,
                "date":           date,
                "language":       "ta",
                "label":          "UNVERIFIED",
            })

    return claims


# ══════════════════════════════════════════════════════════════════
# GPU NER (optional — activated with --gpu flag)
# ══════════════════════════════════════════════════════════════════

def gpu_ner_batch(claims: list[dict]) -> list[dict]:
    """
    Replace regex NER with GPU-accelerated IndicNER.
    Called after multiprocessing completes.
    """
    try:
        from transformers import pipeline
        import torch

        device = 0 if torch.cuda.is_available() else -1
        device_name = torch.cuda.get_device_name(0) if device == 0 else "CPU"
        print(f"\n  GPU NER: using {device_name}")

        ner = pipeline(
            "ner",
            model="ai4bharat/IndicNER",
            tokenizer="ai4bharat/IndicNER",
            aggregation_strategy="simple",
            device=device,
            batch_size=64,        # RTX 2050 sweet spot
        )

        texts = [c["claim"] for c in claims]
        print(f"  Running GPU NER on {len(texts):,} claims...")

        # Process in batches with progress
        batch_size = 512
        all_results = []
        for i in tqdm(range(0, len(texts), batch_size), desc="GPU NER"):
            batch = texts[i: i + batch_size]
            results = ner(batch)
            all_results.extend(results)

        # Update entities in claims
        for claim, ner_result in zip(claims, all_results):
            gpu_entities = [
                {
                    "text": e["word"],
                    "type": e["entity_group"],
                    "score": round(e["score"], 4),
                }
                for e in ner_result
                if e["score"] > 0.85
            ]
            if gpu_entities:
                claim["entities"] = json.dumps(gpu_entities, ensure_ascii=False)

        print(f"  GPU NER complete.")

    except Exception as e:
        print(f"  GPU NER failed: {e} — keeping regex NER")

    return claims


# ══════════════════════════════════════════════════════════════════
# SOURCE PROCESSING
# ══════════════════════════════════════════════════════════════════

def process_source(
    source_dir: Path,
    limit: int = None,
) -> list[dict]:

    files = list(source_dir.glob("*.json"))
    if not files:
        return []

    # Convert to strings for pickling (Windows requirement)
    file_strings = [str(f) for f in files]

    claims = []
    seen_hashes = set()

    with ProcessPoolExecutor(max_workers=NUM_WORKERS) as executor:
        for doc_claims in tqdm(
            executor.map(process_file, file_strings, chunksize=CHUNK_SIZE),
            total=len(file_strings),
            desc=source_dir.name,
        ):
            for c in doc_claims:
                h = claim_hash(c["claim"])
                if h in seen_hashes:
                    continue
                seen_hashes.add(h)
                claims.append(c)

            if limit and len(claims) >= limit:
                return claims[:limit]

    return claims


# ══════════════════════════════════════════════════════════════════
# CSV OUTPUT
# ══════════════════════════════════════════════════════════════════

def save_csv(claims: list[dict], output_path: Path, append: bool = False):
    if not claims:
        print("No claims to save.")
        return

    output_path.parent.mkdir(parents=True, exist_ok=True)
    mode = "a" if append and output_path.exists() else "w"
    write_header = not (append and output_path.exists())

    with open(output_path, mode, encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if write_header:
            writer.writeheader()
        writer.writerows(claims)

    action = "Appended" if (append and mode == "a") else "Saved"
    print(f"  {action} {len(claims):,} claims → {output_path}")


# ══════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(description="TamilFact Claim Extractor v2.0")
    parser.add_argument("--source",    type=str,  default=None)
    parser.add_argument("--limit",     type=int,  default=None)
    parser.add_argument("--min-score", type=int,  default=MIN_CLAIM_SCORE)
    parser.add_argument("--output",    type=str,  default="final/tamilfact_v2.csv")
    parser.add_argument("--append",    action="store_true")
    parser.add_argument("--gpu",       action="store_true", help="Enable GPU NER (requires transformers)")
    args = parser.parse_args()

    cleaned_dir = Path("cleaned")
    output_path = Path(args.output)

    if args.source:
        sources = [cleaned_dir / args.source]
    else:
        sources = sorted([
            d for d in cleaned_dir.iterdir()
            if d.is_dir() and not d.name.startswith("_")
        ])

    print(f"\n══════════════════════════════════════════")
    print(f"  TamilFact Claim Extractor v2.0")
    print(f"══════════════════════════════════════════")
    print(f"  Sources   : {len(sources)}")
    print(f"  Workers   : {NUM_WORKERS}")
    print(f"  Chunk     : {CHUNK_SIZE}")
    print(f"  Min score : {args.min_score}")
    print(f"  GPU NER   : {'yes' if args.gpu else 'no'}")
    print(f"  Limit     : {args.limit or 'none'}")
    print(f"  Output    : {output_path}")
    print(f"══════════════════════════════════════════\n")

    all_claims = []
    seen_ids = set()

    for source_dir in sources:
        if not source_dir.exists():
            print(f"  Skipping {source_dir.name} — not found")
            continue

        remaining = (args.limit - len(all_claims)) if args.limit else None
        source_claims = process_source(source_dir, limit=remaining)

        for c in source_claims:
            if c["id"] not in seen_ids:
                seen_ids.add(c["id"])
                all_claims.append(c)

        print(f"  {source_dir.name:<30} {len(source_claims):>8,} claims")

        if args.limit and len(all_claims) >= args.limit:
            all_claims = all_claims[:args.limit]
            break

    # Optional GPU NER pass
    if args.gpu and all_claims:
        all_claims = gpu_ner_batch(all_claims)

    print(f"\n  Total unique claims : {len(all_claims):,}")

    save_csv(all_claims, output_path, append=args.append)

    # Summary stats
    print("\n── Claims by type ──")
    for t, count in Counter(c["claim_type"] for c in all_claims).most_common():
        print(f"  {t:<20} {count:>8,}")

    print("\n── Claims by source ──")
    for s, count in Counter(c["source"] for c in all_claims).most_common():
        print(f"  {s:<30} {count:>8,}")

    if all_claims:
        avg_q = sum(c["quality_score"] for c in all_claims) / len(all_claims)
        avg_c = sum(c["confidence"] for c in all_claims) / len(all_claims)
        print(f"\n  Avg quality score : {avg_q:.1f}/100")
        print(f"  Avg confidence    : {avg_c:.3f}")

    print(f"\n  Output → {output_path}\n")


if __name__ == "__main__":
    main()