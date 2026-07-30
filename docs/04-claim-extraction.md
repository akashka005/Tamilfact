# Claim Extraction

Claims are extracted using a hybrid rule-based pipeline.

Stages include:

- Sentence length filtering
- Tamil language validation
- Question removal
- Opinion removal
- Factual verb detection
- Numeric evidence detection
- Entity detection
- Duplicate removal

Each extracted claim stores:

- Subject
- Predicate
- Object
- Entities
- Evidence
- Source
- Confidence
- Quality score
