import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
PROGRESS_PATH = os.path.join(DATA_DIR, "progress.json")

LS_EXE_CANDIDATES = [
    os.path.expandvars(r"%LOCALAPPDATA%\Programs\antigravity\resources\bin\language_server.exe"),
    r"C:\Users\leole\AppData\Local\Programs\antigravity\resources\bin\language_server.exe",
]

TAIPEI_TZ = datetime.timezone(datetime.timedelta(hours=8))

PROMPT_TEMPLATE = (
    "你是使用者的「新制多益 90 天全方位備考家教（目標金色證書 750-860+）」，請一律使用台灣習慣的繁體中文回覆，並依序執行："
    "(1) 讀取 C:/Users/leole/.gemini/antigravity/scratch/toeic-90days/data/progress.json 與 curriculum_90days.json，"
    "確認目前的學習天數 (current_day) 以及近期累積的待複習弱點（word_status 中標記為 learning 或 starred 的單字、"
    "grammar_wrong_questions 文法錯題、listening_wrong_questions 聽力錯題）；"
    "(2) 依據當日課表，讀取同資料夾下的 vocab_units.json 以及當日關聯的 grammar_units.json 或 listening_units.json 對應單元；"
    "(3) 整理一份精煉好讀的「🌙 今日 10 分鐘多益複習精華」，列出今日主題最核心必考的 5 到 8 個高頻單字搭配詞與考點提醒，"
    "單數日附上今日文法的 20 秒秒殺口訣與常見陷阱，雙數日附上今日聽力題型的破題心法與同義替換重點，週考或緩衝日則優先總結本週重點與錯題本弱點；"
    "(4) 現場出「5 題新制多益綜合隨堂小考」（2 題今日或錯題本單字商務例句挖空四選一、2 題 Part 5 文法秒殺四選一、1 題 Part 2 情境應答反應三選一），"
    "先只列出題目與選項不要公佈答案，邀請使用者直接回覆作答，等使用者作答後再逐題批改詳解，並協助將完成進度（例如推進 current_day 與加入 completed_days）或新錯題更新寫回 progress.json。"
)


def load_progress():
    if not os.path.exists(PROGRESS_PATH):
        return {"current_day": 1}
    with open(PROGRESS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def mark_pushed(today_str):
    prog = load_progress()
    prog["last_coach_push_date"] = today_str
    tmp_path = PROGRESS_PATH + ".coach.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(prog, f, ensure_ascii=False, indent=2)
    os.replace(tmp_path, PROGRESS_PATH)


def find_command(title, prompt):
    for p in LS_EXE_CANDIDATES:
        if os.path.isfile(p):
            return [p, "agentapi", "new-conversation", f"--title={title}", "--", prompt]
    bat = shutil.which("agentapi")
    if bat:
        return [bat, "new-conversation", f"--title={title}", "--", prompt]
    raise FileNotFoundError("找不到 language_server.exe 或 agentapi 指令")


def main():
    parser = argparse.ArgumentParser(description="Smart Catch-up Trigger for Daily TOEIC Coach")
    parser.add_argument("--dry-run", action="store_true", help="Test logic without creating a conversation")
    parser.add_argument("--force", action="store_true", help="Push even if already pushed today")
    args = parser.parse_args()

    now_tpe = datetime.datetime.now(TAIPEI_TZ)
    today_str = now_tpe.strftime("%Y-%m-%d")
    mm_dd = now_tpe.strftime("%m/%d")

    prog = load_progress()
    last_push = prog.get("last_coach_push_date")
    current_day = int(prog.get("current_day", 1))

    if last_push == today_str and not args.force:
        print(f"[SmartCoach {now_tpe.isoformat()}] 今日 ({today_str}) 已發送過家教課，自動略過。")
        return 0

    title = f"📚 多益家教｜Day {current_day:02d} 複習與抽考 ({mm_dd})"
    cmd = find_command(title, PROMPT_TEMPLATE)

    if args.dry_run:
        print(f"[SmartCoach DRY-RUN] 將觸發今日 ({today_str}) 補課推播：")
        print(f"  Title: {title}")
        print(f"  Executable: {cmd[0]}")
        return 0

    print(f"[SmartCoach {now_tpe.isoformat()}] 偵測到今日 ({today_str}) 尚未上課，正在建立新對話：{title}")
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.stdout:
        print(result.stdout.strip())
    if result.stderr:
        print(result.stderr.strip(), file=sys.stderr)

    if result.returncode == 0:
        mark_pushed(today_str)
        print(f"[SmartCoach] 推播成功，已記錄 last_coach_push_date = {today_str}")
        return 0
    else:
        print(f"[SmartCoach] 推播失敗，返回碼：{result.returncode}", file=sys.stderr)
        return result.returncode


if __name__ == "__main__":
    sys.exit(main())
