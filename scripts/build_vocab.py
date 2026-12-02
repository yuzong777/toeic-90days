import json
import os
import re

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_PATH = os.path.join(BASE_DIR, "raw", "toeic_vocabulary_tw.json")
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# 60 Vocabulary Units across 3 Phases (20 units per phase, 20 words per unit = 1,200 words)
# Modeled after the classic 30 TOEIC themes (each split into Core & Advanced / Part 1 & Part 2)
VOCAB_THEMES_60 = [
    # === Phase 1: 職場基礎打底期 (Weeks 1-4, Units 1-20) ===
    (1, "人力資源", "雇用與徵才 (一)", "Hiring & Recruitment I", ["recruit", "applicant", "resume", "interview", "hire", "candidate", "qualify", "position", "opening", "employ"]),
    (1, "人力資源", "雇用與徵才 (二)", "Hiring & Recruitment II", ["background", "reference", "probation", "orientation", "trainee", "vacancy", "credential", "appoint", "occupation", "talent"]),
    (1, "辦公日常", "辦公室日常事務 (一)", "Office Operations I", ["schedule", "assign", "document", "folder", "stapler", "supply", "assistant", "colleague", "department", "extension"]),
    (1, "辦公日常", "辦公室日常事務 (二)", "Office Operations II", ["memo", "bulletin", "distribute", "revise", "draft", "file", "photocopy", "cabinet", "clerical", "routine"]),
    (1, "法務合規與安全", "規則與職場規範", "Workplace Rules & Policies", ["policy", "regulation", "comply", "strict", "prohibit", "permit", "authorize", "guideline", "violate", "enforce"]),
    (1, "溝通互動", "職場溝通與聯絡", "Workplace Communication", ["contact", "inform", "notify", "respond", "inquire", "clarify", "message", "confirm", "discuss", "feedback"]),
    (1, "溝通互動", "商務書信與通知", "Business Correspondence", ["attach", "enclose", "recipient", "regard", "sincerely", "correspondence", "forward", "reply", "urgent", "confidential"]),
    (1, "會議與簡報", "商務會議與議程", "Meetings & Agendas", ["agenda", "attend", "conference", "minutes", "postpone", "cancel", "preside", "unanimous", "chairperson", "adjourn"]),
    (1, "會議與簡報", "簡報與專案提案", "Presentations & Proposals", ["present", "slide", "projector", "handout", "illustrate", "outline", "propose", "demonstrate", "audience", "keynote"]),
    (1, "辦公日常", "行程與時間管理", "Time & Schedule Management", ["deadline", "prioritize", "punctual", "delay", "reschedule", "advance", "annual", "quarterly", "upcoming", "promptly"]),
    (1, "溝通互動", "商務社交與接待", "Networking & Reception", ["banquet", "reception", "host", "guest", "refreshment", "celebrate", "anniversary", "ceremony", "invitation", "farewell"]),
    (1, "溝通互動", "員工休閒與活動", "Leisure & Events", ["recreation", "exhibit", "performance", "admission", "spectator", "museum", "concert", "festival", "volunteer", "participate"]),
    (1, "客戶服務", "客戶服務基礎", "Customer Service Essentials", ["customer", "inquiry", "assist", "resolve", "satisfaction", "representative", "polite", "prompt", "handle", "support"]),
    (1, "行銷與銷售", "零售與購物體驗", "Retail & Shopping", ["purchase", "receipt", "discount", "refund", "exchange", "cashier", "aisle", "merchandise", "bargain", "coupon"]),
    (1, "科技與技術支援", "辦公設備與電腦", "Office Tech & Equipment", ["device", "monitor", "printer", "install", "software", "network", "password", "access", "update", "malfunction"]),
    (1, "旅遊與交通", "日常通勤與交通", "Commuting & Transit", ["commute", "passenger", "fare", "route", "subway", "shuttle", "congestion", "detour", "pedestrian", "vehicle"]),
    (1, "住宿與餐飲", "商務聚餐與餐廳", "Dining & Restaurants", ["reservation", "beverage", "appetizer", "entree", "complimentary", "patron", "cater", "ingredient", "menu", "cuisine"]),
    (1, "營運管理", "一般商務運作 (一)", "General Business I", ["operate", "manage", "branch", "headquarters", "expand", "establish", "industry", "compete", "client", "partner"]),
    (1, "一般專業", "高頻核心商務動詞", "Essential Business Verbs", ["achieve", "improve", "maintain", "require", "provide", "obtain", "ensure", "indicate", "recommend", "approve"]),
    (1, "一般專業", "高頻核心形容詞與副詞", "Essential Modifiers", ["available", "eligible", "appropriate", "significant", "temporary", "approximately", "currently", "recently", "extremely", "thoroughly"]),

    # === Phase 2: 商務核心進階期 (Weeks 5-8, Units 21-40) ===
    (2, "行銷與銷售", "市場調查與行銷策略", "Market Research & Strategy", ["survey", "questionnaire", "demographic", "trend", "consumer", "strategy", "target", "segment", "campaign", "brand"]),
    (2, "行銷與銷售", "廣告宣傳與促銷", "Advertising & Promotion", ["advertise", "commercial", "brochure", "flyer", "publicity", "sponsor", "endorse", "launch", "promote", "attract"]),
    (2, "行銷與銷售", "銷售業績與通路", "Sales & Distribution", ["wholesale", "retail", "distributor", "outlet", "quota", "commission", "incentive", "prospect", "pitch", "deal"]),
    (2, "營運管理", "產品研發與創新", "Product R&D & Innovation", ["innovate", "prototype", "patent", "feature", "specification", "modify", "upgrade", "breakthrough", "design", "laboratory"]),
    (2, "營運管理", "生產製造與工廠", "Manufacturing & Production", ["manufacture", "assemble", "plant", "facility", "machinery", "automate", "output", "capacity", "raw", "shift"]),
    (2, "營運管理", "品質控管與檢驗", "Quality Control & Inspection", ["inspect", "defect", "flaw", "standard", "guarantee", "certify", "reliable", "durable", "recall", "assurance"]),
    (2, "客戶服務", "客訴處理與售後保固", "Complaints & Warranties", ["warranty", "expire", "replace", "repair", "apologize", "compensate", "defective", "voucher", "troubleshoot", "dissatisfied"]),
    (2, "採購與物流", "採購詢價與供應商", "Procurement & Suppliers", ["procure", "vendor", "supplier", "quote", "estimate", "bid", "order", "invoice", "bulk", "requisition"]),
    (2, "採購與物流", "庫存與倉儲管理", "Inventory & Warehousing", ["inventory", "stock", "warehouse", "shortage", "surplus", "replenish", "store", "pallet", "catalog", "deplete"]),
    (2, "採購與物流", "國際貿易與貨運物流", "Trade & Freight Shipping", ["shipment", "cargo", "freight", "courier", "customs", "tariff", "import", "export", "track", "deliver"]),
    (2, "法務合規與安全", "商務契約與談判 (一)", "Contracts & Negotiations I", ["contract", "agreement", "negotiate", "clause", "term", "sign", "renew", "terminate", "binding", "party"]),
    (2, "法務合規與安全", "商務契約與談判 (二)", "Contracts & Negotiations II", ["stipulate", "obligation", "breach", "compromise", "arbitration", "mutual", "consent", "void", "amendment", "provision"]),
    (2, "旅遊與交通", "商務差旅與機場航班", "Business Travel & Flights", ["itinerary", "boarding", "luggage", "baggage", "terminal", "layover", "customs", "jet", "domestic", "international"]),
    (2, "住宿與餐飲", "飯店住宿與會展場地", "Hotels & Venues", ["accommodate", "lobby", "concierge", "housekeeping", "amenity", "suite", "checkout", "vacancy", "shuttle", "venue"]),
    (2, "旅遊與交通", "租車、鐵路與交通調度", "Car Rental & Rail", ["rental", "insurance", "mileage", "platform", "express", "timetable", "conductor", "delay", "transfer", "destination"]),
    (2, "科技與技術支援", "資訊系統與資安維護", "IT Systems & Cybersecurity", ["database", "server", "backup", "encrypt", "firewall", "outage", "restore", "compatible", "configure", "interface"]),
    (2, "科技與技術支援", "電子商務與數位平台", "E-Commerce & Digital Tools", ["portal", "subscribe", "wireless", "streamline", "automate", "virtual", "analytics", "platform", "navigate", "browse"]),
    (2, "人力資源", "員工培訓與績效考核", "Training & Performance", ["evaluate", "appraise", "performance", "mentor", "workshop", "seminar", "competent", "productive", "accomplish", "skill"]),
    (2, "營運管理", "專案管理與跨部門協作", "Project Collaboration", ["coordinate", "collaborate", "delegate", "supervise", "oversee", "milestone", "phase", "implement", "execute", "objective"]),
    (2, "一般專業", "商務邏輯與轉折高頻詞", "Logical Connectors & Transitions", ["furthermore", "moreover", "nevertheless", "consequently", "otherwise", "meanwhile", "subsequently", "regardless", "whereas", "likewise"]),

    # === Phase 3: 金色證書高分突破期 (Weeks 9-12, Units 41-60) ===
    (3, "金融與會計", "企業營收與財務報表", "Revenue & Financial Statements", ["revenue", "profit", "margin", "earnings", "deficit", "turnover", "quarterly", "fiscal", "statement", "sheet"]),
    (3, "金融與會計", "預算編列與成本控管", "Budgeting & Cost Control", ["budget", "allocate", "expenditure", "expense", "overhead", "reimburse", "curtail", "economical", "exceed", "cutback"]),
    (3, "金融與會計", "會計審計與稅務", "Accounting, Audit & Tax", ["audit", "accountant", "ledger", "discrepancy", "reconcile", "taxation", "deduct", "exempt", "liable", "accurate"]),
    (3, "金融與會計", "銀行業務與融資借貸", "Banking & Corporate Loans", ["transaction", "deposit", "withdraw", "mortgage", "interest", "loan", "collateral", "credit", "installment", "remittance"]),
    (3, "金融與會計", "投資理財與資本市場", "Investment & Capital Markets", ["invest", "portfolio", "dividend", "shareholder", "stock", "bond", "fluctuate", "yield", "asset", "lucrative"]),
    (3, "營運管理", "總體經濟與市場景氣", "Macroeconomics & Market Trends", ["economy", "inflation", "recession", "stagnant", "boom", "surge", "plummet", "forecast", "prosperity", "indicator"]),
    (3, "營運管理", "企業併購與組織重組", "Mergers & Restructuring", ["merge", "acquire", "acquisition", "subsidiary", "conglomerate", "consolidate", "restructure", "takeover", "alliance", "venture"]),
    (3, "營運管理", "高階治理與董事會決策", "Executive & Board Decisions", ["executive", "board", "director", "chief", "appoint", "resign", "succeed", "vision", "mandate", "stakeholder"]),
    (3, "人力資源", "薪資制度與員工福利", "Compensation & Benefits", ["compensation", "salary", "wage", "bonus", "pension", "retirement", "insurance", "leave", "maternity", "perk"]),
    (3, "人力資源", "人事異動、升遷與裁員", "Promotions, Transfers & Layoffs", ["promote", "transfer", "relocate", "demote", "layoff", "downsize", "severance", "retire", "turnover", "tenure"]),
    (3, "法務合規與安全", "專利商標與法律訴訟", "IP Rights & Litigation", ["infringe", "copyright", "trademark", "lawsuit", "sue", "attorney", "litigation", "settle", "verdict", "patent"]),
    (3, "法務合規與安全", "職場安全與風險合規", "Safety & Regulatory Compliance", ["hazard", "precaution", "evacuate", "extinguisher", "protective", "inspect", "mandatory", "protocol", "audit", "compliant"]),
    (3, "物業與不動產", "商業不動產與租賃", "Commercial Real Estate & Leasing", ["lease", "tenant", "landlord", "premises", "property", "vacant", "occupy", "deposit", "evict", "utility"]),
    (3, "物業與不動產", "建築工程與空間翻修", "Architecture & Renovation", ["renovate", "remodel", "blueprint", "construct", "contractor", "wing", "adjacent", "spacious", "exterior", "scaffold"]),
    (3, "一般專業", "環境永續與綠色能源", "Sustainability & Energy", ["sustainable", "renewable", "emission", "conserve", "recycle", "solar", "eco-friendly", "pollutant", "initiative", "dispose"]),
    (3, "一般專業", "醫療健康與員工保健", "Healthcare & Wellness", ["physician", "clinic", "prescription", "symptom", "diagnose", "remedy", "nutrition", "fatigue", "preventive", "checkup"]),
    (3, "營運管理", "媒體公關與企業形象", "Public Relations & Media", ["press", "release", "spokesperson", "coverage", "reputation", "prestigious", "renowned", "acclaim", "controversy", "journalist"]),
    (3, "一般專業", "金色證書高頻多義詞", "High-Score Polysemous Words", ["address", "conduct", "feature", "accommodate", "appreciate", "account", "figure", "issue", "subject", "cover"]),
    (3, "一般專業", "860+ 高分精準動詞", "860+ Advanced Verbs", ["alleviate", "expedite", "facilitate", "implement", "jeopardize", "mitigate", "scrutinize", "substantiate", "undergo", "withstand"]),
    (3, "一般專業", "860+ 高分精準形容詞", "860+ Advanced Adjectives", ["stringent", "tentative", "unprecedented", "viable", "meticulous", "lucrative", "imminent", "indispensable", "feasible", "comprehensive"]),
]

