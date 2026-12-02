import json
import os
import sys
import threading
import urllib.request

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)
DATA_DIR = os.path.join(BASE_DIR, "data")

import server

def verify_all():
    print("1. 驗證 90 天課表與三大題庫結構...")
    with open(os.path.join(DATA_DIR, "curriculum_90days.json"), "r", encoding="utf-8") as f:
        curr = json.load(f)
    with open(os.path.join(DATA_DIR, "vocab_units.json"), "r", encoding="utf-8") as f:
        vocab = json.load(f)
    with open(os.path.join(DATA_DIR, "grammar_units.json"), "r", encoding="utf-8") as f:
        grammar = json.load(f)
    with open(os.path.join(DATA_DIR, "listening_units.json"), "r", encoding="utf-8") as f:
        listening = json.load(f)

    assert len(curr["days"]) == 90, f"Expected 90 days, got {len(curr['days'])}"
    day_nums = [d["day"] for d in curr["days"]]
    assert day_nums == list(range(1, 91)), "Day numbering is not contiguous 1..90"

    assert len(vocab) == 66, f"Expected 66 vocab units, got {len(vocab)}"
    total_words = sum(len(u["words"]) for u in vocab)
    assert total_words == 1320, f"Expected 1320 vocab items, got {total_words}"
    for u in vocab:
        for w in u["words"]:
            assert w["word"] and w["meaning_zh"] and w["example_en"], f"Missing field in {w['id']}"

    assert len(grammar) == 36, f"Expected 36 grammar units, got {len(grammar)}"
    for g in grammar:
        assert len(g["questions"]) == 3, f"Expected 3 questions in {g['unit_id']}"
        for q in g["questions"]:
            assert 0 <= q["answer"] < len(q["options"]), f"Invalid answer index in {q['id']}"
            assert q["explanation"], f"Missing explanation in {q['id']}"

    assert len(listening) == 24, f"Expected 24 listening labs, got {len(listening)}"
    for l in listening:
        for d in l["dictations"]:
            assert d["answer"] in d["choices"], f"Dictation answer not in choices: {d['id']}"
            for c in d["choices"]:
                assert all(ord(ch) < 128 for ch in c), f"Non-ASCII char in English dictation choice {d['id']}: {c}"
        for p in l["part2_drills"]:
            assert len(p["options_en"]) == 3 and 0 <= p["answer"] < 3, f"Invalid Part 2 drill: {p['id']}"

    # Cross-reference IDs in curriculum
    v_ids = {u["unit_id"] for u in vocab}
    g_ids = {g["unit_id"] for g in grammar}
    l_ids = {l["lab_id"] for l in listening}
    for d in curr["days"]:
        if d["vocab_unit_id"]:
            assert d["vocab_unit_id"] in v_ids
        if d["grammar_unit_id"]:
            assert d["grammar_unit_id"] in g_ids
        if d["listening_lab_id"]:
            assert d["listening_lab_id"] in l_ids

    print("   [PASS] 90 天課表、1,320 個單字／慣用語、108 題文法、144 題聽力全數通過檢查！")

    print("2. 驗證本機同步伺服器 HTTP API 讀寫...")
    prog_backup_path = os.path.join(DATA_DIR, "progress.json")
    with open(prog_backup_path, "r", encoding="utf-8") as f:
        orig_prog = f.read()

    httpd = server.ThreadedHTTPServer(("127.0.0.1", 0), server.ToeicRequestHandler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()

    try:
        # Test index.html
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/") as resp:
            html = resp.read().decode("utf-8")
            assert resp.status == 200 and "新制多益 90 天全方位備考系統" in html

        # Test /api/bundle
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/bundle") as resp:
            bundle = json.loads(resp.read().decode("utf-8"))
            assert len(bundle["curriculum"]["days"]) == 90
            assert len(bundle["vocab_units"]) == 66

        # Test POST /api/progress
        test_payload = json.dumps({
            "current_day": 2,
            "completed_days": [1],
            "word_status": {"v01_w01": "mastered", "v01_w02": "learning"},
            "grammar_wrong_questions": ["g01_q1"],
        }).encode("utf-8")
        req = urllib.request.Request(
            f"http://127.0.0.1:{port}/api/progress",
            data=test_payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req) as resp:
            res_json = json.loads(resp.read().decode("utf-8"))
            assert res_json["ok"] is True
            assert res_json["progress"]["current_day"] == 2
            assert res_json["progress"]["word_status"]["v01_w01"] == "mastered"

        print("   [PASS] 靜態網頁載入、/api/bundle 讀取與 /api/progress 雙向儲存驗證成功！")
    finally:
        httpd.shutdown()
        httpd.server_close()
        # Restore clean initial progress.json
        with open(prog_backup_path, "w", encoding="utf-8") as f:
            f.write(orig_prog)

if __name__ == "__main__":
    verify_all()
