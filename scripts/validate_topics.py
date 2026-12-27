#!/usr/bin/env python3
"""Validate the canonical CSV topic catalogue."""
import csv, re, sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "data/processed/osmosis-topics.csv")
required = {"id", "title", "url", "video_duration", "category", "breadcrumb", "source_export_date", "quality_flags"}
errors = []
with path.open(newline="", encoding="utf-8-sig") as source:
    reader = csv.DictReader(source)
    fields = set(reader.fieldnames or [])
    missing = required - fields
    if missing:
        errors.append("Missing CSV columns: " + ", ".join(sorted(missing)))
    rows = list(reader)

ids = [r.get("id", "") for r in rows]
urls = [r.get("url", "") for r in rows]
if len(ids) != len(set(ids)):
    errors.append("Duplicate topic IDs found.")
if len(urls) != len(set(urls)):
    errors.append("Duplicate source URLs found.")

for number, row in enumerate(rows, 2):
    for field in ("id", "title", "url", "category", "source_export_date"):
        if not (row.get(field) or "").strip():
            errors.append("Row %d: missing %s." % (number, field))
    url = (row.get("url") or "").strip()
    if url and not url.startswith("https://"):
        errors.append("Row %d: URL must use HTTPS." % number)
    duration = (row.get("video_duration") or "").strip()
    if duration and not re.fullmatch(r"\d{2}:\d{2}", duration):
        errors.append("Row %d: invalid video_duration." % number)
    topic_id = (row.get("id") or "").strip()
    if topic_id and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", topic_id):
        errors.append("Row %d: invalid topic ID." % number)

if errors:
    print("\n".join(errors))
    raise SystemExit(1)
print("OK: %d topics; %d unique URLs; CSV schema valid." % (len(rows), len(set(urls))))
