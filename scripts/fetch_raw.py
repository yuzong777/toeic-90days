import os
import urllib.request
import ssl

RAW_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raw")
os.makedirs(RAW_DIR, exist_ok=True)

SOURCES = {
    "toeic_service_list.csv": "https://raw.githubusercontent.com/TKomi/FlashCard-Data/master/toeic_service_list.csv",
    "toeic_vocabulary_tw.json": "https://huggingface.co/datasets/kknono668/toeic-vocab-tw/resolve/main/toeic_vocabulary.json",
}

ctx = ssl.create_default_context()

for filename, url in SOURCES.items():
    dest = os.path.join(RAW_DIR, filename)
    print(f"Downloading {filename} from {url} ...")
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
            data = resp.read()
        with open(dest, "wb") as f:
            f.write(data)
        print(f"Saved {dest} ({len(data)} bytes)")
    except Exception as e:
        print(f"Failed to download {filename}: {e}")
