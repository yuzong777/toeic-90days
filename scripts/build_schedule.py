import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

PHASE_INFO = {
    1: {"name": "第一階段：職場基礎打底期", "target": "穩固 650+ 核心實力", "weeks": "第 1～4 週 (Day 01-28)"},
    2: {"name": "第二階段：商務核心進階期", "target": "突破 750+ 實戰門檻", "weeks": "第 5～8 週 (Day 29-56)"},
    3: {"name": "第三階段：金色證書突破期", "target": "衝刺 800～860+ 高分", "weeks": "第 9～12 週 (Day 57-84)"},
    4: {"name": "考前黃金衝刺週", "target": "必考慣用語 120 + 全科總驗收", "weeks": "最後 6 天 (Day 85-90)"},
}

SPRINT_FOCUS = [
    ("會議決策慣用語 × 詞性時態秒殺總複習", ["g01", "g05", "g09", "g10"], ["l01", "l04"]),
    ("營運專案慣用語 × 分詞與介系詞 to 大魔王複習", ["g13", "g15", "g17", "g20"], ["l05", "l07"]),
    ("銷售物流慣用語 × 商務假設語氣與倒裝句複習", ["g25", "g26", "g28", "g31"], ["l09", "l10"]),
    ("財務合約慣用語 × Part 2 間接回答與近音陷阱總整理", ["g22", "g23", "g29", "g32"], ["l11", "l13", "l14"]),
    ("人事差旅慣用語 × Part 3/4 同義改寫與圖表題複習", ["g33", "g34", "g35"], ["l17", "l19", "l20"]),
    ("高分同義片語 × 金色證書終極全科模擬驗收", ["g27", "g30", "g36"], ["l22", "l24"]),
]

