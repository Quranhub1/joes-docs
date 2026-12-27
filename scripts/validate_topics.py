#!/usr/bin/env python3
"""Validate the normalized Joes Docs topic catalogue."""
import json, re, sys
from pathlib import Path
path = Path(sys.argv[1] if len(sys.argv)>1 else "data/processed/osmosis-topics.json")
data = json.loads(path.read_text(encoding="utf-8"))
errors=[]
topics=data.get("topics", [])
ids=[t.get("id") for t in topics]
urls=[t.get("url") for t in topics]
if len(ids)!=len(set(ids)): errors.append("Duplicate topic IDs found.")
if len(urls)!=len(set(urls)): errors.append("Duplicate source URLs found.")
for i,t in enumerate(topics,1):
    for field in ("id","title","url","category","source_export_date","quality_flags"):
        if field not in t: errors.append(f"Record {i}: missing {field}.")
    if t.get("url") and not t["url"].startswith("https://"): errors.append(f"Record {i}: URL must use HTTPS.")
    if t.get("duration") and not re.fullmatch(r"\d{2}:\d{2}",t["duration"]): errors.append(f"Record {i}: invalid duration.")
if errors:
    print("\n".join(errors)); raise SystemExit(1)
print(f"OK: {len(topics)} topics; {len(set(urls))} unique URLs.")
