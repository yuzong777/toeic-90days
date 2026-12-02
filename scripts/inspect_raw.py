import json
import csv
import os

RAW_DIR = r"C:\Users\leole\.gemini\antigravity\scratch\toeic-90days\raw"

csv_path = os.path.join(RAW_DIR, "toeic_service_list.csv")
print("=== toeic_service_list.csv ===")
with open(csv_path, "r", encoding="utf-8", errors="replace") as f:
    lines = f.readlines()
    print(f"Total lines: {len(lines)}")
    for line in lines[:10]:
        print(" ", line.strip())

json_path = os.path.join(RAW_DIR, "toeic_vocabulary_tw.json")
print("\n=== toeic_vocabulary_tw.json ===")
with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"Type: {type(data)}")
if isinstance(data, list):
    print(f"Total items: {len(data)}")
    print("Sample item 0:", json.dumps(data[0], ensure_ascii=False, indent=2)[:1000])
    if len(data) > 1:
        print("Sample item 1:", json.dumps(data[1], ensure_ascii=False, indent=2)[:1000])
elif isinstance(data, dict):
    print("Keys:", list(data.keys()))
    for k in list(data.keys())[:3]:
        val = data[k]
        print(f"Key {k}: type={type(val)}, len={len(val) if hasattr(val, '__len__') else 'N/A'}")
        if isinstance(val, list) and val:
            print("Sample:", json.dumps(val[0], ensure_ascii=False, indent=2)[:1000])