def build_schedule():
    with open(os.path.join(DATA_DIR, "vocab_units.json"), "r", encoding="utf-8") as f:
        vocab_map = {u["unit_id"]: u for u in json.load(f)}
    with open(os.path.join(DATA_DIR, "grammar_units.json"), "r", encoding="utf-8") as f:
        grammar_map = {u["unit_id"]: u for u in json.load(f)}
    with open(os.path.join(DATA_DIR, "listening_units.json"), "r", encoding="utf-8") as f:
        listening_map = {u["lab_id"]: u for u in json.load(f)}

    days = []

    # Weeks 1 to 12 (Days 1 to 84)
    for w in range(1, 13):
        phase = 1 if w <= 4 else (2 if w <= 8 else 3)
        v_base = (w - 1) * 5
        g_base = (w - 1) * 3
        l_base = (w - 1) * 2

        week_vocab_ids = [f"v{v_base + i:02d}" for i in range(1, 6)]
        week_grammar_ids = [f"g{g_base + i:02d}" for i in range(1, 4)]
        week_listening_ids = [f"l{l_base + i:02d}" for i in range(1, 3)]

        # Days 1-5 of the week
        pattern = [
            (1, "vocab_grammar", week_vocab_ids[0], week_grammar_ids[0], None),
            (2, "vocab_listening", week_vocab_ids[1], None, week_listening_ids[0]),
            (3, "vocab_grammar", week_vocab_ids[2], week_grammar_ids[1], None),
            (4, "vocab_listening", week_vocab_ids[3], None, week_listening_ids[1]),
            (5, "vocab_grammar", week_vocab_ids[4], week_grammar_ids[2], None),
        ]

        for dow, dtype, vid, gid, lid in pattern:
            day_num = (w - 1) * 7 + dow
            v_title = vocab_map[vid]["title_zh"]
            if gid:
                sub_title = grammar_map[gid]["title"]
                summary = f"單字：{v_title} (20字) ＋ 文法：{sub_title}"
            else:
                sub_title = listening_map[lid]["title"]
                summary = f"單字：{v_title} (20字) ＋ 聽力：{sub_title}"

            days.append({
                "day": day_num,
                "week": w,
                "day_of_week": dow,
                "phase": phase,
                "phase_name": PHASE_INFO[phase]["name"],
                "type": dtype,
                "type_label": "單字 ＋ 文法秒殺" if dtype == "vocab_grammar" else "單字 ＋ 聽力盲聽",
                "estimated_minutes": 35,
                "title": f"Day {day_num:02d}｜{v_title}",
                "summary": summary,
                "vocab_unit_id": vid,
                "grammar_unit_id": gid,
                "listening_lab_id": lid,
                "review_vocab_ids": [],
                "review_grammar_ids": [],
                "review_listening_ids": [],
            })

        # Day 6 of the week: Weekly Comprehensive Review & Mini Mock
        day6_num = (w - 1) * 7 + 6
        days.append({
            "day": day6_num,
            "week": w,
            "day_of_week": 6,
            "phase": phase,
            "phase_name": PHASE_INFO[phase]["name"],
            "type": "weekly_review",
            "type_label": f"第 {w} 週綜合驗收週考",
            "estimated_minutes": 35,
            "title": f"Day {day6_num:02d}｜第 {w} 週三合一週考驗收 (100單字 + 文法 + 聽力)",
            "summary": f"驗收第 {w} 週 100 個主題單字、3 個核心文法與 2 組多國口音聽力模擬測驗",
            "vocab_unit_id": None,
            "grammar_unit_id": None,
            "listening_lab_id": None,
            "review_vocab_ids": week_vocab_ids,
            "review_grammar_ids": week_grammar_ids,
            "review_listening_ids": week_listening_ids,
        })

        # Day 7 of the week: Buffer & Weakness Clearing Day
        day7_num = (w - 1) * 7 + 7
        days.append({
            "day": day7_num,
            "week": w,
            "day_of_week": 7,
            "phase": phase,
            "phase_name": PHASE_INFO[phase]["name"],
            "type": "buffer_day",
            "type_label": "彈性緩衝 ＆ 錯題掃除日",
            "estimated_minutes": 25,
            "title": f"Day {day7_num:02d}｜第 {w} 週彈性緩衝與三科弱點掃除",
            "summary": "無新進度壓力！補齊本週未完成單元，並前往「弱點錯題本」消滅待複習單字與常錯題",
            "vocab_unit_id": None,
            "grammar_unit_id": None,
            "listening_lab_id": None,
            "review_vocab_ids": week_vocab_ids,
            "review_grammar_ids": week_grammar_ids,
            "review_listening_ids": week_listening_ids,
        })

    # Days 85 to 90: Final 6-Day Golden Sprint
    for s_idx in range(6):
        day_num = 85 + s_idx
        vid = f"v{61 + s_idx:02d}"
        v_title = vocab_map[vid]["title_zh"]
        focus_title, rev_g, rev_l = SPRINT_FOCUS[s_idx]

        days.append({
            "day": day_num,
            "week": 13,
            "day_of_week": s_idx + 1,
            "phase": 4,
            "phase_name": PHASE_INFO[4]["name"],
            "type": "final_sprint",
            "type_label": "考前黃金衝刺",
            "estimated_minutes": 40,
            "title": f"Day {day_num:02d}｜{v_title}",
            "summary": f"必考商務慣用語 20 組 ＋ {focus_title}",
            "vocab_unit_id": vid,
            "grammar_unit_id": rev_g[0],
            "listening_lab_id": rev_l[0],
            "review_vocab_ids": [vid],
            "review_grammar_ids": rev_g,
            "review_listening_ids": rev_l,
        })

    curriculum = {
        "metadata": {
            "title": "新制多益 90 天全方位備考計畫（單字 × 文法 × 聽力）",
            "target_score": "750 - 860+ (金色證書)",
            "daily_minutes": "30 - 40 分鐘",
            "total_days": 90,
            "total_vocab_items": 1320,
            "total_grammar_units": 36,
            "total_listening_labs": 24,
            "phases": PHASE_INFO,
        },
        "days": days,
    }

    curr_path = os.path.join(DATA_DIR, "curriculum_90days.json")
    with open(curr_path, "w", encoding="utf-8") as f:
        json.dump(curriculum, f, ensure_ascii=False, indent=2)

    prog_path = os.path.join(DATA_DIR, "progress.json")
    if not os.path.exists(prog_path):
        initial_progress = {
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
        with open(prog_path, "w", encoding="utf-8") as f:
            json.dump(initial_progress, f, ensure_ascii=False, indent=2)

    print(f"Generated 90-day curriculum ({len(days)} days) -> {curr_path}")
    print(f"Initialized shared progress file -> {prog_path}")

if __name__ == "__main__":
    build_schedule()
