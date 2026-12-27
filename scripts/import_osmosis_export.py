#!/usr/bin/env python3
"""Import an authorized CSV export into the metadata-only Joes Docs catalogue."""
from __future__ import annotations
import argparse, csv, re
from pathlib import Path

FIELDS = ["id", "title", "url", "video_duration", "category", "breadcrumb", "source_export_date", "quality_flags"]

def clean(value):
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()

def slug(value):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", value.lower())).strip("-")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="Source CSV export")
    parser.add_argument("--output", type=Path, default=Path("data/processed/osmosis-topics.csv"))
    parser.add_argument("--export-date", default="2026-12-27")
    args = parser.parse_args()
    with args.input.open(newline="", encoding="utf-8-sig") as source:
        rows = list(csv.DictReader(source))
    topics, seen = [], set()
    for row in rows:
        title = clean(row.get("data") or row.get("title"))
        url = clean(row.get("item_page_link"))
        if not title or not url or url in seen:
            continue
        seen.add(url)
        breadcrumb = clean(row.get("Breadcrumb_1"))
        category = ("Blood and lymphoreticular system" if "Blood and lymphoreticular system" in breadcrumb
                    else "Musculoskeletal system" if "Musculoskeletal system" in breadcrumb
                    else "Unclassified")
        flags = []
        exported_title = clean(row.get("title"))
        if exported_title and exported_title != title:
            flags.append("Title-column mismatch: exported title is '%s', topic field is '%s'." % (exported_title, title))
        topics.append({"id": slug(title), "title": title, "url": url,
                       "video_duration": clean(row.get("data2")), "category": category,
                       "breadcrumb": breadcrumb, "source_export_date": args.export_date,
                       "quality_flags": " | ".join(flags)})
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as target:
        writer = csv.DictWriter(target, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(topics)
    print("Imported %d unique topics from %d source rows into %s." % (len(topics), len(rows), args.output))

if __name__ == "__main__":
    main()