POS_MAP = {
    "noun": "n.",
    "verb": "v.",
    "adjective": "adj.",
    "adverb": "adv.",
    "preposition": "prep.",
    "conjunction": "conj.",
    "pronoun": "pron.",
    "interjection": "interj.",
}

def format_pos(pos_list):
    if not pos_list:
        return "n./v."
    mapped = [POS_MAP.get(p.lower(), p) for p in pos_list]
    return " / ".join(dict.fromkeys(mapped))

def score_priority(item, target_phase):
    stars = item.get("star_rating", 3)
    rng = item.get("toeic_score_range", "600-780")
    if target_phase == 1:
        rng_bonus = {"400-600": 30, "600-780": 25, "0-400": 5, "780-900": 10, "900+": 0}.get(rng, 10)
    elif target_phase == 2:
        rng_bonus = {"600-780": 35, "780-900": 25, "400-600": 15, "900+": 5, "0-400": 0}.get(rng, 15)
    else:
        rng_bonus = {"780-900": 35, "900+": 25, "600-780": 20, "400-600": 5, "0-400": 0}.get(rng, 15)
    return stars * 10 + rng_bonus

def build_vocab():
    with open(RAW_PATH, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    # Clean and separate single words vs phrases
    single_pool = []
    phrase_pool = []
    seen_words = set()

    for item in raw_data:
        w = item.get("english_word", "").strip()
        if not w or len(w) < 2:
            continue
        w_key = w.lower()
        if w_key in seen_words:
            continue
        seen_words.add(w_key)

        if " " in w:
            phrase_pool.append(item)
        else:
            # Filter out overly basic words from 0-400 unless 5-star
            if item.get("toeic_score_range") == "0-400" and item.get("star_rating", 0) < 5:
                continue
            single_pool.append(item)

    word_lookup = {x["english_word"].strip().lower(): x for x in single_pool}
    used_words = set()
    units_out = []

    for idx, (phase, cat_name, title_zh, title_en, seed_keywords) in enumerate(VOCAB_THEMES_60, start=1):
        unit_id = f"v{idx:02d}"
        selected = []

        # 1. Exact seed word matches first
        for kw in seed_keywords:
            kw_l = kw.lower()
            if kw_l in word_lookup and kw_l not in used_words:
                selected.append(word_lookup[kw_l])
                used_words.add(kw_l)
            if len(selected) >= 20:
                break

        # 2. Keyword match in definition / examples within same category or related
        if len(selected) < 20:
            candidates = []
            for item in single_pool:
                w_l = item["english_word"].strip().lower()
                if w_l in used_words:
                    continue
                cat_match = 25 if item.get("category") == cat_name else 0
                kw_hit = 0
                text_blob = (item.get("english_word", "") + " " + " ".join(e.get("english", "") for e in item.get("examples", [])[:1])).lower()
                for kw in seed_keywords:
                    if kw.lower() in text_blob:
                        kw_hit += 12
                        break
                if cat_match > 0 or kw_hit > 0:
                    total_s = cat_match + kw_hit + score_priority(item, phase)
                    candidates.append((total_s, item))

            candidates.sort(key=lambda x: x[0], reverse=True)
            for _, item in candidates:
                w_l = item["english_word"].strip().lower()
                if w_l not in used_words:
                    selected.append(item)
                    used_words.add(w_l)
                if len(selected) >= 20:
                    break

        # 3. Fallback from high-priority general pool if still < 20
        if len(selected) < 20:
            fallback = [
                (score_priority(item, phase), item)
                for item in single_pool
                if item["english_word"].strip().lower() not in used_words
            ]
            fallback.sort(key=lambda x: x[0], reverse=True)
            for _, item in fallback:
                w_l = item["english_word"].strip().lower()
                selected.append(item)
                used_words.add(w_l)
                if len(selected) >= 20:
                    break

        words_formatted = []
        for w_idx, item in enumerate(selected, start=1):
            forms_flat = []
            for wf in item.get("word_forms", []):
                p = POS_MAP.get(wf.get("part_of_speech", "").lower(), wf.get("part_of_speech", ""))
                fs = [f for f in wf.get("forms", []) if f.lower() != item["english_word"].strip().lower()]
                if fs:
                    forms_flat.append(f"{p}: {', '.join(fs[:3])}")

            examples = item.get("examples", [])
            ex1 = examples[0] if examples else {"english": "", "chinese": ""}
            ex2 = examples[1] if len(examples) > 1 else None
            tips = item.get("exam_tips", [])
            tip_short = tips[0] if tips else ""

            rng = item.get("toeic_score_range", "600-780")
            level = "800+" if rng in ("780-900", "900+") else "Core"

            words_formatted.append({
                "id": f"{unit_id}_w{w_idx:02d}",
                "word": item["english_word"].strip(),
                "pos": format_pos(item.get("parts_of_speech", [])),
                "meaning_zh": item.get("chinese_definition", "").strip(),
                "star_rating": item.get("star_rating", 4),
                "score_range": rng,
                "level": level,
                "word_forms": forms_flat[:3],
                "example_en": ex1.get("english", "").strip(),
                "example_zh": ex1.get("chinese", "").strip(),
                "example2_en": ex2.get("english", "").strip() if ex2 else "",
                "example2_zh": ex2.get("chinese", "").strip() if ex2 else "",
                "exam_tip": tip_short.strip(),
            })

        units_out.append({
            "unit_id": unit_id,
            "unit_num": idx,
            "phase": phase,
            "type": "vocab",
            "category": cat_name,
            "title_zh": title_zh,
            "title_en": title_en,
            "words": words_formatted,
        })

    # === Final Sprint Idioms & Collocations (Units 61-66: 6 units x 20 = 120 essential TOEIC idioms) ===
    IDIOM_THEMES = [
        ("必考商務慣用語 (一)：會議與決策", "Essential Idioms I: Meetings & Decisions", ["會議與簡報", "溝通互動"]),
        ("必考商務慣用語 (二)：營運與專案執行", "Essential Idioms II: Operations & Execution", ["營運管理", "辦公日常"]),
        ("必考商務慣用語 (三)：採購、物流與銷售", "Essential Idioms III: Sales & Logistics", ["行銷與銷售", "採購與物流"]),
        ("必考商務慣用語 (四)：財務、合約與法務", "Essential Idioms IV: Finance & Contracts", ["金融與會計", "法務合規與安全"]),
        ("必考商務慣用語 (五)：人事、差旅與客服", "Essential Idioms V: HR, Travel & Service", ["人力資源", "旅遊與交通", "客戶服務", "住宿與餐飲"]),
        ("必考商務慣用語 (六)：高分閱讀同義片語", "Essential Idioms VI: High-Score Paraphrases", ["一般專業", "科技與技術支援", "物業與不動產"]),
    ]

    used_phrases = set()
    # Sort phrase pool by star rating (5 first) and score range (600-900 preferred)
    phrase_pool.sort(
        key=lambda x: (
            x.get("star_rating", 3) * 10
            + (20 if x.get("toeic_score_range") in ("600-780", "780-900") else 10)
        ),
        reverse=True,
    )

    for p_idx, (title_zh, title_en, target_cats) in enumerate(IDIOM_THEMES, start=61):
        unit_id = f"v{p_idx:02d}"
        selected = []
        for item in phrase_pool:
            pw = item["english_word"].strip().lower()
            if pw in used_phrases:
                continue
            if item.get("category") in target_cats:
                selected.append(item)
                used_phrases.add(pw)
            if len(selected) >= 20:
                break

        if len(selected) < 20:
            for item in phrase_pool:
                pw = item["english_word"].strip().lower()
                if pw not in used_phrases:
                    selected.append(item)
                    used_phrases.add(pw)
                if len(selected) >= 20:
                    break

        words_formatted = []
        for w_idx, item in enumerate(selected, start=1):
            examples = item.get("examples", [])
            ex1 = examples[0] if examples else {"english": "", "chinese": ""}
            ex2 = examples[1] if len(examples) > 1 else None
            tips = item.get("exam_tips", [])
            rng = item.get("toeic_score_range", "600-780")

            words_formatted.append({
                "id": f"{unit_id}_w{w_idx:02d}",
                "word": item["english_word"].strip(),
                "pos": "phr.",
                "meaning_zh": item.get("chinese_definition", "").strip(),
                "star_rating": item.get("star_rating", 5),
                "score_range": rng,
                "level": "Idiom",
                "word_forms": [],
                "example_en": ex1.get("english", "").strip(),
                "example_zh": ex1.get("chinese", "").strip(),
                "example2_en": ex2.get("english", "").strip() if ex2 else "",
                "example2_zh": ex2.get("chinese", "").strip() if ex2 else "",
                "exam_tip": tips[0].strip() if tips else "",
            })

        units_out.append({
            "unit_id": unit_id,
            "unit_num": p_idx,
            "phase": 4,
            "type": "idiom",
            "category": "必考慣用語",
            "title_zh": title_zh,
            "title_en": title_en,
            "words": words_formatted,
        })

    out_path = os.path.join(DATA_DIR, "vocab_units.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(units_out, f, ensure_ascii=False, indent=2)

    total_words = sum(len(u["words"]) for u in units_out)
    print(f"Generated {len(units_out)} vocabulary/idiom units ({total_words} items) -> {out_path}")

if __name__ == "__main__":
    build_vocab()
