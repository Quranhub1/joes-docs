# Import audit — 2026-12-27

## Input files
- `osmosis-org-2026-12-27.xlsx`
- `osmosis-org-2026-12-27.csv`

The two uploaded formats represent the same export. The workbook contains one worksheet, 10 rows, and 31 columns. The canonical repository output is CSV; the Excel workbook is not required for subsequent processing.

## Imported catalogue
- Rows imported: 10
- Distinct topic URLs: 10
- Distinct topics: 10
- Canonical output: `data/processed/osmosis-topics.csv`
- Metadata retained: topic title, source URL, video duration, normalized category, source breadcrumb, export date, and quality flags.
- Descriptions, transcript excerpts, image URLs, and external-reference text are not republished in this public repository.

## Data-quality findings
1. The Osteomyelitis row has `data = Osteomyelitis` and an Osteomyelitis page URL, but the separate `title` column and description refer to Ankylosing spondylitis. The canonical topic label was taken from the row's topic field and page URL; the conflicting description was excluded.
2. The Antiphospholipid syndrome description discusses plasma-cell disorders rather than the named topic. It was excluded and flagged.
3. Transcript fields are excerpts or timestamp fragments, not complete transcripts. They were not imported.
4. Several category and breadcrumb fields were concatenated by the source export. The catalogue retains a normalized high-level category and a readable breadcrumb.
5. The uploaded export has 10 rows and 10 unique topic URLs; it does not establish that the full Osmosis catalogue has been collected.

## Validation policy
- Validate the canonical CSV with `python scripts/validate_topics.py`.
- Do not silently repair conflicting source fields.
- Keep source URLs as references to the original pages.
- Treat all medical descriptions and learning content as unverified until reviewed against reliable medical references.
- Add original Joes Docs educational content in separate files with its own references and review status.
