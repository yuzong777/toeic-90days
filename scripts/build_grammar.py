import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

GRAMMAR_UNITS = [
    # ==================== Phase 1: 詞性秒殺與核心時態 (g01 - g12) ====================
    {
        "unit_id": "g01", "phase": 1, "category": "詞性秒殺",
        "title": "名詞位置與字尾秒殺法",
        "shortcut_rule": "看到空格前是「冠詞 (a/an/the)、所有格 (my/their/company's)、形容詞、介系詞」，且空格後是介系詞或句點時，不用讀懂整句，5 秒直接選名詞字尾 (-tion, -ment, -ance, -ence, -ity, -al)！",
        "key_points": [
            "黃金結構：a/an/the + (adv.) + (adj.) + 【名詞】 + prep. (of/for/in/with)",
            "小心長得像形容詞的名詞：approval (核准)、proposal (提案)、arrival (抵達)、renewal (續約)、withdrawal (提領)、disposal (處置)、representative (代表)、alternative (替代方案)、initiative (新措施)！",
            "區分「人」與「事」的名詞：applicant (申請人) vs application (申請書)；attendee/participant (參加者) vs attendance/participation (出席)。單數「人」前面一定要有冠詞 (a/an/the) 或所有格！"
        ],
        "common_traps": "陷阱：看到 -al 字尾誤以為全部是形容詞，錯過 approval / proposal / renewal 等多益超高頻名詞！",
        "questions": [
            {
                "id": "g01_q1",
                "stem": "All reimbursement requests require written _______ from the department supervisor before Friday.",
                "options": ["approve", "approved", "approval", "approvingly"],
                "answer": 2,
                "explanation": "空格前為過去分詞當形容詞 written（書面的），空格後為介系詞 from，中間必放名詞作 require 的受詞。approval 為不可數名詞「核准」，故選 (C)。"
            },
            {
                "id": "g01_q2",
                "stem": "Ms. Chen submitted a creative _______ to reduce packaging waste across all regional warehouses.",
                "options": ["propose", "proposal", "proposed", "proposing"],
                "answer": 1,
                "explanation": "a creative + 【單數可數名詞】 + to V，proposal 雖是 -al 結尾但是名詞「提案」，故秒選 (B)。"
            },
            {
                "id": "g01_q3",
                "stem": "Every _______ for the senior marketing position must complete a short writing assessment.",
                "options": ["application", "applicant", "apply", "applicable"],
                "answer": 1,
                "explanation": "Every 後接單數可數名詞，且後面動詞為 must complete a writing assessment（必須完成寫作評量），主詞應為「人」，故選 (B) applicant（應徵者）而非 application（申請書）。"
            }
        ]
    },
    {
        "unit_id": "g02", "phase": 1, "category": "詞性秒殺",
        "title": "可數名詞 vs 不可數商務名詞大陷阱",
        "shortcut_rule": "單數可數名詞絕不能「裸奔」（前面沒 a/an/the/my，後面也沒加 -s）；不可數名詞絕不能加 a/an，也絕不能加 -s！",
        "key_points": [
            "多益必背不可數商務名詞：equipment (設備)、furniture (家具)、information (資訊)、advice (建議)、luggage/baggage (行李)、merchandise (商品)、machinery (機械)、access (權限/通道)、feedback (回饋)、research (研究)。",
            "不可數名詞搭配量詞：much / little / a great deal of / a piece of equipment；可數複數搭配：many / few / several / numerous / a wide variety of + Ns。",
            "permit (n. 許可證，可數) vs permission (n. 許可，不可數)！"
        ],
        "common_traps": "陷阱：中文說「很多新設備」，考生常誤選 equipments，記住 equipment 永遠不加 s！",
        "questions": [
            {
                "id": "g02_q1",
                "stem": "Technicians will install the new laboratory _______ on the third floor this weekend.",
                "options": ["equip", "equipped", "equipment", "equipments"],
                "answer": 2,
                "explanation": "laboratory 修飾後方名詞，equipment 為不可數名詞，永遠沒有複數形 equipments，故選 (C)。"
            },
            {
                "id": "g02_q2",
                "stem": "Visitors must obtain special _______ from the security desk before entering the server room.",
                "options": ["permit", "permits", "permission", "permitted"],
                "answer": 2,
                "explanation": "permit 當名詞「許可證」為可數名詞，單數前須有 a；此處空格前無冠詞，應選不可數名詞 permission（許可、准許），故選 (C)。"
            },
            {
                "id": "g02_q3",
                "stem": "The customer survey provided _______ valuable feedback regarding our mobile banking interface.",
                "options": ["many", "several", "much", "a few"],
                "answer": 2,
                "explanation": "feedback（意見回饋）為不可數名詞，(A)(B)(D) 皆只能修飾可數複數名詞，僅 (C) much 可修飾不可數名詞。"
            }
        ]
    },
    {
        "unit_id": "g03", "phase": 1, "category": "詞性秒殺",
        "title": "複合名詞與連字號數字形容詞",
        "shortcut_rule": "多益超愛考「名詞 + 名詞」專有商務搭配詞！不要看到名詞前有空格就反射選形容詞，先檢查是否為固定複合名詞！",
        "key_points": [
            "必背多益複合名詞：safety regulations (安全規範)、performance evaluation/appraisal (績效評估)、customer satisfaction (顧客滿意度)、expiration date (有效期限)、attendance record (出勤紀錄)、assembly line (生產線)、profit margin (利潤率)、keynote speaker (主題講者)、registration fee (報名費)。",
            "連字號形容詞不加 s：a three-day conference（三天的會議）、a ten-page report（十頁的報告）、a five-year contract（五年合約）。"
        ],
        "common_traps": "陷阱：看到 regulations 前有空格就選 safe (安全的)，錯！應該是 safety regulations（安全法規）。",
        "questions": [
            {
                "id": "g03_q1",
                "stem": "All factory personnel must strictly follow the updated _______ procedures at all times.",
                "options": ["safe", "safely", "safety", "safest"],
                "answer": 2,
                "explanation": "safety procedures（安全程序）為多益超高頻複合名詞，不能用 safe 修飾 procedures，故選 (C)。"
            },
            {
                "id": "g03_q2",
                "stem": "Annual _______ evaluations will be conducted by department heads in early December.",
                "options": ["perform", "performed", "performing", "performance"],
                "answer": 3,
                "explanation": "performance evaluation（績效考核）為固定商務複合名詞，故選 (D)。"
            },
            {
                "id": "g03_q3",
                "stem": "New hires are required to attend a _______ orientation workshop at the headquarters.",
                "options": ["two-day", "two-days", "two days", "two day's"],
                "answer": 0,
                "explanation": "連字號複合形容詞置於名詞 workshop 前修飾時，中間名詞必須維持單數，故選 (A) two-day。"
            }
        ]
    },
    {
        "unit_id": "g04", "phase": 1, "category": "詞性秒殺",
        "title": "形容詞位置與 -ly 假副詞陷阱",
        "shortcut_rule": "空格在名詞前，或在連綴動詞 (be, become, remain, seem, appear, stay) 與受詞補語 (keep/make/find + O + adj.) 位置，必選形容詞！",
        "key_points": [
            "連綴動詞後接形容詞而非副詞：remain competitive（保持競爭力）、become profitable（變得獲利）、stay current（保持最新）。",
            "受詞補語公式：make / keep / find / leave / deem / consider + 受詞 + 【形容詞】！（例：keep the work area clean、find the manual useful）。",
            "長得像副詞的形容詞（名詞 + ly = 形容詞）：timely (及時的)、costly (昂貴的)、orderly (井然有序的)、friendly (友善的)、quarterly/monthly/daily (每季/月/日的)、likely (有可能的)。"
        ],
        "common_traps": "陷阱：remain competitively (X) -> remain competitive (O)！看到 in a _____ manner 中間要填形容詞如 in a timely manner（及時地）！",
        "questions": [
            {
                "id": "g04_q1",
                "stem": "To remain _______ in the global electronics market, Apex Corp. invests heavily in R&D.",
                "options": ["compete", "competition", "competitive", "competitively"],
                "answer": 2,
                "explanation": "remain 為連綴動詞「保持…狀態」，後方接形容詞作主詞補語，故選 (C) competitive。"
            },
            {
                "id": "g04_q2",
                "stem": "We appreciate your _______ response to our audit inquiry last week.",
                "options": ["time", "timed", "timing", "timely"],
                "answer": 3,
                "explanation": "your + 【形容詞】 + response（名詞），timely 雖為 -ly 結尾，實為形容詞「及時的」，故選 (D)。"
            },
            {
                "id": "g04_q3",
                "stem": "The new cloud accounting platform makes tax filing much more _______ for small businesses.",
                "options": ["manage", "manager", "manageable", "manageably"],
                "answer": 2,
                "explanation": "make + 受詞 (tax filing) + 受詞補語【形容詞】，more manageable（更容易管理的），故選 (C)。"
            }
        ]
    },
    {
        "unit_id": "g05", "phase": 1, "category": "詞性秒殺",
        "title": "副詞萬用修飾公式（秒殺率最高！）",
        "shortcut_rule": "只要句子結構已經完整（不缺主詞、受詞、補語），或者空格夾在「be + ___ + p.p./adj.」、「have/will + ___ + V」、「___ + 一般動詞」，閉著眼睛選 -ly 副詞！",
        "key_points": [
            "必背位置 1：助動詞與本動詞之間 → has 【recently】 announced / will 【shortly】 open。",
            "必背位置 2：be 動詞與過去分詞/形容詞之間 → is 【strictly】 prohibited / are 【highly】 qualified。",
            "必背位置 3：句首加逗號修飾整句 → 【Unfortunately,】 the flight was delayed. / 【Ideally,】 all forms should be submitted online.",
            "注意區分：hard (努力地/困難的) vs hardly (幾乎不)；late (晚/遲) vs lately (最近 = recently)；high (高地) vs highly (非常、高度地)；short (短) vs shortly (不久、很快 = soon)！"
        ],
        "common_traps": "陷阱：The store will open short (X) -> will open shortly (很快開幕)！hardly 不是「很努力」，而是「幾乎不」！",
        "questions": [
            {
                "id": "g05_q1",
                "stem": "Unauthorized photography inside the research laboratory is _______ prohibited.",
                "options": ["strict", "strictly", "strictness", "strictest"],
                "answer": 1,
                "explanation": "is + 【副詞】 + prohibited (p.p.)，副詞修飾過去分詞，strictly prohibited（嚴格禁止）為多益必背黃金搭配，選 (B)。"
            },
            {
                "id": "g05_q2",
                "stem": "A customer service representative will be with you _______ to assist with your account.",
                "options": ["short", "shorten", "shortage", "shortly"],
                "answer": 3,
                "explanation": "句構已完整，缺時間副詞；shortly 意為「很快、不久（soon）」，故選 (D)。"
            },
            {
                "id": "g05_q3",
                "stem": "Sales of our eco-friendly detergent have _______ exceeded initial quarterly projections.",
                "options": ["significant", "significance", "significantly", "signify"],
                "answer": 2,
                "explanation": "夾在助動詞 have 與過去分詞 exceeded 之間，必填副詞 significantly（大幅地、顯著地），選 (C)。"
            }
        ]
    },
    {
        "unit_id": "g06", "phase": 1, "category": "詞性秒殺",
        "title": "代名詞格位與反身代名詞",
        "shortcut_rule": "空格後「緊接名詞」必選所有格 (my/their/its)；空格作主詞/受詞且後「無名詞」看單複數選主格/受詞或所有格代名詞 (ours/theirs)；主詞與受詞同一人或強調「親自/獨自」選 -self/-selves！",
        "key_points": [
            "its（它的，所有格） vs it's（= it is / it has）千萬看清楚有無動詞！",
            "反身代名詞兩大考法：(1) 當強調副詞放在句尾或主詞後，即使拿掉句子也完整（The CEO herself attended the meeting. / Please review the contract yourself.）；(2) 固定片語 by oneself = on one's own（獨自完成）。",
            "those who + 複數動詞（凡是…的人們）為多益超常考結構（絕不能寫 them who 或 they who）！"
        ],
        "common_traps": "陷阱：Anyone / Everyone 對應單數動詞，但傳統正式英文常搭配 his or her 或現代通用 their；而 Those interested in... / Those who wish to... 必選 Those！",
        "questions": [
            {
                "id": "g06_q1",
                "stem": "_______ who wish to register for the international trade seminar should do so before May 10.",
                "options": ["They", "Them", "Their", "Those"],
                "answer": 3,
                "explanation": "Those who + 複數動詞（凡是想要…的人）為多益必背句型，故選 (D) Those。"
            },
            {
                "id": "g06_q2",
                "stem": "Although the trainee was offered assistance, she preferred to assemble the display booth by _______.",
                "options": ["she", "her", "hers", "herself"],
                "answer": 3,
                "explanation": "by oneself（獨自地）固定搭配反身代名詞，主詞為 she，故選 (D) herself。"
            },
            {
                "id": "g06_q3",
                "stem": "Our logistics software is far more intuitive than _______ currently used by our main competitors.",
                "options": ["it", "that", "those", "theirs"],
                "answer": 1,
                "explanation": "比較結構中代替前面出現過的不可數名詞 software，且後方有分詞片語 currently used... 修飾，用指示代名詞單數 that（若複數名詞則用 those），選 (B)。"
            }
        ]
    },
    {
        "unit_id": "g07", "phase": 1, "category": "核心時態",
        "title": "現在簡單式與「時間／條件子句以現在代未來」",
        "shortcut_rule": "看到 When / Once / As soon as / Before / After / Until / If / Unless 引導的副詞子句，就算整件事發生在「明天／下週」，副詞子句裡也絕對不准選 will，一律選「現在簡單式」！",
        "key_points": [
            "黃金時態鐵律：主要子句用未來式 (will V / be going to V / 祈使句)，但時間與條件副詞子句用【現在簡單式】（或現在完成式）代替未來式！",
            "例：Once the regional director 【approves】 (不寫 will approve!) the budget, we will begin hiring.",
            "班機、火車、會議議程等既定時刻表（Timetable）也常使用現在簡單式表未來。"
        ],
        "common_traps": "陷阱：題目出現 next Monday，考生看到就秒選 will arrive，卻沒發現空格在 As soon as 或 Once 引導的子句裡！",
        "questions": [
            {
                "id": "g07_q1",
                "stem": "Once the legal team _______ reviewing the merger agreement tomorrow, the press release will be issued.",
                "options": ["finish", "finishes", "will finish", "finished"],
                "answer": 1,
                "explanation": "Once（一旦）引導時間副詞子句，以現在簡單式代替未來式；主詞 the legal team 為單數集合名詞，故選 (B) finishes。"
            },
            {
                "id": "g07_q2",
                "stem": "Please do not unplug the backup drive until the status light _______ blinking.",
                "options": ["stop", "stops", "will stop", "stopped"],
                "answer": 1,
                "explanation": "主要子句為祈使句，until 引導時間副詞子句用現在簡單式；主詞 the status light 為單數，選 (B) stops。"
            },
            {
                "id": "g07_q3",
                "stem": "Unless the supplier _______ the missing components by noon, production will have to be halted.",
                "options": ["delivers", "will deliver", "delivered", "had delivered"],
                "answer": 0,
                "explanation": "Unless（除非 = If...not）引導條件副詞子句，必須用現在簡單式代替未來式，主詞單數選 (A) delivers。"
            }
        ]
    },
    {
        "unit_id": "g08", "phase": 1, "category": "核心時態",
        "title": "進行式與「不可用進行式的狀態動詞」",
        "shortcut_rule": "看到 currently / right now / at the moment 優先考慮現在進行式 (am/is/are + V-ing)；但遇到「擁有、包含、屬於、需要」等狀態動詞，就算有 now 也只能用現在簡單式！",
        "key_points": [
            "現在進行式標記詞：currently, presently, at present, right now, this week。",
            "多益必記不可用進行式的狀態動詞：belong to (屬於)、contain (包含)、consist of (由…組成)、include (包括)、own/possess (擁有)、know (知道)、need/require (需要)、prefer (偏好)、resemble (相似)。"
        ],
        "common_traps": "陷阱：The package is containing three manuals (X) -> contains (O)！",
        "questions": [
            {
                "id": "g08_q1",
                "stem": "The facilities team is currently _______ the air-conditioning ducts on the fourth floor.",
                "options": ["inspect", "inspects", "inspected", "inspecting"],
                "answer": 3,
                "explanation": "空格前有 is currently，後接現在分詞構成現在進行式 is inspecting（目前正在檢查），選 (D)。"
            },
            {
                "id": "g08_q2",
                "stem": "The updated employee handbook _______ detailed instructions on remote work reimbursement.",
                "options": ["is containing", "contains", "contain", "containing"],
                "answer": 1,
                "explanation": "contain 為狀態動詞不可以用進行式；主詞 handbook 為單數，描述現有事實用現在簡單式 contains，選 (B)。"
            },
            {
                "id": "g08_q3",
                "stem": "While Ms. Gomez _______ clients in Osaka last week, her assistant handled urgent inquiries.",
                "options": ["visits", "is visiting", "was visiting", "has visited"],
                "answer": 2,
                "explanation": "last week 搭配 While（當…期間正在做某事），用過去進行式 was visiting，選 (C)。"
            }
        ]
    },
    {
        "unit_id": "g09", "phase": 1, "category": "核心時態",
        "title": "現在完成式黃金時間標記",
        "shortcut_rule": "句中只要出現「since + 過去時間點 / 過去式子句」或「over / during / in the past (last) + 一段時間」，100% 秒選現在完成式 (have/has + p.p.)！",
        "key_points": [
            "必背標記 1：since 2020 / since last March / since the company 【expanded】（注意 since 子句裡用過去式，主要子句用現在完成式！）。",
            "必背標記 2：for the last three years / over the past decade / in recent months / so far / up to now / lately。",
            "對比：一旦出現明確過去時間點（yesterday, in 2019, two days ago, last quarter 單獨出現無 since），絕對不能選現在完成式，必須選過去簡單式！"
        ],
        "common_traps": "陷阱：看到 last five years 有 last 就誤選過去式！看清楚：last year（去年，過去式） vs for/over the last five years（在過去五年以來，現在完成式）！",
        "questions": [
            {
                "id": "g09_q1",
                "stem": "Online subscription revenue _______ by nearly 40 percent over the past two quarters.",
                "options": ["grows", "grew", "has grown", "will grow"],
                "answer": 2,
                "explanation": "看到 over the past two quarters（在過去兩季以來），標準現在完成式標記，主詞 revenue 不可數單數，選 (C) has grown。"
            },
            {
                "id": "g09_q2",
                "stem": "Since Mr. Patel _______ over as plant manager in 2022, workplace accidents have dropped sharply.",
                "options": ["takes", "took", "has taken", "will take"],
                "answer": 1,
                "explanation": "主要子句已是現在完成式 have dropped，Since 引導表示「自從過去某事件起」的子句搭配 in 2022，子句內動詞必須用過去簡單式 took，選 (B)。"
            },
            {
                "id": "g09_q3",
                "stem": "Horizon Logistics _______ its second distribution center in Taichung last November.",
                "options": ["opens", "opened", "has opened", "had opened"],
                "answer": 1,
                "explanation": "last November 為明確過去時間點（無 since），必須使用過去簡單式 opened，選 (B)。"
            }
        ]
    },
    {
        "unit_id": "g10", "phase": 1, "category": "核心時態",
        "title": "過去完成式與未來完成式（By the time 公式）",
        "shortcut_rule": "背熟兩條黃金公式：(1) By the time + 過去式 (V-ed) → 主要子句選【had + p.p.】；(2) By + 未來時間 / By the time + 現在式 → 主要子句選【will have + p.p.】！",
        "key_points": [
            "過去完成式（過去的過去）：在過去某動作發生前就已經完成。例：By the time the technician arrived, we 【had resolved】 the issue.",
            "未來完成式（到未來某期限前將已完成）：常搭配 by next month / by the end of this fiscal year / by the time Ms. Lee retires (現在代未來) → 【will have worked】 here for 20 years!"
        ],
        "common_traps": "陷阱：看到 by next Friday 只選 will complete，若選項有 will have completed 或語意強調「屆時已累積多久 (for ten years)」，未來完成式才是最佳正解！",
        "questions": [
            {
                "id": "g10_q1",
                "stem": "By the time Dr. Lin retires next June, she _______ at the medical center for thirty years.",
                "options": ["serves", "served", "has served", "will have served"],
                "answer": 3,
                "explanation": "By the time + 現在式表未來 (retires next June) + for thirty years，主要子句必用未來完成式 will have served（屆時將已服務滿三十年），選 (D)。"
            },
            {
                "id": "g10_q2",
                "stem": "By the time we arrived at the convention hall, the keynote speech _______.",
                "options": ["already begins", "has already begun", "had already begun", "will already begin"],
                "answer": 2,
                "explanation": "By the time + 過去式 (arrived)，表示在我們抵達之前演講就已經開始了（過去的過去），選過去完成式 (C) had already begun。"
            },
            {
                "id": "g10_q3",
                "stem": "The construction crew expects that it _______ the bridge renovation by the end of November.",
                "options": ["completes", "completed", "has completed", "will have completed"],
                "answer": 3,
                "explanation": "主詞動詞 expects 為現在式，搭配未來截止點 by the end of November（在十一月底前將已完成），選 (D) will have completed。"
            }
        ]
    },
    {
        "unit_id": "g11", "phase": 1, "category": "語態與一致",
        "title": "主動 vs 被動語態秒殺法 & 絕對無被動動詞",
        "shortcut_rule": "判斷及物動詞主動或被動，不用只靠中文翻譯！直接看空格後面：有「名詞受詞」多為主動；後面直接接「by / in / at / on / to V / 句點」（無受詞）多為被動 (be + p.p.)！",
        "key_points": [
            "例：The committee 【reviewed】 the proposal. (後有受詞 → 主動) vs The proposal 【was reviewed】 by the committee. (後接介系詞無受詞 → 被動)。",
            "多益必背「絕對沒有被動語態」的不及物動詞：arrive (抵達)、occur / happen / take place (發生/舉行)、consist of (由…組成)、expire (到期)、remain (保持)、appear / emerge (出現)、rise / decline (上升/下降)、deteriorate (惡化)。",
            "小心授與動詞 (offer, award, grant, send, give, assign)：即使變成被動 Be awarded / Be offered，後面仍可保留一個「物」當保留受詞！(例：Ms. Wu 【was awarded】 a bonus.)"
        ],
        "common_traps": "陷阱：The event was taken place in Taipei (大錯特錯！) → took place 永遠主動無被動！The contract was expired (X) → has expired (O)！",
        "questions": [
            {
                "id": "g11_q1",
                "stem": "The annual shareholders' meeting _______ at the Grand Harbor Hotel next Thursday.",
                "options": ["will take place", "will be taken place", "is taking places", "was taken place"],
                "answer": 0,
                "explanation": "take place（舉行）為不及物片語動詞，永遠沒有被動語態！搭配 next Thursday 選 (A) will take place。"
            },
            {
                "id": "g11_q2",
                "stem": "Complimentary shuttle buses _______ every twenty minutes between the airport and the expo center.",
                "options": ["provide", "are provided", "providing", "have provided"],
                "answer": 1,
                "explanation": "provide 為及物動詞，空格後為時間副詞 every twenty minutes（無名詞受詞），主詞接駁車是「被提供」，故選被動 (B) are provided。"
            },
            {
                "id": "g11_q3",
                "stem": "Mr. Sato _______ a prestigious industry award for his innovative solar panel design.",
                "options": ["granted", "was granted", "has granting", "grants"],
                "answer": 1,
                "explanation": "grant 為雙受詞授與動詞（grant sb. sth.），Mr. Sato 是「被授予」獎項，被動後仍保留直接受詞 an award，選 (B) was granted。"
            }
        ]
    },
    {
        "unit_id": "g12", "phase": 1, "category": "語態與一致",
        "title": "主詞與動詞單複數一致性陷阱",
        "shortcut_rule": "找真正主詞時，先把「介系詞 (of / in / with / along with / as well as) 到動詞之前」的名詞全部括號刪掉！動詞單複數只看最前面的核心主詞！",
        "key_points": [
            "例：The 【quality】 (of these imported components) 【is】 (不看 components!) exceptional.",
            "必考對照：【The number of】 + 複數名詞 + 【單數動詞】（…的數量是…） vs 【A number of】 + 複數名詞 + 【複數動詞】（許多…）。",
            "不定詞 (To V) 或動名詞 (V-ing) 或名詞子句當主詞時，一律視為【單數】（例：Reducing operational costs 【is】 our top priority.）！",
            "Each / Every / Anyone / Neither of / One of the Ns 作主詞時，一律配【單數動詞】！"
        ],
        "common_traps": "陷阱：Reducing carbon emissions and energy costs are (X) -> 若核心動名詞只有一個 Reducing (A and B 當受詞)，動詞用單數 is！",
        "questions": [
            {
                "id": "g12_q1",
                "stem": "Maintaining accurate inventory records across multiple warehouses _______ essential for timely fulfillment.",
                "options": ["are", "is", "were", "have been"],
                "answer": 1,
                "explanation": "真正主詞為動名詞片語 Maintaining...（維持精準紀錄這件事），不要被 warehouses 騙了！動名詞當主詞一律配單數動詞，選 (B) is。"
            },
            {
                "id": "g12_q2",
                "stem": "The number of freelance designers working remotely _______ increased steadily since 2021.",
                "options": ["have", "has", "are", "were"],
                "answer": 1,
                "explanation": "The number of...（…的人數）核心主詞為單數 The number，搭配 since 2021 現在完成式單數助動詞 has，選 (B)。"
            },
            {
                "id": "g12_q3",
                "stem": "The factory manager, along with two safety inspectors, _______ touring the assembly plant today.",
                "options": ["are", "is", "were", "have"],
                "answer": 1,
                "explanation": "along with / together with / as well as 不改變真正主詞單複數，核心主詞為單數 The factory manager，選 (B) is。"
            }
        ]
    },

    # ==================== Phase 2: 分詞、不定詞、連接詞與四大子句 (g13 - g24) ====================
    {
        "unit_id": "g13", "phase": 2, "category": "分詞與動狀詞",
        "title": "分詞形容詞 (-ing vs -ed) 修飾名詞（前位與後位修飾）",
        "shortcut_rule": "分詞放名詞前：表主動/進行中用 V-ing，表被動/已完成用 p.p.；分詞放名詞後（省略 which is/who is）：直接看後面有無受詞，有受詞選 V-ing，無受詞選 p.p.！",
        "key_points": [
            "多益必背前位分詞搭配：existing system (現有系統)、leading manufacturer (領先製造商)、upcoming event (即將到來的活動)、attached document (隨信附檔)、enclosed check (隨函支票)、designated parking area (指定停車區)、revised budget (修訂後預算)、qualified candidates (合格人選)。",
            "後位分詞片語（名詞 + V-ing / p.p.）：Anyone 【attending】 the seminar (後有受詞 the seminar → V-ing)；Products 【manufactured】 in Taiwan (後無受詞 → p.p.)。"
        ],
        "common_traps": "陷阱：看到 existing 以為要被動寫 existed！exist 是不及物動詞無被動，永遠寫 existing（現存的、現有的）！同理 remaining（剩餘的）、lasting（持久的）也永遠用 -ing！",
        "questions": [
            {
                "id": "g13_q1",
                "stem": "Please review the _______ itinerary and let me know if any flight times need adjustment.",
                "options": ["attach", "attaches", "attached", "attaching"],
                "answer": 2,
                "explanation": "行程表是「被附加在信件中的」，the attached itinerary（隨信附上的行程表）為多益書信必背搭配，選 (C)。"
            },
            {
                "id": "g13_q2",
                "stem": "The new software integrates seamlessly with our _______ payroll database.",
                "options": ["exist", "existed", "existing", "existence"],
                "answer": 2,
                "explanation": "exist 為不及物動詞，修飾名詞表示「現有的、既有的」固定使用現在分詞 existing，選 (C)。"
            },
            {
                "id": "g13_q3",
                "stem": "Passengers _______ to international destinations must check in at least three hours prior to departure.",
                "options": ["travel", "traveled", "traveling", "travels"],
                "answer": 2,
                "explanation": "句子已有主要動詞 must check in，此處為省略 who are 的分詞片語修飾 Passengers；旅客主動前往，用現在分詞 traveling，選 (C)。"
            }
        ]
    },
    {
        "unit_id": "g14", "phase": 2, "category": "分詞與動狀詞",
        "title": "情緒分詞動詞陷阱（人 -ed vs 事物 -ing）",
        "shortcut_rule": "「令人…的」事物用 -ing（exciting news, disappointing sales）；「感到…的」人用 -ed（satisfied clients, interested applicants）！",
        "key_points": [
            "常考情緒字家族：satisfy → satisfied (感到滿意的，修飾人) / satisfying 或 satisfactory (令人滿意的，修飾結果或服務)。",
            "impress → impressed (印象深刻的，人) / impressive (令人讚嘆的，表現或建築)。",
            "overwhelm → overwhelmed (忙不過來的，人) / overwhelming (壓倒性的，支持或工作量：overwhelming support)。",
            "confuse → confused (困惑的，人) / confusing (令人困惑的，說明書 confusing instructions)。"
        ],
        "common_traps": "陷阱：a satisfied result (X) → 結果不會自己感到滿意，應寫 a satisfactory / satisfying result！",
        "questions": [
            {
                "id": "g14_q1",
                "stem": "The board found the third-quarter revenue figures quite _______ despite the economic slowdown.",
                "options": ["encourage", "encouraged", "encouraging", "encouragement"],
                "answer": 2,
                "explanation": "found + 受詞 (figures 數據，事物) + 受詞補語；數據「令人振奮」，修飾事物用 -ing，選 (C) encouraging。"
            },
            {
                "id": "g14_q2",
                "stem": "Customers who are not completely _______ with their purchase may return it within 30 days.",
                "options": ["satisfy", "satisfied", "satisfying", "satisfaction"],
                "answer": 1,
                "explanation": "主詞 who 指代 Customers（人），be satisfied with（對…感到滿意），選 (B)。"
            },
            {
                "id": "g14_q3",
                "stem": "Several users complained that the assembly instructions for the desk were overly _______.",
                "options": ["confuse", "confused", "confusing", "confusion"],
                "answer": 2,
                "explanation": "主詞為 instructions（組裝說明，事物），事物「令人困惑」選 (C) confusing。"
            }
        ]
    },
    {
        "unit_id": "g15", "phase": 2, "category": "分詞與動狀詞",
        "title": "句首分詞構句秒殺法",
        "shortcut_rule": "句首是空格、中間有逗號且無連接詞（_______ ..., S + V.）時，直接抓「逗號後面真正的主詞」！主詞主動做該動作（或後有受詞）選 V-ing；主詞被動承受（無受詞）選 p.p.！",
        "key_points": [
            "例 1：【Located】 in the financial district, the hotel attracts business travelers.（飯店「被座落於」be located in → 省略 Being 剩 Located！）",
            "例 2：【Founded】 in 1985, TechCorp has grown into an industry leader.（公司「被創立於」→ Founded！）",
            "例 3：【Realizing】 the error, the accountant immediately issued a corrected invoice.（會計師「主動發現」且後有受詞 the error → Realizing！）"
        ],
        "common_traps": "陷阱：句首沒有連接詞卻選過去式動詞 Founded 或 Located 時要小心，如果逗號後已經有完整 S+V，句首絕對不是一般動詞，而是分詞構句（所以主動絕不能選一般動詞原形或單數 V-s，只能選 V-ing）！",
        "questions": [
            {
                "id": "g15_q1",
                "stem": "_______ just five minutes from the central train station, the Grand Plaza is ideal for conferences.",
                "options": ["Locate", "Locates", "Located", "Locating"],
                "answer": 2,
                "explanation": "逗號後主詞為 the Grand Plaza，飯店座落於某處原為 is located，分詞構句省略連接詞與主詞及 be 動詞，保留過去分詞 Located，選 (C)。"
            },
            {
                "id": "g15_q2",
                "stem": "_______ all safety inspections ahead of schedule, the plant resumed full operation on Monday.",
                "options": ["Pass", "Passed", "Having passed", "Passes"],
                "answer": 2,
                "explanation": "逗號後主詞 the plant 主動通過所有安全檢查（後有受詞 all safety inspections），主動完成分詞構句用 V-ing / Having p.p.，選 (C) Having passed。"
            },
            {
                "id": "g15_q3",
                "stem": "_______ with durable waterproof fabric, this backpack protects laptops in heavy rain.",
                "options": ["Construct", "Constructs", "Constructed", "Constructing"],
                "answer": 2,
                "explanation": "主詞 this backpack（背包）是「被製造構成」，空格後接介系詞 with 無受詞，用過去分詞 Constructed，選 (C)。"
            }
        ]
    },
    {
        "unit_id": "g16", "phase": 2, "category": "分詞與動狀詞",
        "title": "不定詞 (to V) 核心搭配與目的句型",
        "shortcut_rule": "句首空格後有受詞、逗號後是完整 S+V，優先看是否表「為了…」選 To V；看到 plan / decide / expect / afford / fail / refuse / agree / manage / hesitate 後面必接 to V！",
        "key_points": [
            "表目的句首：【To ensure】 accuracy, please double-check all figures.（注意對比分詞構句：如果選 Ensuring 表伴隨，但句意強調「為了確保…」且主要子句常是祈使句 please...，必選 To ensure！）",
            "常考搭配名詞後接 to V：ability to V (能力)、effort/attempt to V (努力/企圖)、decision to V (決定)、right to V (權利)、opportunity to V (機會)、reluctance to V (不情願)。",
            "動詞 + O + to V：allow / enable / encourage / remind / require / instruct / advise / urge + 人 + to V！"
        ],
        "common_traps": "陷阱：句首 _______ delays, please arrive early. 祈使句前表「為了避免延誤」，必選 To avoid delays（不能選 Avoiding）！",
        "questions": [
            {
                "id": "g16_q1",
                "stem": "_______ processing delays, please write your policy number clearly on every page of the claim form.",
                "options": ["Avoid", "Avoided", "Avoiding", "To avoid"],
                "answer": 3,
                "explanation": "主要子句為祈使句 please write...，句首表目的「為了避免（In order to avoid）」，必選不定詞 (D) To avoid。"
            },
            {
                "id": "g16_q2",
                "stem": "The upgraded ticketing app enables commuters _______ seats in less than thirty seconds.",
                "options": ["reserve", "reserved", "reserving", "to reserve"],
                "answer": 3,
                "explanation": "enable + 受詞 + to V（使某人能夠做某事）為固定句型，選 (D) to reserve。"
            },
            {
                "id": "g16_q3",
                "stem": "Small retailers often cannot afford _______ full-time IT security specialists.",
                "options": ["hire", "to hire", "hiring", "hired"],
                "answer": 1,
                "explanation": "afford 後固定接不定詞 to V（負擔得起做某事），選 (B) to hire。"
            }
        ]
    },
    {
        "unit_id": "g17", "phase": 2, "category": "分詞與動狀詞",
        "title": "動名詞必背動詞與「介系詞 to + V-ing」大魔王",
        "shortcut_rule": "看到 look forward to / be committed to / be dedicated to / be devoted to / object to / contribute to / in addition to / prior to，這裡的 to 全部是「介系詞」，後面 100% 選 V-ing 或名詞，選原形動詞就中計了！",
        "key_points": [
            "後接 V-ing 必背商務動詞：consider (考慮)、suggest / recommend (建議，無受詞時接 V-ing！)、postpone / delay / put off (延後)、avoid (避免)、finish / complete (完成)、discontinue (停產/終止)、mind (介意)、appreciate (感激)。",
            "固定慣用語接 V-ing：have difficulty/trouble (in) V-ing、spend time/money V-ing、be busy V-ing、be worth V-ing（值得…）。"
        ],
        "common_traps": "陷阱：We are committed to provide (大錯！) → be committed to 【providing】 quality service！這是多益 Part 5/6 出題率前五名的超級陷阱！",
        "questions": [
            {
                "id": "g17_q1",
                "stem": "GreenLeaf Packaging is committed to _______ plastic waste across its entire supply chain by 2028.",
                "options": ["reduce", "reduces", "reducing", "reduced"],
                "answer": 2,
                "explanation": "be committed to（致力於…）中的 to 為介系詞，後方必須接動名詞 V-ing 或名詞，故選 (C) reducing。"
            },
            {
                "id": "g17_q2",
                "stem": "The steering committee suggested _______ the product launch until after the trade expo.",
                "options": ["postpone", "to postpone", "postponed", "postponing"],
                "answer": 3,
                "explanation": "suggest 後面不直接接 to V，若無 that 子句，直接接動作時必用動名詞 V-ing，選 (D) postponing。"
            },
            {
                "id": "g17_q3",
                "stem": "In addition to _______ competitive salaries, the firm provides generous tuition reimbursement.",
                "options": ["offer", "offers", "offering", "offered"],
                "answer": 2,
                "explanation": "In addition to（除了…之外還）的 to 為介系詞，後接動名詞 offering，選 (C)。"
            }
        ]
    },
    {
        "unit_id": "g18", "phase": 2, "category": "分詞與動狀詞",
        "title": "使役動詞與 Help 句型變化",
        "shortcut_rule": "have / make / let +「人」主動做 → 原形動詞 V；have / get +「物」被處理 → 過去分詞 p.p.！help + (O) + 原形 V 或 to V 皆可！",
        "key_points": [
            "例 1：Please have your assistant 【call】 me.（叫助理打給我 → 主動用原形 call）。",
            "例 2：We need to have the copier 【repaired】 immediately.（讓影印機被修好 → 被動用 p.p. repaired）。",
            "注意 get 不是純使役動詞：get + 人 + 【to V】（說服/請某人做） vs get + 物 + 【p.p.】！"
        ],
        "common_traps": "陷阱：have the contract sign (X) → 合約是被簽署，要寫 have the contract 【signed】！",
        "questions": [
            {
                "id": "g18_q1",
                "stem": "Before traveling abroad, Ms. Lin had her passport _______ at the consular office.",
                "options": ["renew", "renews", "renewing", "renewed"],
                "answer": 3,
                "explanation": "have + 受詞 (her passport 護照，物) + p.p.，護照是「被更新換發」，故選過去分詞 (D) renewed。"
            },
            {
                "id": "g18_q2",
                "stem": "The director had the IT technician _______ the projector before the clients arrived.",
                "options": ["test", "to test", "tested", "testing"],
                "answer": 0,
                "explanation": "had + 人 (the IT technician) + 原形動詞，技師主動測試投影機，選 (A) test。"
            },
            {
                "id": "g18_q3",
                "stem": "Automated billing software helps small clinics _______ administrative errors.",
                "options": ["minimizes", "minimized", "minimize", "minimizing"],
                "answer": 2,
                "explanation": "help + 受詞 + (to) + 原形動詞 V，選項中僅原形 minimize 正確，選 (C)。"
            }
        ]
    },
    {
        "unit_id": "g19", "phase": 2, "category": "連接詞與介系詞",
        "title": "配對連接詞秒殺與平行結構",
        "shortcut_rule": "看到 both 找 and、看到 either 找 or、看到 neither 找 nor、看到 not only 找 but (also)、看到 whether 找 or！而且連接的 A 與 B 詞性必須 100% 對稱平行！",
        "key_points": [
            "必背配對：both A and B（動詞永遠複數！）；either A or B / neither A nor B / not only A but also B（當主詞時，動詞跟靠近它的【B】一致！）。",
            "區分：whether A or B（無論 A 或 B / 是否）；rather A than B。"
        ],
        "common_traps": "陷阱：both A as well as B (X) → both 只能配 and！neither A or B (X) → neither 只能配 nor！",
        "questions": [
            {
                "id": "g19_q1",
                "stem": "Neither the regional manager _______ the store supervisors were informed of the schedule change.",
                "options": ["or", "nor", "and", "but"],
                "answer": 1,
                "explanation": "看到句首 Neither，秒配 nor（既不…也不…），且動詞跟著複數 supervisors 用 were，選 (B)。"
            },
            {
                "id": "g19_q2",
                "stem": "The new warehouse location is ideal because of both its proximity to the port _______ its low rent.",
                "options": ["or", "nor", "and", "also"],
                "answer": 2,
                "explanation": "both A and B 固定配對，選 (C) and。"
            },
            {
                "id": "g19_q3",
                "stem": "Applicants may submit their portfolios either electronically _______ by certified mail.",
                "options": ["and", "nor", "or", "with"],
                "answer": 2,
                "explanation": "either A or B（不是 A 就是 B），且連接兩個副詞結構 electronically 與 by certified mail，選 (C) or。"
            }
        ]
    },
    {
        "unit_id": "g20", "phase": 2, "category": "連接詞與介系詞",
        "title": "讓步黃金鐵三角：Although vs Despite vs However",
        "shortcut_rule": "先看空格後面有沒有「主詞 + 動詞」！有完整 S+V 選連接詞 (Although / Even though)；只有名詞或 V-ing 選介系詞 (Despite / In spite of)；句首加逗號獨立修飾整句選副詞 (However / Nevertheless)！",
        "key_points": [
            "讓步連接詞（+ S + V）：although, though, even though, while (儘管)、whereas (然而，表對比)。",
            "讓步介系詞（+ N / V-ing / the fact that S+V）：despite, in spite of, regardless of（注意 despite 後面絕對不能加 of！）。",
            "轉折副詞（分號 ; ___ , 或 句點 . ___ ,）：however, nevertheless, nonetheless（不能當連接詞直接連兩句而無分號/句點！）。"
        ],
        "common_traps": "陷阱：看到 despite the rain stopped (X) 有動詞 stopped 不能選 despite！看到 in spite of the fact that it rained (O) 因為受詞是名詞 the fact！",
        "questions": [
            {
                "id": "g20_q1",
                "stem": "_______ fierce competition in the telecom sector, StarCom increased its market share by 8 percent.",
                "options": ["Although", "Despite", "However", "Even though"],
                "answer": 1,
                "explanation": "逗號前 fierce competition in the telecom sector 只有名詞片語（無動詞！），必須選介系詞 (B) Despite。"
            },
            {
                "id": "g20_q2",
                "stem": "_______ the prototype performed well in lab tests, engineers recommended one more round of trials.",
                "options": ["Despite", "In spite of", "Although", "Regardless of"],
                "answer": 2,
                "explanation": "空格後 the prototype performed well 具備完整主詞與動詞 performed，必須選連接詞 (C) Although。"
            },
            {
                "id": "g20_q3",
                "stem": "The downtown branch will close on Sunday; _______, ATM services will remain available 24 hours a day.",
                "options": ["although", "despite", "however", "whereas"],
                "answer": 2,
                "explanation": "空格前為分號 (;)，空格後緊接逗號 (,)，此為轉折副詞的標準位置，選 (C) however。"
            }
        ]
    },
    {
        "unit_id": "g21", "phase": 2, "category": "連接詞與介系詞",
        "title": "原因與期間對決：Because vs Due to & While vs During",
        "shortcut_rule": "一樣先找動詞！表原因：有 S+V 選 because / since / as / now that，只有名詞選 due to / because of / owing to / thanks to；表期間：有 S+V 或 V-ing 選 while，只有名詞選 during！",
        "key_points": [
            "必記原因連接詞【now that + S + V】（既然現在…）與【seeing that + S + V】，多益超愛考！",
            "必記原因介系詞：due to / owing to / because of / thanks to / as a result of + 名詞片語。",
            "期間對比：during the conference (介系詞 + 名詞) vs while attending the conference / while she was in Tokyo (連接詞 + V-ing 或子句)！"
        ],
        "common_traps": "陷阱：During staying in London (X) → during 後絕不接 V-ing！要寫 While staying in London！",
        "questions": [
            {
                "id": "g21_q1",
                "stem": "All outdoor maintenance work has been suspended _______ severe thunderstorm warnings.",
                "options": ["because", "since", "due to", "now that"],
                "answer": 2,
                "explanation": "severe thunderstorm warnings 為純名詞片語（warnings 是名詞複數，無動詞），必選介系詞片語 (C) due to。"
            },
            {
                "id": "g21_q2",
                "stem": "_______ the new automated sorting machine is operational, order fulfillment takes half the time.",
                "options": ["Due to", "Because of", "Owing to", "Now that"],
                "answer": 3,
                "explanation": "空格後 the new...machine is operational 有主詞及動詞 is，選連接詞 (D) Now that（既然現在…）。"
            },
            {
                "id": "g21_q3",
                "stem": "Please set your mobile phones to silent mode _______ the presentation.",
                "options": ["while", "during", "when", "whereas"],
                "answer": 1,
                "explanation": "the presentation 為名詞片語，無動詞或 V-ing，選介系詞 (B) during。"
            }
        ]
    },
    {
        "unit_id": "g22", "phase": 2, "category": "連接詞與介系詞",
        "title": "商務條件與預防連接詞（Provided that / In case vs In case of）",
        "shortcut_rule": "多益合約題最愛考「只要…」：provided (that) = providing (that) = as long as + S+V！區分「萬一」：in case / in the event (that) + S+V vs in case of / in the event of + 名詞！",
        "key_points": [
            "provided (that) / providing (that) 不是「提供」，在句中連接子句時意為「只要、倘若（= if / on condition that）」！",
            "unless = if...not（除非），本身已含否定，子句內不再加 not，且遵循「現在代未來」。",
            "once（一旦，連接詞 + S+V） vs upon + N/V-ing（一…就…，介系詞：upon arrival / upon receiving your payment）。"
        ],
        "common_traps": "陷阱：In case of the alarm sounds (X) → sounds 是動詞，應去掉 of 用 In case / In the event that！",
        "questions": [
            {
                "id": "g22_q1",
                "stem": "Full refunds will be issued _______ items are returned in their original packaging within 14 days.",
                "options": ["provided that", "in case of", "despite", "upon"],
                "answer": 0,
                "explanation": "空格後 items are returned 為完整子句，語意為「只要商品在 14 天內原包裝退回」，選條件連接詞 (A) provided that。"
            },
            {
                "id": "g22_q2",
                "stem": "_______ a power outage, the hospital's emergency generators will activate automatically.",
                "options": ["Unless", "Provided that", "In the event of", "Even though"],
                "answer": 2,
                "explanation": "a power outage（停電）為名詞片語，選介系詞片語 (C) In the event of（萬一發生…）。"
            },
            {
                "id": "g22_q3",
                "stem": "_______ arrival at the visitor gate, all contractors must sign in and wear an ID badge.",
                "options": ["Once", "Upon", "When", "While"],
                "answer": 1,
                "explanation": "arrival 為名詞，Upon arrival（一抵達時）為多益超高頻介系詞搭配，選 (B)。"
            }
        ]
    },
    {
        "unit_id": "g23", "phase": 2, "category": "四大子句",
        "title": "形容詞子句與關係代名詞（Whose 秒殺絕招）",
        "shortcut_rule": "先行詞是人配 who/whom，是物配 which；但如果空格夾在「先行詞（人或公司/物皆可！） + _____ + 無冠詞名詞 + 動詞」之間，且前後有所有格關係，100% 秒選 whose！",
        "key_points": [
            "who 後缺「主詞」（緊接動詞）；whom 後缺「受詞」（緊接 S + V）。",
            "whose 不只能代替「人」，也能代替「公司、產品、建築」！例：companies 【whose】 annual revenue exceeds $10M（年營收超過千萬的公司）。",
            "逗號後面（非限定用法 , _____ ...）絕對不能選 that！且介系詞後面（in which / to whom）也絕不能選 that 或 who（人要用 whom）！"
        ],
        "common_traps": "陷阱：看到先行詞是 the laptop（物）就不敢選 whose！錯！a laptop whose battery lasts 15 hours 完全正確！",
        "questions": [
            {
                "id": "g23_q1",
                "stem": "TechStart grants scholarships to students _______ research focuses on renewable energy.",
                "options": ["who", "whom", "whose", "which"],
                "answer": 2,
                "explanation": "students 與後方的無冠詞名詞 research 具所有格關係（學生的研究），且後接動詞 focuses，秒選 (C) whose。"
            },
            {
                "id": "g23_q2",
                "stem": "We apologize to any commuters _______ travel plans were disrupted by this morning's track repairs.",
                "options": ["who", "whom", "whose", "that"],
                "answer": 2,
                "explanation": "commuters 的 travel plans（通勤族的旅遊計畫），前後名詞具所屬關係，選 (C) whose。"
            },
            {
                "id": "g23_q3",
                "stem": "Ms. Alvarez hired two consultants, both of _______ have extensive experience in retail banking.",
                "options": ["who", "whom", "that", "them"],
                "answer": 1,
                "explanation": "逗號前後無連接詞连接兩動詞（hired 與 have），故不能選代名詞 them（會變逗號誤接）；必須用關係代名詞，且置於介系詞 of 後指人，必選 (B) whom。"
            }
        ]
    },
    {
        "unit_id": "g24", "phase": 2, "category": "四大子句",
        "title": "關係副詞 (where/when) 與名詞子句 (what vs that)",
        "shortcut_rule": "先行詞是地點但後面子句「不缺主詞也不缺受詞」選 where (= in/at which)；空格前「沒有名詞先行詞」（在動詞或介系詞後），後缺主/受詞意為「所…的事物」選 what，後句子完整選 that！",
        "key_points": [
            "對比：the city 【which】 we visited (visited 缺受詞 → which) vs the city 【where】 our headquarters is located (被動句完整不缺受詞 → where / in which)！",
            "名詞子句對比：We know 【that】 the market is changing. (後句完整 → that) vs Please tell us 【what】 you need. (need 缺受詞，且前無先行詞 → what = the thing which)！"
        ],
        "common_traps": "陷阱：看到先行詞是 the hotel 就秒選 where，沒檢查後面是 _____ offers free Wi-Fi（缺主詞，要選 which/that）！",
        "questions": [
            {
                "id": "g24_q1",
                "stem": "The historic building _______ our law firm has operated for forty years will be renovated next spring.",
                "options": ["which", "that", "where", "what"],
                "answer": 2,
                "explanation": "先行詞為 building，後面子句 our law firm has operated（operate 為不及物動詞，子句結構完整無缺受詞），意為 in which，故選關係副詞 (C) where。"
            },
            {
                "id": "g24_q2",
                "stem": "Customer feedback helps our product designers understand _______ features buyers value most.",
                "options": ["that", "what", "who", "where"],
                "answer": 1,
                "explanation": "understand 後接名詞子句，what features（什麼功能，what 作疑問形容詞修飾 features，作 value 的受詞），選 (B) what。"
            },
            {
                "id": "g24_q3",
                "stem": "The audit confirmed _______ all financial transactions complied with international standards.",
                "options": ["what", "which", "that", "whose"],
                "answer": 2,
                "explanation": "confirmed 後接名詞子句作受詞，all financial transactions complied with... 結構與語意完全完整，選連接詞 (C) that。"
            }
        ]
    },

    # ==================== Phase 3: 金色證書高階句型與 Part 6/7 破題策略 (g25 - g36) ====================
    {
        "unit_id": "g25", "phase": 3, "category": "高分特殊句型",
        "title": "商務建議／要求假設語氣（原形動詞陷阱！）",
        "shortcut_rule": "看到「建議 (suggest/recommend/propose)、要求 (request/require/ask/demand)、堅持 (insist)」或形容詞「重要的/必要的 (essential/vital/imperative/important/necessary)」後接 that 子句時，子句動詞省略了 should，不論主詞單複數或過去式，一律選【原形動詞 V】（被動選【be + p.p.】）！",
        "key_points": [
            "公式：S + suggest/request/require/insist + that + S + (should) + 【原形動詞 V / be p.p. / not V】。",
            "例：The auditor recommended that the manager 【review】 (不加 s，也不加 ed!) the expense reports.",
            "例：It is imperative that every visitor 【be accompanied】 (直接用原形 be!) by a staff member."
        ],
        "common_traps": "陷阱：看到主詞是 every employee 單數、前面動詞是 requested 過去式，90% 考生會誤選 submits 或 submitted，金色證書高手直接秒選原形 submit！",
        "questions": [
            {
                "id": "g25_q1",
                "stem": "The safety inspector insisted that the faulty wiring _______ replaced before the store reopens.",
                "options": ["is", "was", "be", "been"],
                "answer": 2,
                "explanation": "insisted that 引導要求/堅持子句，動詞省略 should 用原形；被動語態應為 (should) be replaced，故秒選原形 (C) be！"
            },
            {
                "id": "g25_q2",
                "stem": "City regulations require that every restaurant owner _______ a valid health inspection certificate.",
                "options": ["display", "displays", "displayed", "displaying"],
                "answer": 0,
                "explanation": "require that S + (should) + 原形動詞，即使主詞 every restaurant owner 為單數，仍必須選原形 (A) display。"
            },
            {
                "id": "g25_q3",
                "stem": "It is essential that confidential client data _______ shared on public Wi-Fi networks.",
                "options": ["is not", "was not", "not be", "not to be"],
                "answer": 2,
                "explanation": "It is essential that S + (should) not + 原形動詞，否定直接放原形 be 前面成 not be shared，選 (C)。"
            }
        ]
    },
    {
        "unit_id": "g26", "phase": 3, "category": "高分特殊句型",
        "title": "假設語氣與條件句省略 If 倒裝（Should / Had 句首秒殺）",
        "shortcut_rule": "多益商務信結尾最愛考：【Should】 you have any questions / need further assistance, please contact us.（= If you should... 萬一您有問題）！過去相反倒裝則是：【Had】 + S + p.p., S + would have p.p.！",
        "key_points": [
            "萬一（未來可能性假設倒裝）：Should + S + 原形動詞 V ..., 祈使句 / will V.（句首看到 _____ you need/have/require..., 逗號後是 please...，1 秒選 Should！）。",
            "與過去事實相反：If + S + had p.p. → 省略 If 倒裝為【Had + S + p.p.】, S + would/could have p.p.。"
        ],
        "common_traps": "陷阱：句尾是句號而非問號！Should you require further details, please feel free to call. 不是疑問句，而是省略 If 的條件句倒裝！",
        "questions": [
            {
                "id": "g26_q1",
                "stem": "_______ you encounter any technical issues during installation, please call our 24-hour helpline.",
                "options": ["Would", "Could", "Should", "Might"],
                "answer": 2,
                "explanation": "多益超高頻書信句型：Should you + 原形動詞 (= If you should...)，後接祈使句且句尾為句號，秒選 (C) Should！"
            },
            {
                "id": "g26_q2",
                "stem": "_______ we known about the port strike earlier, we would have shipped the goods by air.",
                "options": ["Have", "Had", "Should", "Were"],
                "answer": 1,
                "explanation": "主要子句為 would have shipped（與過去事實相反），條件子句原為 If we had known...，省略 If 倒裝將 Had 移至句首，選 (B) Had。"
            },
            {
                "id": "g26_q3",
                "stem": "If the venue had been booked a month earlier, we _______ a 15 percent early-bird discount.",
                "options": ["received", "will receive", "would receive", "would have received"],
                "answer": 3,
                "explanation": "If 子句為過去完成式 had been booked（與過去事實相反），主要子句對應 would/could have + p.p.，選 (D)。"
            }
        ]
    },
    {
        "unit_id": "g27", "phase": 3, "category": "高分特殊句型",
        "title": "比較級與最高級進階修飾語",
        "shortcut_rule": "very 絕對不能修飾比較級！空格後看到比較級 (more... / -er)，必選 much / far / even / still / a lot / significantly / considerably / slightly！看到 the + 最高級前，選 by far！",
        "key_points": [
            "比較級強化副詞：much / far / even / significantly / substantially / considerably + 比較級 + than。",
            "最高級常見結構：by far + the + 最高級；one of the + 最高級 + 【複數名詞】。",
            "雙重比較句型：The + 比較級 + S + V, the + 比較級 + S + V（越…，就越…）。"
        ],
        "common_traps": "陷阱：看到空格後是 faster / more efficient 就習慣性選 very 或 quite（錯！），要選 much / far / considerably！",
        "questions": [
            {
                "id": "g27_q1",
                "stem": "The new laser printer processes color graphics _______ faster than our previous model.",
                "options": ["very", "so", "too", "much"],
                "answer": 3,
                "explanation": "faster 為比較級，(A)(B)(C) 皆只修飾原級，僅 (D) much 可修飾比較級。"
            },
            {
                "id": "g27_q2",
                "stem": "SolarWave's latest battery pack is _______ the lightest portable charger on the market today.",
                "options": ["by far", "more than", "as much", "even"],
                "answer": 0,
                "explanation": "空格後為 the lightest（最高級），by far + the + 最高級（無疑是／顯然最…）為固定高分搭配，選 (A)。"
            },
            {
                "id": "g27_q3",
                "stem": "Ms. Kim is recognized as one of the most experienced financial _______ in East Asia.",
                "options": ["analyst", "analysts", "analyze", "analysis"],
                "answer": 1,
                "explanation": "one of the + 最高級 + 【可數複數名詞】（最資深的分析師之一），必選複數 (B) analysts。"
            }
        ]
    },
    {
        "unit_id": "g28", "phase": 3, "category": "高分介系詞與用字",
        "title": "時間與生效介系詞精準辨析（By vs Until / Within / Throughout / Effective）",
        "shortcut_rule": "「截止在某時間點之前完成一次性動作（繳交、報名、抵達）」選 by；「動作狀態持續一直到某時間點才結束（營業、留任、等）」選 until！一段時間內完成選 within（如 within 5 business days）！",
        "key_points": [
            "by Friday（週五前完成，一次性動作：submit / apply / notify / pay） vs until Friday（持續到週五：stay open / remain valid / postpone until）。",
            "throughout + 時間/地點：(1) 整個期間自始至終（throughout the year 整年）；(2) 遍及各處（throughout the country 全國各地）。",
            "effective + 日期 / immediately：自…起生效（例：Effective May 1, parking rates will increase. 超高頻公告開頭！）。"
        ],
        "common_traps": "陷阱：until 5 business days (X) → 後接「一段時間長度」表示在幾天之內，必須選 within 5 business days（或在幾天後用 in 5 days）！",
        "questions": [
            {
                "id": "g28_q1",
                "stem": "All expense claims for the third quarter must be submitted to accounting _______ October 5.",
                "options": ["until", "by", "within", "during"],
                "answer": 1,
                "explanation": "be submitted（繳交）為一次性截止動作，October 5 為時間點，「在 10 月 5 日前截止」選 (B) by。"
            },
            {
                "id": "g28_q2",
                "stem": "Online orders are typically dispatched _______ two business days of payment confirmation.",
                "options": ["by", "until", "within", "since"],
                "answer": 2,
                "explanation": "two business days 為一段時間長度，「在兩個工作天之內」出貨，選 (C) within。"
            },
            {
                "id": "g28_q3",
                "stem": "_______ January 1, all visitors will be required to register through the digital kiosk in the lobby.",
                "options": ["Effective", "Effectively", "Effectiveness", "Effect"],
                "answer": 0,
                "explanation": "Effective + 日期（自某月某日起生效）為多益公告必背準介系詞用法，選 (A) Effective。"
            }
        ]
    },
    {
        "unit_id": "g29", "phase": 3, "category": "高分介系詞與用字",
        "title": "商務必背複合介系詞片語",
        "shortcut_rule": "複合介系詞考的是固定搭配精準度！把這 8 組當單字背熟，看到關鍵字直接配對得分！",
        "key_points": [
            "in accordance with / in compliance with（依據、遵照法規或政策）",
            "on behalf of（代表某人或公司）",
            "in charge of / responsible for（負責…）",
            "prior to（在…之前 = before） vs subsequent to（在…之後 = after）",
            "aside from / apart from（除了…之外）",
            "regardless of（不論、不管）",
            "by means of（藉由…方式） / at the expense of（以犧牲…為代價 / 由…付費）"
        ],
        "common_traps": "陷阱：in compliance to (X) → 必配 with！responsible of (X) → 必配 for！in charge for (X) → 必配 of！",
        "questions": [
            {
                "id": "g29_q1",
                "stem": "_______ the Board of Directors, I would like to thank all employees for a record-breaking year.",
                "options": ["In charge of", "On behalf of", "Regardless of", "By means of"],
                "answer": 1,
                "explanation": "「代表董事會向全體員工致謝」，選 (B) On behalf of。"
            },
            {
                "id": "g29_q2",
                "stem": "Hazardous materials must be disposed of strictly in _______ with municipal environmental laws.",
                "options": ["accordance", "according", "accord", "accorded"],
                "answer": 0,
                "explanation": "in accordance with（依據、依照）為固定片語（若用 according 則是 according to，前無 in 後無 with），選 (A)。"
            },
            {
                "id": "g29_q3",
                "stem": "Admission to the career expo is free for all university students, _______ their academic major.",
                "options": ["prior to", "on behalf of", "regardless of", "in compliance with"],
                "answer": 2,
                "explanation": "不論主修科系為何皆免費入場，選 (C) regardless of（不論、不管）。"
            }
        ]
    },
    {
        "unit_id": "g30", "phase": 3, "category": "高分介系詞與用字",
        "title": "數量詞與限定詞陷阱（Most vs Almost / Another vs Other）",
        "shortcut_rule": "almost 是「副詞（幾乎）」，後面絕不能直接接複數名詞（Almost employees X → 必須寫 Almost all employees）；most 才能當形容詞直接接複數名詞（Most employees）！",
        "key_points": [
            "正確寫法：Most + Ns（大多數…） / Most of the + Ns（這些…當中的大多數） / Almost all (of the) + Ns / Almost every + 單數名詞！",
            "another + 單數可數名詞（泛指另一個，三者以上不特定） vs other + 複數名詞 / 不可數名詞（其他的） vs the other + 單/複數（兩者中的另一個，或剩餘全部特定的）！",
            "each other / one another（彼此，只能當受詞，不能當主詞）。"
        ],
        "common_traps": "陷阱：Almost participants enjoyed the tour (大錯！) → 選 Most participants！We need other technician (X) → 單數 technician 前選 another！",
        "questions": [
            {
                "id": "g30_q1",
                "stem": "_______ survey respondents indicated that flexible working hours improved their productivity.",
                "options": ["Almost", "Most", "Most of", "Mostly"],
                "answer": 1,
                "explanation": "空格後直接接無冠詞複數名詞 survey respondents：(A) Almost 為副詞不能直接接名詞；(C) Most of 後須有 the/these/our 等限定詞；故選 (B) Most。"
            },
            {
                "id": "g30_q2",
                "stem": "Because the main conference room was occupied, we moved the interview to _______ room down the hall.",
                "options": ["other", "others", "another", "each other"],
                "answer": 2,
                "explanation": "room 為單數可數名詞，泛指「另一間會議室」，必選 (C) another（other 後接複數名詞）。"
            },
            {
                "id": "g30_q3",
                "stem": "_______ all tickets for the charity concert were sold out within two hours of release.",
                "options": ["Most", "Mostly", "Almost", "Near"],
                "answer": 2,
                "explanation": "空格後有形容詞/限定詞 all，修飾 all 表示「幾乎全部」必須用副詞 (C) Almost（Almost all tickets）。"
            }
        ]
    },
    {
        "unit_id": "g31", "phase": 3, "category": "高分特殊句型",
        "title": "否定副詞放句首的倒裝結構",
        "shortcut_rule": "當 Never / Seldom / Rarely / Hardly / Scarcely / Not only / Under no circumstances / Only + 副詞片語 放在句首時，後面主詞與助動詞必須像疑問句一樣【倒裝：助動詞 (has/did/will/can/is) + S + V】！",
        "key_points": [
            "例：Rarely 【have we seen】 (不寫 we have seen!) such rapid growth in a single quarter.",
            "例：Not only 【did the team finish】 early, but it also stayed under budget.",
            "例：Under no circumstances 【should passwords be】 shared with external vendors."
        ],
        "common_traps": "陷阱：句首看到 Seldom 或 Not only，順著直述語序選 we have 或 the company did 就掉進陷阱了！",
        "questions": [
            {
                "id": "g31_q1",
                "stem": "Seldom _______ received so many positive reviews for a newly launched software update.",
                "options": ["we have", "have we", "we did", "did we"],
                "answer": 1,
                "explanation": "否定頻率副詞 Seldom 置於句首須倒裝（助動詞 + 主詞），且後方為過去分詞 received，搭配現在完成式倒裝 have we received，選 (B)。"
            },
            {
                "id": "g31_q2",
                "stem": "Under no circumstances _______ temporary contractors access the financial server without authorization.",
                "options": ["should", "they should", "to", "having"],
                "answer": 0,
                "explanation": "Under no circumstances（在任何情況下都絕不…）放句首，後接助動詞 + 主詞 (temporary contractors) + 原形動詞 (access)，選 (A) should。"
            },
            {
                "id": "g31_q3",
                "stem": "Not only _______ manufacturing costs, but the new robotic arm also improves workplace safety.",
                "options": ["it reduces", "reduces it", "does it reduce", "it does reduce"],
                "answer": 2,
                "explanation": "Not only 放句首連接子句時必須倒裝：助動詞 does + 主詞 it + 原形動詞 reduce，選 (C)。"
            }
        ]
    },
    {
        "unit_id": "g32", "phase": 3, "category": "高分介系詞與用字",
        "title": "多益十大易混淆及物／不及物動詞與雙結構動詞",
        "shortcut_rule": "背熟兩組黃金區分：(1) 不加介系詞的及物動詞：discuss / mention / contact / reach / await / attend / enter；(2) 必須接「人」才能接事的通知類動詞：inform / notify / remind / assure / convince +【人】+ of / that！",
        "key_points": [
            "rise - rose - risen (vi. 自然上升，後無受詞：Prices rose.) vs raise - raised - raised (vt. 調高/籌募/提出，後必有受詞：raise prices / raise funds / raise a question)！",
            "await (= wait for)：await your reply（直接接受詞，絕不加 for） vs wait for your reply！",
            "inform / notify / remind / assure + 【人 (受詞)】 + of N / that S+V（絕不能寫 inform that... 漏掉「人」；announce / explain 則剛好相反，直接寫 announce that... 或 explain to sb. that...，不能直接寫 explain me X）！"
        ],
        "common_traps": "陷阱：We informed that the flight was delayed (X) → inform 後面沒接「人」一定錯（除非被動 We were informed that...）；沒有受詞「人」時要選 announced / stated / indicated！",
        "questions": [
            {
                "id": "g32_q1",
                "stem": "Because fuel costs have _______ sharply this year, several airlines have added a surcharge.",
                "options": ["raise", "raised", "risen", "aroused"],
                "answer": 2,
                "explanation": "空格後為副詞 sharply（無受詞！），表示成本「自然上漲」，用不及物動詞 rise 的過去分詞 risen，選 (C)。"
            },
            {
                "id": "g32_q2",
                "stem": "The hotel manager _______ guests that the rooftop pool would be closed for cleaning on Tuesday.",
                "options": ["announced", "explained", "notified", "spoke"],
                "answer": 2,
                "explanation": "空格後緊接「人（guests）」再接 that 子句！announced 與 explained 不能直接接人作間接受詞（須加 to guests），僅 notified + 人 + that 正確，選 (C)！"
            },
            {
                "id": "g32_q3",
                "stem": "We eagerly _______ your feedback on the sample fabrics we sent last Wednesday.",
                "options": ["wait", "await", "look", "hope"],
                "answer": 1,
                "explanation": "空格後直接接名詞受詞 your feedback（無介系詞 for/to），await = wait for 為及物動詞，選 (B) await。"
            }
        ]
    },
    {
        "unit_id": "g33", "phase": 3, "category": "Part 6/7 破題策略",
        "title": "Part 6 段落填空破題法（一）：跨句時態線索與代名詞指涉",
        "shortcut_rule": "做 Part 6 千萬別只看挖空那一句！遇到「時態題」與「代名詞/限定詞題 (this/these/such/another)」，答案線索 90% 藏在【前一句】或【文章開頭第一句的背景設定】！",
        "key_points": [
            "跨句時態定位：前句說 Last month we launched X. 下一句說 Since then, customer ratings 【have improved】. 或是 Next week, technicians 【will upgrade】 it.",
            "this / these / such + 名詞回指法：當選項出現 This initiative / Such measures / Another advantage 時，去前一句找有沒有提到「某項新計畫 / 幾項措施 / 第一個優點」！"
        ],
        "common_traps": "陷阱：單句看起來過去式、現在式、未來式都通順，沒看前一句的 Previously 或 Starting next Monday 就亂猜！",
        "questions": [
            {
                "id": "g33_q1",
                "stem": "[Part 6 節錄] Last April, Metro Bank introduced biometric login for mobile users. Since that rollout, unauthorized account access _______ by 75 percent.",
                "options": ["drops", "dropped", "has dropped", "will drop"],
                "answer": 2,
                "explanation": "前句給出過去起點 Last April，本句開頭 Since that rollout（自從那次推出以來）連接過去到現在，必選現在完成式 (C) has dropped。"
            },
            {
                "id": "g33_q2",
                "stem": "[Part 6 節錄] First, online check-in saves travelers time at the counter. _______ benefit is the ability to select preferred seating free of charge.",
                "options": ["Other", "Others", "Another", "The others"],
                "answer": 2,
                "explanation": "前句剛講第一個好處（First...），本句單數名詞 benefit 指眾多好處中的「另一個好處」，選 (C) Another。"
            },
            {
                "id": "g33_q3",
                "stem": "[Part 6 節錄] Please submit your meal preference by Friday. _______ information will help our caterer prepare enough vegetarian dishes.",
                "options": ["These", "Those", "This", "Many"],
                "answer": 2,
                "explanation": "回指前一句的 your meal preference，且 information 為不可數名詞（單數限定詞），選 (C) This。"
            }
        ]
    },
    {
        "unit_id": "g34", "phase": 3, "category": "Part 6/7 破題策略",
        "title": "Part 6 段落填空破題法（二）：轉折副詞與「四選一長句插入題」",
        "shortcut_rule": "解「句子插入題」三大黃金線索：(1) 代名詞指涉（it / they / this / he 指前句誰？）；(2) 正反情緒轉折（前句講問題，後句講解決方案）；(3) 嚴禁出現「上下文根本沒提過的突兀新細節」！",
        "key_points": [
            "高頻句間邏輯副詞：Therefore / Consequently / As a result (因果)；Nevertheless / Even so / On the other hand (轉折對比)；Furthermore / Moreover / Likewise (遞進類比)；Meanwhile (與此同時)；For instance (舉具體數字/人名例證)。",
            "長句插入題秒刪法：如果某選項主詞時態跟前後文不一致，或把「顧客」與「員工」視角搞反（例如對外給顧客的信突然講內部員工考績），立刻刪掉！"
        ],
        "common_traps": "陷阱：插入題常放一個「含有跟前句一模一樣單字（Word-match trap）」但語意矛盾的誘答選項！務必檢查邏輯因果而非只看同字！",
        "questions": [
            {
                "id": "g34_q1",
                "stem": "[Part 6 節錄] Demand for our ergonomic chairs has doubled this quarter. _______, we are adding a second production shift at our Tainan factory.",
                "options": ["Nevertheless", "Otherwise", "Consequently", "Instead"],
                "answer": 2,
                "explanation": "前句「需求翻倍（因）」，後句「加開第二班生產線（果）」，因果關係選 (C) Consequently（因此）。"
            },
            {
                "id": "g34_q2",
                "stem": "[Part 6 插入題] Thank you for subscribing to CloudDesk Pro. _______ Simply enter code WELCOME20 at checkout to claim this offer.",
                "options": [
                    "Unfortunately, your subscription expired last month.",
                    "As a new member, you are eligible for 20% off any add-on storage plan.",
                    "Our headquarters relocated to Seattle three years ago.",
                    "Several technicians will visit your office tomorrow."
                ],
                "answer": 1,
                "explanation": "後句出現關鍵指涉詞 this offer（這項優惠）與折扣碼 WELCOME20，前句必先提及新會員享有 20% 折扣優惠，故選 (B)。"
            },
            {
                "id": "g34_q3",
                "stem": "[Part 6 節錄] Please back up all desktop files before 6:00 P.M. tonight. _______, unsaved documents may be lost during the server reboot.",
                "options": ["Otherwise", "Likewise", "Furthermore", "Previously"],
                "answer": 0,
                "explanation": "前句交代必須做的事（備份檔案），後句說明「否則（若不這麼做）」會發生的後果，必選 (A) Otherwise。"
            }
        ]
    },
    {
        "unit_id": "g35", "phase": 3, "category": "Part 6/7 破題策略",
        "title": "Part 7 單篇閱讀提速法：書信目的題與即時通訊「口語意圖題」",
        "shortcut_rule": "Part 7 務必「先看題幹（不看選項）抓關鍵字」再掃讀文章！主旨題（Why was the email written?）85% 答案在第一段前兩句（但注意 However 後才是真正目的！）；意圖題（What does X mean when she writes '...'?）必讀該句的【前一句 + 後一句】！",
        "key_points": [
            "主旨題標準換句話說（Paraphrasing）：I am writing to let you know that the workshop has been moved to Room 302 → 正解：To announce a venue change（宣布場地變更）。",
            "Chat 訊息意圖題：當同事問 Can you cover my shift on Friday? 另一人回 I'll be in Kaohsiung all week. → 真正意圖不是聊旅遊，而是【婉拒請求（She cannot take the shift）】！"
        ],
        "common_traps": "陷阱：Email 第一句常先客套（Thank you for your order last week.），誘答選項會寫 To thank a customer，千萬看第二句 However, item #402 is currently out of stock. 真正目的是通知缺貨！",
        "questions": [
            {
                "id": "g35_q1",
                "stem": "[Email 開頭] 'Thank you for applying to Apex Design. While your portfolio is impressive, we have chosen a candidate with more retail experience.' What is the purpose of the email?",
                "options": [
                    "To offer an applicant a job interview",
                    "To request additional portfolio samples",
                    "To inform an applicant of a hiring decision",
                    "To advertise a new retail position"
                ],
                "answer": 2,
                "explanation": "第一句客套感謝應徵，第二句說明已錄取其他人選（婉拒通知），換句話說即為 (C) 通知應徵者徵才結果。"
            },
            {
                "id": "g35_q2",
                "stem": "[Chat 對話] Ken: 'Should we order 50 printed binders for tomorrow's client pitch?' / Mina: 'Only six people confirmed they're attending in person.' What does Mina imply?",
                "options": [
                    "The meeting has been canceled.",
                    "Fewer binders are needed than Ken suggested.",
                    "She will print the binders herself tonight.",
                    "Six clients requested digital copies."
                ],
                "answer": 1,
                "explanation": "Ken 問要不要印 50 本資料夾，Mina 說只有 6 個人確認實體出席，言下之意是「不需要印到 50 本那麼多」，選 (B)。"
            },
            {
                "id": "g35_q3",
                "stem": "在多益閱讀中，若原文寫 'Complimentary refreshments will be served in the lobby'，選項最可能如何換句話說（Paraphrase）？",
                "options": [
                    "Guests must pay for meals in advance.",
                    "The hotel lobby is undergoing renovation.",
                    "Free snacks and drinks will be provided.",
                    "Attendees should bring their own beverages."
                ],
                "answer": 2,
                "explanation": "complimentary = free of charge（免費的），refreshments = light snacks and drinks（茶點飲料），be served = be provided，多益核心同義替換選 (C)。"
            }
        ]
    },
    {
        "unit_id": "g36", "phase": 3, "category": "Part 6/7 破題策略",
        "title": "Part 7 雙篇與三篇閱讀（交叉比對題 60 秒破解法）",
        "shortcut_rule": "雙篇／三篇閱讀（5 題組）一定有 1~2 題「跨篇橋樑題」！找橋樑最快的方法是抓【共同編號（Order # / Room / Flight / Model）、人名職稱、日期金額】，把第一篇的條件代入第二篇的表格即可秒破！",
        "key_points": [
            "典型組合 1：第 1 篇「飯店場地價目表（依人數收費）」＋ 第 2 篇「客戶 Email 說我們有 85 人且需要投影機」→ 問客戶最後選哪一廳或付多少錢！",
            "典型組合 2：第 1 篇「出貨單 Invoice」＋ 第 2 篇「客戶客訴信說某尺寸少寄」＋ 第 3 篇「客服回信補償折價券」→ 透過商品代碼交叉對照找答案！",
            "時間分配鐵律：Part 5（30 題）限時 10~12 分鐘、Part 6（16 題）限時 8~10 分鐘，留足 53~55 分鐘給 Part 7（54 題），金色證書輕鬆寫完！"
        ],
        "common_traps": "陷阱：只看單一篇的數字就選答案，沒注意到第二篇 Email 裡說「我們趕在早鳥截止日前報名了（享有 10% 折扣）」或「臨時改了日期」！",
        "questions": [
            {
                "id": "g36_q1",
                "stem": "[雙篇濃縮] 價目表：Hall A (最多50人, $400) / Hall B (最多100人, $700) / Hall C (最多200人, $1,200)。Email：'We expect 75 attendees for our workshop and want the most economical room that fits everyone.' 該選哪一廳？",
                "options": ["Hall A", "Hall B", "Hall C", "Hall A and Hall C"],
                "answer": 1,
                "explanation": "交叉比對：Email 條件為 75 人且要容納得下最省錢的廳；代入價目表 Hall A 僅 50 人不夠，Hall B 可容納 100 人且比 Hall C 便宜，故選 (B) Hall B。"
            },
            {
                "id": "g36_q2",
                "stem": "[雙篇濃縮] 公告：'Orders over $150 qualify for free express shipping; otherwise shipping is $15.' 收據：Ms. Cho 買了 $135 的辦公椅並選擇 express shipping。請問總付款金額為？",
                "options": ["$135", "$150", "$165", "$120"],
                "answer": 1,
                "explanation": "交叉比對：$135 未滿 $150 免運門檻，須加收 $15 運費，$135 + $15 = $150，選 (B)。"
            },
            {
                "id": "g36_q3",
                "stem": "想穩拿多益閱讀 400+（總分 800+ 金色證書），Part 5（30 題）與 Part 6（16 題）合計最理想應控制在幾分鐘內完成？",
                "options": ["35～40 分鐘", "28～32 分鐘", "18～22 分鐘", "45 分鐘以上"],
                "answer": 2,
                "explanation": "多益閱讀總長 75 分鐘，Part 5+6 共 46 題必須控制在 18～22 分鐘內秒殺完成，才能保留 53～55 分鐘從容應對 Part 7 的 54 題長篇與多篇閱讀！"
            }
        ]
    }
]

def build_grammar():
    out_path = os.path.join(DATA_DIR, "grammar_units.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(GRAMMAR_UNITS, f, ensure_ascii=False, indent=2)
    total_q = sum(len(u["questions"]) for u in GRAMMAR_UNITS)
    print(f"Generated {len(GRAMMAR_UNITS)} grammar units ({total_q} practice questions) -> {out_path}")

if __name__ == "__main__":
    build_grammar()
