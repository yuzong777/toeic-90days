import json
from collections import Counter

json_path = r"C:\Users\leole\.gemini\antigravity\scratch\toeic-90days\raw\toeic_vocabulary_tw.json"
with open(json_path, "r", encoding="utf-8") as f:
    data = json.load(f)

print("Keys in all items:", Counter(k for item in data for k in item.keys()))
print("\nCategories:", Counter(item.get("category") for item in data).most_common(40))
print("\nStar ratings:", Counter(item.get("star_rating") for item in data))
print("\nScore ranges:", Counter(item.get("toeic_score_range") for item in data))

single_words = [x for x in data if " " not in x.get("english_word", "").strip()]
phrases = [x for x in data if " " in x.get("english_word", "").strip()]
print(f"\nSingle words: {len(single_words)}, Phrases/Idioms: {len(phrases)}")

# Sample single word
for x in single_words[:3]:
    if x.get("star_rating", 0) >= 4:
        print("\nSample 4-5 star single word:", json.dumps(x, ensure_ascii=False, indent=2)[:800])
        break
