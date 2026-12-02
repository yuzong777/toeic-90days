import argparse
import datetime
import http.server
import json
import os
import socketserver
import threading
import webbrowser
from urllib.parse import urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
WEB_DIR = os.path.join(BASE_DIR, "web")
PROGRESS_PATH = os.path.join(DATA_DIR, "progress.json")

def load_json(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_progress():
    if not os.path.exists(PROGRESS_PATH):
        default_prog = {
            "current_day": 1,
            "streak_days": 0,
            "last_study_date": None,
            "completed_days": [],
            "word_status": {},
            "grammar_completed": [],
            "grammar_wrong_questions": [],
            "listening_completed": [],
            "listening_wrong_questions": [],
            "quiz_history": [],
        }
        save_progress(default_prog)
        return default_prog
    with open(PROGRESS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_progress(data):
    today_str = datetime.date.today().isoformat()
    last_date = data.get("last_study_date")
    if last_date != today_str:
        if last_date:
            try:
                prev = datetime.date.fromisoformat(last_date)
                diff = (datetime.date.today() - prev).days
                if diff == 1:
                    data["streak_days"] = data.get("streak_days", 0) + 1
                elif diff > 1:
                    data["streak_days"] = 1
            except ValueError:
                data["streak_days"] = 1
        else:
            data["streak_days"] = 1
        data["last_study_date"] = today_str

    tmp_path = PROGRESS_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp_path, PROGRESS_PATH)
    return data

class ToeicRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=WEB_DIR, **kwargs)

    def log_message(self, format, *args):
        # Clean concise console output
        pass

    def _send_json(self, payload, status=200):
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        parsed = urlparse(self.path)
        p = parsed.path

        try:
            if p == "/api/bundle":
                self._send_json({
                    "curriculum": load_json("curriculum_90days.json"),
                    "vocab_units": load_json("vocab_units.json"),
                    "grammar_units": load_json("grammar_units.json"),
                    "listening_units": load_json("listening_units.json"),
                    "progress": load_progress(),
                })
                return
            elif p == "/api/curriculum":
                self._send_json(load_json("curriculum_90days.json"))
                return
            elif p == "/api/vocab":
                self._send_json(load_json("vocab_units.json"))
                return
            elif p == "/api/grammar":
                self._send_json(load_json("grammar_units.json"))
                return
            elif p == "/api/listening":
                self._send_json(load_json("listening_units.json"))
                return
            elif p == "/api/progress":
                self._send_json(load_progress())
                return
        except Exception as e:
            self._send_json({"error": str(e)}, status=500)
            return

        return super().do_GET()

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/progress":
            try:
                length = int(self.headers.get("Content-Length", "0"))
                body = self.rfile.read(length).decode("utf-8")
                incoming = json.loads(body) if body else {}
                current = load_progress()
                current.update(incoming)
                saved = save_progress(current)
                self._send_json({"ok": True, "progress": saved})
            except Exception as e:
                self._send_json({"ok": False, "error": str(e)}, status=400)
            return

        self._send_json({"error": "Not found"}, status=404)

class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    allow_reuse_address = True
    daemon_threads = True

def main():
    parser = argparse.ArgumentParser(description="TOEIC 90-Day Prep Local Server")
    parser.add_argument("--port", type=int, default=8765, help="Port to listen on")
    parser.add_argument("--open", action="store_true", help="Open web browser automatically")
    args = parser.parse_args()

    url = f"http://localhost:{args.port}"
    server = ThreadedHTTPServer(("127.0.0.1", args.port), ToeicRequestHandler)
    print(f"======================================================")
    print(f"  新制多益 90 天全方位備考系統已啟動！")
    print(f"  學習網址: {url}")
    print(f"  進度檔案: {PROGRESS_PATH}")
    print(f"  (關閉此視窗或按 Ctrl+C 即可停止伺服器)")
    print(f"======================================================")

    if args.open:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n伺服器已關閉。")
        server.server_close()

if __name__ == "__main__":
    main()
