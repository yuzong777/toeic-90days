import argparse
import asyncio
import datetime
import json
import os
import random
import re
import sys
import urllib.request
import uuid

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
STATE_PATH = os.path.join(DATA_DIR, "discord_state.json")

TAIPEI_TZ = datetime.timezone(datetime.timedelta(hours=8))

VOICE_MAP = {
    "en-US": "en-US-AriaNeural",
    "en-GB": "en-GB-SoniaNeural",
    "en-AU": "en-AU-NatashaNeural",
}


def load_json(name):
    with open(os.path.join(DATA_DIR, name), "r", encoding="utf-8") as f:
        return json.load(f)


def mask_word(sentence, word):
    escaped = re.escape(word.strip())
    pat = re.compile(rf"\b{escaped}\w*", re.IGNORECASE)
    if pat.search(sentence):
        return pat.sub("_______", sentence, count=1)
    return sentence


def build_embeds_and_audio_script(day_num, pages_url=""):
    curr = load_json("curriculum_90days.json")
    vocab_map = {u["unit_id"]: u for u in load_json("vocab_units.json")}
    grammar_map = {g["unit_id"]: g for g in load_json("grammar_units.json")}
    listening_map = {l["lab_id"]: l for l in load_json("listening_units.json")}

    day_obj = next((d for d in curr["days"] if d["day"] == day_num), curr["days"][0])
    embeds = []
    quiz_questions = []
    audio_lines = []
    target_accent = "en-US"

    link_line = ""
    if pages_url:
        clean_url = pages_url.rstrip("/")
        link_line = f"📱 **[點此用手機／電腦開啟今日 3D 字卡與互動刷題網]({clean_url}/?day={day_num})**\n\n"

    # 1. Vocabulary Embed
    vid = day_obj.get("vocab_unit_id")
    if not vid and day_obj.get("review_vocab_ids"):
        vid = day_obj["review_vocab_ids"][0]

    v_unit = vocab_map.get(vid)
    if v_unit:
        words = v_unit["words"]
        lines = []
        for i, w in enumerate(words, start=1):
            badge = "🔥" if w["level"] == "800+" else ("💎" if w["level"] == "Idiom" else "•")
            short_zh = w["meaning_zh"].split("；")[0].split("，")[0][:18]
            lines.append(f"`{i:02d}.` {badge} **{w['word']}** ({w['pos']}) — {short_zh}")

        tips = [w for w in words if w.get("exam_tip")][:2]
        tip_block = ""
        if tips:
            tip_block = "\n\n**💡 今日考點秘笈**\n" + "\n".join(
                f"> **{t['word']}**：{t['exam_tip'][:95]}..." if len(t["exam_tip"]) > 95 else f"> **{t['word']}**：{t['exam_tip']}"
                for t in tips
            )

        desc = f"{link_line}**{day_obj['phase_name']}｜{day_obj['type_label']}**\n\n" + "\n".join(lines) + tip_block
        embeds.append({
            "title": f"📚 {day_obj['title']}",
            "description": desc[:4000],
            "color": 0x2563EB,
        })

        # Add top 5 words + example to audio script
        audio_lines.append(f"Welcome to Day {day_num} of your TOEIC preparation. Part one: key vocabulary.")
        for w in words[:5]:
            audio_lines.append(f"{w['word']}. {w['example_en']}")

        # Pick 2 vocab quiz questions
        rng = random.Random(day_num * 101)
        picked_v = rng.sample(words, min(2, len(words)))
        for target in picked_v:
            others = [x for x in words if x["id"] != target["id"]]
            opts = [target] + rng.sample(others, min(3, len(others)))
            rng.shuffle(opts)
            ans_idx = opts.index(target)
            ans_letter = chr(65 + ans_idx)
            quiz_questions.append({
                "tag": "單字填空",
                "stem": mask_word(target["example_en"], target["word"]),
                "options": [o["word"] for o in opts],
                "spoiler": f"✅ 正解：**({ans_letter}) {target['word']}** ({target['pos']} {target['meaning_zh']}) ｜ 句意：{target['example_zh']}",
            })

    # 2. Grammar or Listening Embed
    gid = day_obj.get("grammar_unit_id")
    if not gid and day_obj.get("review_grammar_ids"):
        gid = day_obj["review_grammar_ids"][0]

    lid = day_obj.get("listening_lab_id")
    if not lid and day_obj.get("review_listening_ids"):
        lid = day_obj["review_listening_ids"][0]

    if gid and gid in grammar_map:
        g = grammar_map[gid]
        kp_text = "\n".join(f"• {kp}" for kp in g["key_points"])
        g_desc = (
            f"**⚡ 20 秒秒殺口訣**\n{g['shortcut_rule']}\n\n"
            f"**📌 核心公式**\n{kp_text}\n\n"
            f"**⚠️ {g['common_traps']}**"
        )
        embeds.append({
            "title": f"⚡ 今日文法秒殺：{g['title']}",
            "description": g_desc[:4000],
            "color": 0xD97706,
        })
        for q in g["questions"][:2]:
            ans_letter = chr(65 + q["answer"])
            quiz_questions.append({
                "tag": "Part 5 文法秒殺",
                "stem": q["stem"],
                "options": q["options"],
                "spoiler": f"✅ 正解：**({ans_letter}) {q['options'][q['answer']]}** ｜ {q['explanation']}",
            })

    if lid and lid in listening_map:
        l = listening_map[lid]
        target_accent = l["accent"]
        l_desc = (
            f"**🎙️ 本回主打口音：{l['accent_label']}**\n\n"
            f"**🎧 聽力破題心法**\n{l['listening_tip']}\n\n"
            f"*(請搭配上方隨附的 `.mp3` 語音檔戴耳機進行下方 Part 2 盲聽自測！)*"
        )
        embeds.append({
            "title": f"🎧 多國口音聽力室：{l['title']}",
            "description": l_desc[:4000],
            "color": 0x7C3AED,
        })
        audio_lines.append("Part two: Question and Response blind listening practice.")
        for idx, p in enumerate(l["part2_drills"], start=1):
            ans_letter = chr(65 + p["answer"])
            audio_lines.append(
                f"Question {idx}. {p['question_en']} ... "
                f"A: {p['options_en'][0]} ... B: {p['options_en'][1]} ... C: {p['options_en'][2]}."
            )
            quiz_questions.append({
                "tag": f"Part 2 盲聽 ({l['accent_label']})",
                "stem": "🔒 *(盲聽題：請先聽音檔選出 A/B/C，再點開下方防雷黑條看逐字稿！)*",
                "options": ["選項 A", "選項 B", "選項 C"],
                "spoiler": (
                    f"題目：{p['question_en']} ({p['question_zh']}) ｜ "
                    f"(A) {p['options_en'][0]} / (B) {p['options_en'][1]} / (C) {p['options_en'][2]} ｜ "
                    f"✅ 正解：**({ans_letter})** — {p['explanation']}"
                ),
            })

    # If odd day had no listening lab, still add 1 Part 2 bonus question so total is ~5 questions
    if len(quiz_questions) < 5:
        bonus_lab = listening_map.get(f"l{((day_num - 1) % 24) + 1:02d}")
        if bonus_lab and bonus_lab["part2_drills"]:
            p = bonus_lab["part2_drills"][0]
            ans_letter = chr(65 + p["answer"])
            audio_lines.append(
                f"Bonus Part 2 question. {p['question_en']} ... "
                f"A: {p['options_en'][0]} ... B: {p['options_en'][1]} ... C: {p['options_en'][2]}."
            )
            quiz_questions.append({
                "tag": "Part 2 應答抽考",
                "stem": f"\"{p['question_en']}\"",
                "options": p["options_en"],
                "spoiler": f"✅ 正解：**({ans_letter})** ｜ {p['explanation']}",
            })

    # 3. Daily 5-Question Spoiler Quiz Embed
    q_blocks = []
    for qi, q in enumerate(quiz_questions[:5], start=1):
        opts_str = " ／ ".join(f"**({chr(65 + oi)})** {opt}" for oi, opt in enumerate(q["options"]))
        q_blocks.append(
            f"**Q{qi}.【{q['tag']}】** {q['stem']}\n"
            f"{opts_str}\n"
            f"👉 對答案：||{q['spoiler']}||"
        )

    embeds.append({
        "title": f"✍️ Day {day_num:02d} 隨堂 5 題小考（點擊黑條即時對答案！）",
        "description": "\n\n".join(q_blocks)[:4000],
        "color": 0x059669,
        "footer": {"text": f"新制多益 90 天全方位備考系統 • 進度 {day_num}/90 天"},
    })

    return embeds, " ... ".join(audio_lines), target_accent


