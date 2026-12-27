# Joes Docs

Joes Docs is a structured medical learning and research library. Its human-facing content is organised as Markdown pages by medical specialty, with topic indexes and source references.

## Start here
- [Browse the medical library](library/README.md)
- [Browse the Osmosis source index](osmosis/topic-index.md)
- [Read the import audit](data/reports/import-audit-2026-12-27.md)

## Repository layout
- `library/`: human-facing topic pages organised by specialty.
- `medical/`: original Joes Docs educational notes and study resources.
- `osmosis/`: source navigation, templates, and catalogue documentation.
- `data/reports/`: import audit and data-quality reports.
- `schemas/`: data contracts.
- `scripts/`: repeatable import and validation utilities.
- `docs/`: project architecture and contributor guidance.

## Data organisation
Spreadsheet files are treated as source inputs, not as the library interface. Imported records are converted into individual Markdown topic pages and linked from the library index. The published library does not require users to browse CSV or Excel sheets.

The initial import contains 10 topic records from the 2026-12-27 export. The source catalogue was converted into specialty-organised pages. These pages preserve topic identifiers, source URLs, durations, export dates, source classification, and data-quality warnings.

## Content integrity
- Preserve source provenance and export dates.
- Flag conflicting source fields; do not silently correct them.
- Do not present partial transcript excerpts as complete transcripts.
- Do not treat third-party source material as original Joes Docs content.
- Original medical notes must include references, a review date, and a review status.
- Catalogue pages are not clinically validated medical guidance.

## Current status
The initial 10 imported topic records are organised into Markdown pages. This is a starting collection, not a complete medical reference library.
