#!/usr/bin/env python3
"""Import an Osmosis-export workbook/CSV as a metadata-only Joes Docs catalogue.

This script intentionally does not copy descriptions, transcripts, images,
question-bank content, or external-reference excerpts into the public dataset.
"""
from __future__ import annotations
import argparse, csv, json, re
from pathlib import Path

def read_rows(path: Path):
    if path.suffix.lower() == ".csv":
        with path.open(newline="", encoding="utf-8-sig") as f:
            return list(csv.DictReader(f))
    try:
        import pandas as pd
    except ImportError as exc:
        raise SystemExit("Install pandas and openpyxl to read Excel: pip install pandas openpyxl") from exc
    frame = pd.read_excel(path)
    return frame.where(frame.notna(), None).to_dict(orient="records")

def clean(value):
    if value is None: return ""
    return re.sub(r"\s+", " ", str(value)).strip()

def slug(value):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", value.lower())).strip("-")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("input", type=Path)
    p.add_argument("--json", type=Path, default=Path("data/processed/osmosis-topics.json"))
    p.add_argument("--csv", type=Path, default=Path("data/processed/osmosis-topics.csv"))
    p.add_argument("--export-date", default="2026-12-27")
    args = p.parse_args()
    rows = read_rows(args.input)
    topics, seen = [], set()
    for row in rows:
        title = clean(row.get("data") or row.get("title"))
        url = clean(row.get("item_page_link"))
        if not title or not url: continue
        if url in seen: continue
        seen.add(url)
        category_raw = clean(row.get("name_2"))
        breadcrumb_raw = clean(row.get("Breadcrumb_1"))
        category = "Blood and lymphoreticular system" if "Blood and lymphoreticular system" in breadcrumb_raw else "Musculoskeletal system" if "Musculoskeletal system" in breadcrumb_raw else "Unclassified"
        flags = []
        exported_title = clean(row.get("title"))
        if exported_title and exported_title != title:
            flags.append(f"Title-column mismatch: exported title is '{exported_title}', topic field is '{title}'.")
        topics.append({
            "id": slug(title), "title": title, "url": url,
            "duration": clean(row.get("data2")) or None,
            "category": category,
            "breadcrumb": breadcrumb_raw.replace("Foundational Sciences", "Foundational Sciences").replace("Pathology", "Pathology"),
            "source_export_date": args.export_date,
            "quality_flags": flags
        })
    payload = {"dataset":"Osmosis topic catalogue export","export_date":args.export_date,
               "record_count":len(topics),"distinct_topic_urls":len(seen),
               "content_policy":"Metadata-only public index; no descriptions or transcript text.",
               "topics":topics}
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.csv.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(payload, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    fields=["id","title","url","duration","category","breadcrumb","source_export_date","quality_flags"]
    with args.csv.open("w", newline="", encoding="utf-8") as f:
        writer=csv.DictWriter(f, fieldnames=fields); writer.writeheader()
        for topic in topics:
            item={k:topic.get(k,"") for k in fields}
            item["quality_flags"]=" | ".join(topic["quality_flags"])
            writer.writerow(item)
    print(f"Imported {len(topics)} topics from {len(rows)} rows.")

if __name__ == "__main__": main()