async def try_synthesize_mp3(text, accent, out_path):
    try:
        import edge_tts
        voice = VOICE_MAP.get(accent, "en-US-AriaNeural")
        comm = edge_tts.Communicate(text, voice)
        await comm.save(out_path)
        return os.path.exists(out_path) and os.path.getsize(out_path) > 0
    except Exception as e:
        print(f"[Audio] edge-tts 未安裝或略過語音合成 ({e})，將以純卡片發送。")
        return False


def post_discord_webhook(webhook_url, payload_dict, mp3_path=None):
    headers = {"User-Agent": "TOEIC-90Days-Bot/1.0"}
    if mp3_path and os.path.exists(mp3_path):
        boundary = f"----ToeicBoundary{uuid.uuid4().hex}"
        headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"
        body = bytearray()

        # payload_json part
        body.extend(f"--{boundary}\r\n".encode("utf-8"))
        body.extend(b'Content-Disposition: form-data; name="payload_json"\r\n')
        body.extend(b"Content-Type: application/json; charset=utf-8\r\n\r\n")
        body.extend(json.dumps(payload_dict, ensure_ascii=False).encode("utf-8"))
        body.extend(b"\r\n")

        # file part
        filename = os.path.basename(mp3_path)
        body.extend(f"--{boundary}\r\n".encode("utf-8"))
        body.extend(f'Content-Disposition: form-data; name="files[0]"; filename="{filename}"\r\n'.encode("utf-8"))
        body.extend(b"Content-Type: audio/mpeg\r\n\r\n")
        with open(mp3_path, "rb") as f:
            body.extend(f.read())
        body.extend(f"\r\n--{boundary}--\r\n".encode("utf-8"))
        data_bytes = bytes(body)
    else:
        headers["Content-Type"] = "application/json; charset=utf-8"
        data_bytes = json.dumps(payload_dict, ensure_ascii=False).encode("utf-8")

    req = urllib.request.Request(webhook_url, data=data_bytes, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.status


def main():
    parser = argparse.ArgumentParser(description="Push Daily TOEIC Lesson to Discord Webhook")
    parser.add_argument("--day", type=int, default=0, help="Specific day (1-90), 0 = read from discord_state.json")
    parser.add_argument("--webhook", type=str, default="", help="Discord Webhook URL (or set DISCORD_WEBHOOK_URL env)")
    parser.add_argument("--pages-url", type=str, default="", help="GitHub Pages URL (or set PAGES_BASE_URL env)")
    parser.add_argument("--no-advance", action="store_true", help="Do not increment day in discord_state.json")
    parser.add_argument("--dry-run", action="store_true", help="Preview payload without sending HTTP request")
    args = parser.parse_args()

    webhook_url = (args.webhook or os.environ.get("DISCORD_WEBHOOK_URL", "")).strip()
    pages_url = (args.pages_url or os.environ.get("PAGES_BASE_URL", "")).strip()

    state = {"current_day": 1, "last_sent_date": None}
    if os.path.exists(STATE_PATH):
        with open(STATE_PATH, "r", encoding="utf-8") as f:
            state.update(json.load(f))

    day_num = args.day if 1 <= args.day <= 90 else int(state.get("current_day", 1))
    if day_num > 90:
        day_num = 90

    embeds, audio_script, accent = build_embeds_and_audio_script(day_num, pages_url)
    payload = {
        "username": "多益 90 天金色證書家教",
        "content": f"🔔 **今日多益進度送達！Day {day_num:02d} / 90**（預計花費 15～30 分鐘）",
        "embeds": embeds,
    }

    if args.dry_run:
        print(f"[DRY-RUN] Day {day_num:02d} Embeds count: {len(embeds)}")
        for i, emb in enumerate(embeds, 1):
            print(f"  Embed {i}: {emb['title']} ({len(emb['description'])} chars)")
        print(f"  Audio Accent: {accent}, Script length: {len(audio_script)} chars")
        return 0

    if not webhook_url:
        print("錯誤：未提供 DISCORD_WEBHOOK_URL！請設定環境變數或傳入 --webhook。", file=sys.stderr)
        return 1

    mp3_path = os.path.join(BASE_DIR, f"Day_{day_num:02d}_TOEIC_Audio.mp3")
    has_audio = asyncio.run(try_synthesize_mp3(audio_script, accent, mp3_path))

    try:
        status = post_discord_webhook(webhook_url, payload, mp3_path if has_audio else None)
        print(f"[DiscordPush] 成功發送 Day {day_num:02d} 至 Discord！(HTTP {status}, 附帶語音檔={has_audio})")
    finally:
        if os.path.exists(mp3_path):
            os.remove(mp3_path)

    if not args.no_advance:
        today_tpe = datetime.datetime.now(TAIPEI_TZ).strftime("%Y-%m-%d")
        state["last_sent_date"] = today_tpe
        state["current_day"] = min(90, day_num + 1)
        with open(STATE_PATH, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
        print(f"[DiscordPush] 已推進下一次推播進度為 Day {state['current_day']:02d}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
