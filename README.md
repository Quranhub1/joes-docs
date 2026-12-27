# Joes Docs

A structured medical learning and research repository. The project separates source cataloguing from independently authored educational material.

## Repository principles
- Preserve provenance: record source URLs and export dates.
- Do not treat scraped descriptions, partial transcripts, or third-party questions as original Joes Docs content.
- Public catalogue files contain metadata only. Protected Osmosis learning content is not republished here.
- Medical content authored for Joes Docs must include references, a review date, and an explicit review status.
- Flag conflicting source fields instead of silently correcting them.

## Current import
The 2026-12-27 Osmosis export supplied to this project contains 10 rows and 10 distinct topic URLs. The normalized metadata index is in [data/processed/osmosis-topics.json](data/processed/osmosis-topics.json) and [CSV](data/processed/osmosis-topics.csv). Findings are documented in [the import audit](data/reports/import-audit-2026-12-27.md).

## Structure
- `data/processed/`: normalized source metadata.
- `data/reports/`: import and validation reports.
- `schemas/`: machine-readable data contracts.
- `scripts/`: repeatable import and validation utilities.
- `osmosis/`: topic catalogue, templates, and source-navigation notes.
- `medical/`: original Joes Docs medical learning resources, organized by specialty.

## Run the importer
```bash
python -m pip install pandas openpyxl
python scripts/import_osmosis_export.py osmosis-org-2026-12-27.xlsx
python scripts/validate_topics.py
```

The importer emits metadata only. It intentionally excludes source descriptions, transcript excerpts, image URLs, and question-bank material from public outputs.

## Status
This is an initial 10-record import, not a complete Osmosis catalogue or a clinically validated medical reference library.
