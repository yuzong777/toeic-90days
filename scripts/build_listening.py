import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

LISTENING_LABS = [
    # ==================== Phase 1: 發音連音基礎 & Part 1-2 直球必拿分 (l01 - l08) ====================
    {
        "lab_id": "l01", "phase": 1, "accent": "en-US", "accent_label": "美式口音 (US)",
        "title": "Part 1 動作進行 vs 物品狀態陷阱 (being p.p. vs been p.p.)",
        "listening_tip": "Part 1 圖片中「沒有人」時，若聽到 is being + p.p.（正在被人…）100% 立刻刪掉！只有 has been + p.p. 或 is + p.p. 才能描述無人圖片的完成狀態。仔細聽連音中微弱的 'being'！",
        "dictations": [
            {
                "id": "l01_d1",
                "full_en": "Several chairs have been stacked in the corner of the patio.",
                "masked_en": "Several chairs have been _______ in the corner of the patio.",
                "zh": "好幾張椅子已經被堆疊在露台角落。",
                "answer": "stacked",
                "choices": ["stacked", "sacked", "stayed", "tracked"]
            },
            {
                "id": "l01_d2",
                "full_en": "A technician is adjusting the height of the monitor.",
                "masked_en": "A technician is _______ the height of the monitor.",
                "zh": "一位技術員正在調整螢幕的高度。",
                "answer": "adjusting",
                "choices": ["adjusting", "addressing", "attaching", "assessing"]
            }
        ],
        "part2_drills": [
            {
                "id": "l01_p1",
                "question_en": "Is the conference room being set up right now?",
                "question_zh": "會議室現在正在佈置嗎？",
                "options_en": [
                    "No, it was prepared earlier this morning.",
                    "Yes, the conference was very informative.",
                    "A set of six chairs."
                ],
                "options_zh": [
                    "不，今天早上稍早就已經準備好了。",
                    "是的，那場研討會資訊非常豐富。（近音/時態陷阱）",
                    "一組六張椅子。（set 同字陷阱）"
                ],
                "answer": 0,
                "explanation": "問現在是否正在佈置，(A) 回答早上已經準備好了，時態與語意完美呼應；(B)(C) 為重複 conference 與 set 的典型同字誘答。"
            },
            {
                "id": "l01_p2",
                "question_en": "Have the quarterly catalogs been mailed out yet?",
                "question_zh": "本季的型錄已經寄出了嗎？",
                "options_en": [
                    "Check your e-mail inbox.",
                    "Not yet, we're still waiting for the mailing labels.",
                    "At the post office on Main Street."
                ],
                "options_en_note": "",
                "options_zh": [
                    "檢查你的電子郵件收件匣。（mail 同根陷阱）",
                    "還沒，我們還在等郵寄標籤。",
                    "在主街的郵局。（誤答 Where）"
                ],
                "answer": 1,
                "explanation": "Have...yet? 詢問完成與否，(B) Not yet 明確回答尚未寄出並補充原因。"
            }
        ],
        "passage_drill": {
            "id": "l01_c1",
            "type": "Part 3 短對話",
            "script_en": "Woman: Excuse me, is anyone sitting at this table? All the other booths in the cafeteria are full.\nMan: Go right ahead. My colleague just left for a client meeting, so this seat is free.",
            "script_zh": "女：不好意思，這張桌子有人坐嗎？員工餐廳其他座位都滿了。\n男：請坐吧。我同事剛去開客戶會議，所以這個位子是空的。",
            "questions": [
                {
                    "stem": "Where most likely are the speakers?",
                    "options": ["At a boarding gate", "In a company cafeteria", "In a furniture showroom", "At a client's office"],
                    "answer": 1,
                    "explanation": "女士明確提到 All the other booths in the cafeteria are full。"
                },
                {
                    "stem": "What does the man allow the woman to do?",
                    "options": ["Borrow a chair", "Join a client meeting", "Take an available seat", "Order lunch first"],
                    "answer": 2,
                    "explanation": "Go right ahead... this seat is free 表示請對方直接坐下。"
                }
            ]
        }
    },
    {
        "lab_id": "l02", "phase": 1, "accent": "en-GB", "accent_label": "英式口音 (UK)",
        "title": "英美發音差異必考字 (Schedule / Clerk / Advertisement)",
        "listening_tip": "英式口音三大特徵：(1) 字尾 -r 不捲舌（car, center, order）；(2) 字母 a 常發後母音 /ɑː/（staff, pass, branch, ask）；(3) 特定單字重音不同：schedule 英音讀 /ˈʃedjuːl/、advertisement 重音在第二音節、clerk 英音讀 /klɑːk/（像 clock）！",
        "dictations": [
            {
                "id": "l02_d1",
                "full_en": "Please ask the front desk clerk for a revised train schedule.",
                "masked_en": "Please ask the front desk _______ for a revised train _______.",
                "zh": "請向櫃檯人員索取修訂後的火車時刻表。",
                "answer": "clerk / schedule",
                "choices": ["clerk / schedule", "clock / school", "client / shuttle", "chef / voucher"]
            },
            {
                "id": "l02_d2",
                "full_en": "We placed an advertisement in the financial newspaper.",
                "masked_en": "We placed an _______ in the financial newspaper.",
                "zh": "我們在財經報紙上刊登了一則廣告。",
                "answer": "advertisement",
                "choices": ["advertisement", "advancement", "appointment", "announcement"]
            }
        ],
        "part2_drills": [
            {
                "id": "l02_p1",
                "question_en": "Could you forward me the updated project schedule?",
                "question_zh": "你能把更新後的專案進度表轉寄給我嗎？",
                "options_en": [
                    "Sure, I'll send it right after lunch.",
                    "Looking forward to meeting you too.",
                    "Behind schedule by two days."
                ],
                "options_zh": [
                    "沒問題，我午餐後馬上寄給你。",
                    "也很期待見到你。（forward 同字陷阱）",
                    "進度落後兩天。（schedule 同字陷阱）"
                ],
                "answer": 0,
                "explanation": "Could you...? 為禮貌請求，(A) Sure, I'll send it... 為標準答應配合。"
            },
            {
                "id": "l02_p2",
                "question_en": "Which branch office is Mr. Davies transferring to?",
                "question_zh": "Davies 先生要調任到哪一間分公司？",
                "options_en": [
                    "Next month, I believe.",
                    "The one in Manchester.",
                    "Yes, he opened a bank account."
                ],
                "options_zh": [
                    "我記得是下個月。（誤答 When）",
                    "在曼徹斯特的那一間。",
                    "是的，他開了一個銀行帳戶。（branch 聯想陷阱）"
                ],
                "answer": 1,
                "explanation": "Which branch office 詢問哪一間分公司，the one 代替 branch office，選 (B)。"
            }
        ],
        "passage_drill": {
            "id": "l02_c1",
            "type": "Part 4 商場廣播",
            "script_en": "Attention shoppers! Our pharmacy counter on the ground floor will be closing in fifteen minutes. If you need to collect a prescription this evening, please head to the counter immediately. Regular store hours for all other departments continue until nine P.M.",
            "script_zh": "各位顧客請注意！位於一樓（英式 ground floor）的藥局櫃檯將於 15 分鐘後關閉。若您今晚需要領取處方箋，請立即前往櫃檯。其他所有部門將照常營業至晚間九點。",
            "questions": [
                {
                    "stem": "What will happen in fifteen minutes?",
                    "options": ["The entire store will close.", "A product demonstration will begin.", "The pharmacy counter will close.", "A discount sale will end."],
                    "answer": 2,
                    "explanation": "廣播第一句指出 Our pharmacy counter... will be closing in fifteen minutes。"
                },
                {
                    "stem": "注意英式用法：廣播中的 'ground floor' 相當於台灣與美式英文的幾樓？",
                    "options": ["地下一樓 (B1)", "一樓 (1st floor)", "二樓 (2nd floor)", "頂樓 (Top floor)"],
                    "answer": 1,
                    "explanation": "多益常考英美樓層差異：英式 ground floor = 美式 first floor（一樓）；英式 first floor = 美式 second floor（二樓）！"
                }
            ]
        }
    },
    {
        "lab_id": "l03", "phase": 1, "accent": "en-US", "accent_label": "美式口音 (US)",
        "title": "數字、金額、時間與 -teen vs -ty 重音聽辨",
        "listening_tip": "分辨 14 (fourTEEN) 與 40 (FORty) 別只聽尾音 n（連音時 n 常聽不清），要聽【重音與母音長短】：十四重音在後拉長 /tiːn/，四十重音在前且字尾極短促 /ti/！另外聽到 quarter past nine 是 9:15，quarter to ten 是 9:45！",
        "dictations": [
            {
                "id": "l03_d1",
                "full_en": "We ordered fifty binders, but only fifteen were delivered.",
                "masked_en": "We ordered _______ binders, but only _______ were delivered.",
                "zh": "我們訂了 50 個資料夾，但只送來了 15 個。",
                "answer": "fifty / fifteen",
                "choices": ["fifty / fifteen", "fifteen / fifty", "sixty / sixteen", "forty / fourteen"]
            },
            {
                "id": "l03_d2",
                "full_en": "The registration fee is ninety dollars if paid before March thirteenth.",
                "masked_en": "The registration fee is _______ dollars if paid before March _______.",
                "zh": "如果在 3 月 13 日前付款，報名費為 90 美元。",
                "answer": "ninety / thirteenth",
                "choices": ["ninety / thirteenth", "nineteen / thirtieth", "ninety / thirtieth", "nineteen / thirteenth"]
            }
        ],
        "part2_drills": [
            {
                "id": "l03_p1",
                "question_en": "How much does the express courier service cost?",
                "question_zh": "快遞專送服務要花多少錢？",
                "options_en": [
                    "About two business days.",
                    "Eighteen dollars for packages under two kilos.",
                    "Yes, it's on the coast."
                ],
                "options_zh": [
                    "大約兩個工作天。（誤答 How long）",
                    "兩公斤以下包裹 18 美元。",
                    "是的，它在海岸邊。（cost / coast 近音陷阱）"
                ],
                "answer": 1,
                "explanation": "How much...cost? 問費用，(B) 給出 18 美元明確報價；(C) coast 與 cost 為經典近音字陷阱。"
            },
            {
                "id": "l03_p2",
                "question_en": "What time does the shuttle leave for Terminal Two?",
                "question_zh": "前往第二航廈的接駁車幾點發車？",
                "options_en": [
                    "At a quarter to four.",
                    "Gate twenty-two.",
                    "Twice a week."
                ],
                "options_zh": [
                    "在三點四十五分（差一刻四點）。",
                    "22 號登機門。（誤答 Where）",
                    "一週兩次。（誤答 How often）"
                ],
                "answer": 0,
                "explanation": "What time 詢問時間點，a quarter to four 即 3:45，選 (A)。"
            }
        ],
        "passage_drill": {
            "id": "l03_c1",
            "type": "Part 3 電話訂購",
            "script_en": "Man: Hi, I'd like to reserve seats for the Jazz Night this Saturday. Tickets are twenty-five dollars each, right?\nWoman: Normally yes, sir, but groups of four or more get a twenty percent discount.\nMan: Oh, wonderful! There are five of us coming.",
            "script_zh": "男：嗨，我想預約本週六爵士之夜的座位。票價是一張 25 美元對嗎？\n女：平常是的，先生，但四人以上團體可享八折（20% off）優惠。\n男：太棒了！我們一共有五個人要去。",
            "questions": [
                {
                    "stem": "What discount is offered to the man?",
                    "options": ["10 percent off", "15 percent off", "20 percent off", "25 percent off"],
                    "answer": 2,
                    "explanation": "男士共 5 人符合 groups of four or more 條件，可享 20 percent discount（不要跟票價 $25 搞混）。"
                },
                {
                    "stem": "Why does the man qualify for the special rate?",
                    "options": ["He is a club member.", "He booked a month early.", "His party has more than four people.", "He is attending on a weekday."],
                    "answer": 2,
                    "explanation": "四人以上享有團體折扣，而男士說 There are five of us coming。"
                }
            ]
        }
    },
    {
        "lab_id": "l04", "phase": 1, "accent": "en-US", "accent_label": "美式口音 (US)",
        "title": "Part 2 Who 問句秒殺（人名、職稱、部門與責任歸屬）",
        "listening_tip": "Part 2 只要第一個字抓到【Who / Whose】，絕對刪除所有 Yes / No 開頭的選項！標準正解只有四種：(1) 人名 (Ms. Kim)；(2) 職稱 (The maintenance supervisor)；(3) 部門/公司 (Accounting handles that)；(4) 不確定 (Nobody told me / Let's check the roster)！",
        "dictations": [
            {
                "id": "l04_d1",
                "full_en": "Who is in charge of ordering stationery for our floor?",
                "masked_en": "Who is _______ of ordering _______ for our floor?",
                "zh": "誰負責為我們這層樓訂購文具？",
                "answer": "in charge / stationery",
                "choices": ["in charge / stationery", "in change / stationary", "discharged / machinery", "recharged / groceries"]
            },
            {
                "id": "l04_d2",
                "full_en": "Whose laptop was left unplugged in the break room?",
                "masked_en": "_______ laptop was left _______ in the break room?",
                "zh": "誰的筆電沒插電留在休息室裡？",
                "answer": "Whose / unplugged",
                "choices": ["Whose / unplugged", "Who's / unpacked", "Which / unlocked", "Where's / unloaded"]
            }
        ],
        "part2_drills": [
            {
                "id": "l04_p1",
                "question_en": "Who authorized the overtime hours for the warehouse crew?",
                "question_zh": "是誰核准倉儲人員加班時數的？",
                "options_en": [
                    "Over two hours ago.",
                    "The regional operations director did.",
                    "Yes, he's a famous author."
                ],
                "options_zh": [
                    "超過兩小時前。（over 同音前綴陷阱）",
                    "是區域營運總監核准的。",
                    "是的，他是知名作家。（authorized / author 陷阱 + Yes 必錯）"
                ],
                "answer": 1,
                "explanation": "Who authorized...? 由職稱 + 助動詞 did 精準回答，選 (B)。"
            },
            {
                "id": "l04_p2",
                "question_en": "Who should I contact regarding payroll discrepancies?",
                "question_zh": "關於薪資單金額出入，我應該聯絡誰？",
                "options_en": [
                    "Try calling Deborah in Human Resources.",
                    "By direct deposit every Friday.",
                    "No, the contract isn't signed."
                ],
                "options_zh": [
                    "試著打給人資部的 Deborah 吧。",
                    "每週五直接匯款入帳。",
                    "不，合約還沒簽。（contact / contract 近音陷阱）"
                ],
                "answer": 0,
                "explanation": "問該聯絡誰，(A) 給出具體人名與部門；注意 contact（聯絡）與 contract（合約）是聽力常考近音陷阱！"
            }
        ],
        "passage_drill": {
            "id": "l04_c1",
            "type": "Part 3 辦公室分工",
            "script_en": "Woman: Mark, do you know who's picking up Dr. Yoshida from the airport tomorrow morning?\nMan: Originally I was going to, but my nine o'clock budget review couldn't be moved. So Sarah from Public Relations volunteered to go instead.",
            "script_zh": "女：Mark，你知道明早誰要去機場接吉田博士嗎？\n男：原本是我要去，但我九點的預算審查會議改不了時間。所以公關部的 Sarah 自告奮勇代我去。",
            "questions": [
                {
                    "stem": "Why cannot Mark go to the airport?",
                    "options": ["His car is being repaired.", "He has to attend a budget meeting.", "His flight was delayed.", "He does not know Dr. Yoshida."],
                    "answer": 1,
                    "explanation": "Mark 說 my nine o'clock budget review couldn't be moved。"
                },
                {
                    "stem": "Who will pick up Dr. Yoshida?",
                    "options": ["Mark", "A hotel shuttle driver", "Sarah from Public Relations", "The woman"],
                    "answer": 2,
                    "explanation": "注意轉折後才是最終人選：Sarah from Public Relations volunteered to go instead。"
                }
            ]
        }
    },
    {
        "lab_id": "l05", "phase": 1, "accent": "en-GB", "accent_label": "英式口音 (UK)",
        "title": "Part 2 Where 與 When 問句高頻介系詞秒殺",
        "listening_tip": "第一個字一定要聽死！【Where】問地點（常配 in / on / at / next to / across from / down the hall，或『給某人保管：Ms. Lee has it』）；【When】問時間（常配 by / until / as soon as / right after / next quarter）！千萬別把 Where 跟 Were 聽混！",
        "dictations": [
            {
                "id": "l05_d1",
                "full_en": "Where do we keep the extra toner cartridges?",
                "masked_en": "Where do we keep the extra _______ _______?",
                "zh": "我們把備用的碳粉匣放在哪裡？",
                "answer": "toner cartridges",
                "choices": ["toner cartridges", "corner cabinets", "owner packages", "folder carriages"]
            },
            {
                "id": "l05_d2",
                "full_en": "When is the building inspection scheduled to take place?",
                "masked_en": "When is the building _______ scheduled to _______ _______?",
                "zh": "大樓安檢預計什麼時候舉行？",
                "answer": "inspection / take place",
                "choices": ["inspection / take place", "infection / take part", "instruction / make space", "invention / take pace"]
            }
        ],
        "part2_drills": [
            {
                "id": "l05_p1",
                "question_en": "Where did you put the signed vendor contracts?",
                "question_zh": "你把簽好的廠商合約放哪裡了？",
                "options_en": [
                    "I handed them to Mr. Morrison.",
                    "At the end of last month.",
                    "Yes, we signed in at the gate."
                ],
                "options_zh": [
                    "我把它們交給 Morrison 先生了。",
                    "上個月底。（誤答 When）",
                    "是的，我們在大門簽到了。（signed 同字陷阱）"
                ],
                "answer": 0,
                "explanation": "Where 問東西在哪，除了回答地點，多益超愛回答「交給某人了（I gave/handed it to X）」，選 (A)！"
            },
            {
                "id": "l05_p2",
                "question_en": "When will the laboratory renovation be completed?",
                "question_zh": "實驗室翻修工程何時會完工？",
                "options_en": [
                    "On the third floor of the East Wing.",
                    "Hopefully by the end of October.",
                    "A completely new design."
                ],
                "options_zh": [
                    "在東側大樓三樓。（誤答 Where）",
                    "希望能在十月底前。",
                    "全新的設計。（completed / completely 同根陷阱）"
                ],
                "answer": 1,
                "explanation": "When 問未來完工時間，(B) by the end of October 完美對應。"
            }
        ],
        "passage_drill": {
            "id": "l05_c1",
            "type": "Part 4 會議通知",
            "script_en": "Good morning, everyone. Just a quick update on this afternoon's safety training. Because the main auditorium is having its sound system upgraded, we'll be meeting in Conference Room B on the fourth floor instead. The session still starts promptly at two o'clock.",
            "script_zh": "大家早安。快速通知一下今天下午安全訓練的異動。由於主禮堂正在升級音響系統，我們將改到四樓的 B 會議室集合。課程依然準時在兩點開始。",
            "questions": [
                {
                    "stem": "Why has the training location been changed?",
                    "options": ["More people registered than expected.", "Audio equipment is being upgraded.", "The fourth floor is closer to the elevator.", "The speaker arrived late."],
                    "answer": 1,
                    "explanation": "sound system = audio equipment（標準多益同義替換），選 (B)。"
                },
                {
                    "stem": "When does the training begin?",
                    "options": ["At 12:00 P.M.", "At 2:00 P.M.", "At 4:00 P.M.", "Tomorrow morning"],
                    "answer": 1,
                    "explanation": "starts promptly at two o'clock，不要跟 fourth floor 的數字 4 搞混！"
                }
            ]
        }
    },
    {
        "lab_id": "l06", "phase": 1, "accent": "en-US", "accent_label": "美式口音 (US)",
        "title": "Part 2 How 家族全攻略 (How long / often / soon / about)",
        "listening_tip": "聽到 How 千萬別只聽第一個字，一定要連第二個字一起抓！【How long】問持續多久 (for three years)；【How soon】問還要多久才會發生 (in ten minutes)；【How often】問頻率 (every quarter)；【How about】則是提議 (= Why don't we)！",
        "dictations": [
            {
                "id": "l06_d1",
                "full_en": "How soon can the technician replace the broken valve?",
                "masked_en": "_______ _______ can the technician replace the broken _______?",
                "zh": "技術員最快多久能換好損壞的閥門？",
                "answer": "How soon / valve",
                "choices": ["How soon / valve", "How long / vault", "How often / van", "How much / vest"]
            },
            {
                "id": "l06_d2",
                "full_en": "How about postponing the team lunch until Friday?",
                "masked_en": "How about _______ the team lunch until Friday?",
                "zh": "把團隊聚餐延到週五如何？",
                "answer": "postponing",
                "choices": ["postponing", "proposing", "promoting", "performing"]
            }
        ],
        "part2_drills": [
            {
                "id": "l06_p1",
                "question_en": "How often do we back up the client database?",
                "question_zh": "我們多久備份一次客戶資料庫？",
                "options_en": [
                    "At the back of the building.",
                    "Automatically every night at midnight.",
                    "About five hundred gigabytes."
                ],
                "options_zh": [
                    "在大樓後方。（back 同字陷阱）",
                    "每天午夜自動備份一次。",
                    "大約 500 GB。（誤答容量）"
                ],
                "answer": 1,
                "explanation": "How often 問頻率，every night at midnight 為標準頻率回答。"
            },
            {
                "id": "l06_p2",
                "question_en": "How was the trade show in Singapore?",
                "question_zh": "新加坡的那場貿易展怎麼樣？",
                "options_en": [
                    "By direct flight.",
                    "We gained several promising sales leads!",
                    "For four days."
                ],
                "options_zh": [
                    "搭直飛班機。（誤以為問怎麼去 How did you get to...）",
                    "我們獲得了好幾個很有潛力的銷售客戶名單！",
                    "為期四天。（誤答 How long）"
                ],
                "answer": 1,
                "explanation": "How was X? 詢問評價與成果，(B) 具體說明參展收穫極佳，選 (B)。"
            }
        ],
        "passage_drill": {
            "id": "l06_c1",
            "type": "Part 3 設備報修",
            "script_en": "Woman: Our color copier on the second floor keeps jamming. How soon can someone from maintenance take a look at it?\nMan: Everyone's tied up installing new desks in the West Annex until three. Could you use the printer in Marketing in the meantime?",
            "script_zh": "女：我們二樓的彩色影印機一直卡紙。維修部最快多久能派人來看看？\n男：大家三點前都在西側附樓忙著組裝新辦公桌。這段期間妳可以先用行銷部的印表機嗎？",
            "questions": [
                {
                    "stem": "What is the problem with the copier?",
                    "options": ["It is out of black ink.", "Paper keeps getting stuck.", "The power cord is missing.", "It prints too slowly."],
                    "answer": 1,
                    "explanation": "keeps jamming = paper keeps getting stuck（卡紙同義改寫）！"
                },
                {
                    "stem": "What does the man suggest the woman do?",
                    "options": ["Call an outside repair company", "Wait until tomorrow", "Use another department's machine", "Buy a new copier"],
                    "answer": 2,
                    "explanation": "use the printer in Marketing = use another department's machine，選 (C)。"
                }
            ]
        }
    },
    {
        "lab_id": "l07", "phase": 1, "accent": "en-AU", "accent_label": "澳洲口音 (AU)",
        "title": "澳洲口音初體驗 (/eɪ/ 偏 /aɪ/ 現象) & Why 問句破解",
        "listening_tip": "澳洲口音在多益最明顯的特色是雙母音 /eɪ/ 聽起來像 /aɪ/（例如 today 聽起來像 to-die，late 像 light，data 像 die-ta）！另外 Part 2【Why】問原因，正解未必有 Because，超常用【To + 原形動詞（表目的）】直接回答！",
        "dictations": [
            {
                "id": "l07_d1",
                "full_en": "Why was today's delivery from Melbourne delayed?",
                "masked_en": "Why was _______ delivery from Melbourne _______?",
                "zh": "為什麼今天從墨爾本來的貨延誤了？",
                "answer": "today's / delayed",
                "choices": ["today's / delayed", "tonight's / denied", "Tuesday's / displayed", "the day's / declined"]
            },
            {
                "id": "l07_d2",
                "full_en": "We're upgrading the server to improve data security.",
                "masked_en": "We're upgrading the server to improve _______ _______.",
                "zh": "我們正在升級伺服器以提升資料安全性。",
                "answer": "data security",
                "choices": ["data security", "daily clarity", "date authority", "debt maturity"]
            }
        ],
        "part2_drills": [
            {
                "id": "l07_p1",
                "question_en": "Why is Ms. Thornton flying to Sydney tomorrow?",
                "question_zh": "Thornton 女士明天為什麼要飛往雪梨？",
                "options_en": [
                    "To inspect our new retail site.",
                    "Yes, on the morning flight.",
                    "At Gate Fourteen."
                ],
                "options_zh": [
                    "為了去視察我們新的零售據點。",
                    "是的，搭早班機。（Why 不可答 Yes）",
                    "在 14 號登機門。（誤答 Where）"
                ],
                "answer": 0,
                "explanation": "Why 問原因，多益標準高頻答法為省略 Because 直接用不定詞 To V（為了…）表目的，選 (A)。"
            },
            {
                "id": "l07_p2",
                "question_en": "Why didn't we receive the monthly sales report?",
                "question_zh": "我們怎麼沒收到每月的銷售報告？",
                "options_en": [
                    "Sales rose by ten percent.",
                    "The accounting system is still being updated.",
                    "No, I didn't report it."
                ],
                "options_zh": [
                    "銷售額成長了 10%。（sales 同字陷阱）",
                    "會計系統目前還在更新中。",
                    "不，我沒有通報。（Why 問句絕不答 No + report 同字陷阱）"
                ],
                "answer": 1,
                "explanation": "不用出現 because，直接說明「因為會計系統還在更新所以報告還沒出來」，選 (B)。"
            }
        ],
        "passage_drill": {
            "id": "l07_c1",
            "type": "Part 4 語音留言",
            "script_en": "Hello, Mr. Lin. This is Liam calling from Harbour Auto Repair in Sydney. We finished inspecting your delivery van, and the brake pads definitely need to be replaced. Before we go ahead with the work, I need your approval on the cost estimate. Please call me back at five-five-five, zero-one-nine-two.",
            "script_zh": "林先生您好，我是雪梨海港汽車維修廠的 Liam。我們已經檢查完您的送貨廂型車，煞車片確實需要更換。在我們開始動工前，需要您核准報價單。請回電 555-0192。",
            "questions": [
                {
                    "stem": "Who most likely is the speaker?",
                    "options": ["A car salesperson", "An auto mechanic", "A delivery driver", "An insurance agent"],
                    "answer": 1,
                    "explanation": "來自 Harbour Auto Repair 且負責檢查廂型車與更換煞車片，身分為汽車維修技師 (B)。"
                },
                {
                    "stem": "Why does the speaker ask Mr. Lin to call back?",
                    "options": ["To schedule a test drive", "To change a delivery address", "To authorize a repair cost", "To pay an overdue bill"],
                    "answer": 2,
                    "explanation": "need your approval on the cost estimate = authorize a repair cost（核准維修費用），選 (C)。"
                }
            ]
        }
    },
    {
        "lab_id": "l08", "phase": 1, "accent": "en-US", "accent_label": "美式口音 (US)",
        "title": "Part 2 選擇疑問句 (A or B?) 的「第三路線」高分答法",
        "listening_tip": "聽到 Do you want A or B? 絕對不能只答 Yes 或 No！除了選 A 或選 B 之外，多益超愛考：(1) Either is fine / Whichever is cheaper（都可以）；(2) Neither, actually we decided on C（都不要，其實選了 C）！",
        "dictations": [
            {
                "id": "l08_d1",
                "full_en": "Would you prefer aisle seating or a window seat?",
                "masked_en": "Would you prefer _______ seating or a _______ seat?",
                "zh": "您偏好走道位還是靠窗位？",
                "answer": "aisle / window",
                "choices": ["aisle / window", "island / winter", "ideal / indoor", "idle / widow"]
            },
            {
                "id": "l08_d2",
                "full_en": "Should we ship the samples by air or by sea?",
                "masked_en": "Should we _______ the samples by air or by _______?",
                "zh": "我們應該空運還是海運寄送樣品？",
                "answer": "ship / sea",
                "choices": ["ship / sea", "shop / see", "shift / seat", "keep / fee"]
            }
        ],
        "part2_drills": [
            {
                "id": "l08_p1",
                "question_en": "Are we interviewing candidates on Tuesday or Wednesday?",
                "question_zh": "我們是在週二還是週三面試應徵者？",
                "options_en": [
                    "Yes, three candidates.",
                    "Actually, we're doing both days.",
                    "In the main boardroom."
                ],
                "options_zh": [
                    "是的，三位應徵者。（選擇疑問句不答 Yes）",
                    "事實上，我們兩天都有排面試。",
                    "在主董事會議室。（誤答 Where）"
                ],
                "answer": 1,
                "explanation": "A or B? 問哪一天，回答 both days（兩天都是）為經典高分正解，選 (B)。"
            },
            {
                "id": "l08_p2",
                "question_en": "Would you like coffee or tea during the break?",
                "question_zh": "休息時間您想喝咖啡還是茶？",
                "options_en": [
                    "Just a glass of water, please.",
                    "Yes, a fifteen-minute break.",
                    "Next to the coffee machine."
                ],
                "options_zh": [
                    "請給我一杯水就好，謝謝。",
                    "是的，休息十五分鐘。（Yes 必錯 + break 重複陷阱）",
                    "在咖啡機旁邊。（coffee 重複陷阱）"
                ],
                "answer": 0,
                "explanation": "問咖啡還是茶，回答「給我水就好」是跳脫 A 與 B 的自然生活應答，選 (A)。"
            }
        ],
        "passage_drill": {
            "id": "l08_c1",
            "type": "Part 3 差旅預訂",
            "script_en": "Woman: Should I book you on the six P.M. train to Boston or the eight P.M. one?\nMan: Let's go with the later one. My client dinner might run past six, and I don't want to rush to the station.",
            "script_zh": "女：我該幫你訂晚上六點去波士頓的火車，還是八點那班？\n男：選比較晚的那班吧。我的客戶晚宴可能會超過六點，我不想趕著衝去車站。",
            "questions": [
                {
                    "stem": "Which train will the woman book?",
                    "options": ["The 5:00 P.M. train", "The 6:00 P.M. train", "The 8:00 P.M. train", "Tomorrow morning's train"],
                    "answer": 2,
                    "explanation": "男士說 Let's go with the later one，對應 6 點與 8 點中較晚的 8:00 P.M. 班次。"
                },
                {
                    "stem": "Why does the man make this choice?",
                    "options": ["Tickets are less expensive.", "He has a dinner engagement.", "The station is far away.", "He needs to pack his luggage."],
                    "answer": 1,
                    "explanation": "My client dinner might run past six = He has a dinner engagement，選 (B)。"
                }
            ]
        }
    },

    # ==================== Phase 2: Part 2 間接回答大魔王 & 近音陷阱破解 (l09 - l16) ====================
    {
        "lab_id": "l09", "phase": 2, "accent": "en-US", "accent_label": "美式口音 (US)",
        "title": "Part 2 萬用免死金牌：「不知道／還沒決定／去問別人」",
        "listening_tip": "不管題目問 When / Where / Who / How much，只要選項出現「我也不清楚／還沒公佈／我剛來／去查看看行程表／那歸某人管」，95% 就是標準答案！因為真實職場不可能每件事都背得滾瓜爛熟！",
        "dictations": [
            {
                "id": "l09_d1",
                "full_en": "The final venue hasn't been announced yet.",
                "masked_en": "The final _______ hasn't been _______ yet.",
                "zh": "最終場地還沒有公佈。",
                "answer": "venue / announced",
                "choices": ["venue / announced", "value / allowed", "menu / accounted", "revenue / amounted"]
            },
            {
                "id": "l09_d2",
                "full_en": "Let me double-check with the warehouse supervisor.",
                "masked_en": "Let me _______ with the warehouse _______.",
                "zh": "讓我跟倉庫主管再確認一下。",
                "answer": "double-check / supervisor",
                "choices": ["double-check / supervisor", "double-click / supplier", "troubleshoot / advisor", "countercheck / advertiser"]
            }
        ],
        "part2_drills": [
            {
                "id": "l09_p1",
                "question_en": "How many people have signed up for Friday's webinar?",
                "question_zh": "有多少人報名了週五的線上研討會？",
                "options_en": [
                    "Put your signature at the bottom.",
                    "I haven't checked the registration portal today.",
                    "For about an hour and a half."
                ],
                "options_zh": [
                    "在底部簽上你的名字。（signed / signature 陷阱）",
                    "我今天還沒查看報名系統。",
                    "大約一個半小時。（誤答 How long）"
                ],
                "answer": 1,
                "explanation": "問報名人數，(B)「我今天還沒看報名系統（所以還不知道確切人數）」為經典間接正解！"
            },
            {
                "id": "l09_p2",
                "question_en": "Where will the new interns be sitting?",
                "question_zh": "新來的實習生會坐在哪裡？",
                "options_en": [
                    "Five interns from the local university.",
                    "Ask Ms. Park—she's arranging the floor plan.",
                    "Yes, please have a seat."
                ],
                "options_zh": [
                    "五位來自當地大學的實習生。（interns 重複陷阱）",
                    "去問 Park 女士吧，座位圖是她在安排的。",
                    "好的，請坐。（sitting / seat 陷阱）"
                ],
                "answer": 1,
                "explanation": "將問題轉介給真正負責的人（Ask Ms. Park...），是 Part 2 極常考的職場自然回應。"
            }
        ],
        "passage_drill": {
            "id": "l09_c1",
            "type": "Part 3 預算確認",
            "script_en": "Man: Hi Elena, do we have enough room in this quarter's marketing budget to print glossy brochures for the expo?\nWoman: Hmm, I'm not certain off the top of my head. Let me pull up the spreadsheet so we can see how much we've spent so far.",
            "script_zh": "男：嗨 Elena，我們這季的行銷預算還有足夠空間印製展覽用的亮面宣傳冊嗎？\n女：嗯，我一時之間記不太確定。我打開試算表來看看我們目前花了多少錢。",
            "questions": [
                {
                    "stem": "What does the man want to produce?",
                    "options": ["Promotional videos", "Printed brochures", "Name badges", "Sample kits"],
                    "answer": 1,
                    "explanation": "print glossy brochures for the expo，選 (B)。"
                },
                {
                    "stem": "What will Elena do next?",
                    "options": ["Call the printing shop", "Review financial figures", "Cancel the expo booth", "Ask the CEO for approval"],
                    "answer": 1,
                    "explanation": "pull up the spreadsheet to see how much we've spent = Review financial figures（檢視財務數字）。"
                }
            ]
        }
    },
    {
        "lab_id": "l10", "phase": 2, "accent": "en-GB", "accent_label": "英式口音 (UK)",
        "title": "Part 2 禮貌請求與「Would you mind...?」否定回答大陷阱",
        "listening_tip": "超級必考題：聽到【Do / Would you mind V-ing...?（你介意…嗎？）】，表示「樂意幫忙、完全不介意」要說【Not at all / No, go ahead / Of course not】！如果回答 Yes 就變成「我很介意、不准」！",
        "dictations": [
            {
                "id": "l10_d1",
                "full_en": "Would you mind proofreading my press release before noon?",
                "masked_en": "Would you mind _______ my press _______ before noon?",
                "zh": "你介意在中午前幫我校對新聞稿嗎？",
                "answer": "proofreading / release",
                "choices": ["proofreading / release", "proceeding / lease", "providing / receipt", "predicting / relief"]
            },
            {
                "id": "l10_d2",
                "full_en": "Why don't we share a taxi to the convention center?",
                "masked_en": "Why don't we _______ a taxi to the _______ center?",
                "zh": "我們何不共乘計程車去會展中心呢？",
                "answer": "share / convention",
                "choices": ["share / convention", "spare / attention", "chair / prevention", "care / invention"]
            }
        ],
        "part2_drills": [
            {
                "id": "l10_p1",
                "question_en": "Would you mind turning down the air conditioner a bit?",
                "question_zh": "您介意把冷氣調小一點嗎？",
                "options_en": [
                    "Not at all, it is rather chilly in here.",
                    "Yes, on the wall by the door.",
                    "To repair the heating unit."
                ],
                "options_zh": [
                    "一點也不介意，這裡確實滿冷的。",
                    "是的，在門邊牆上。（誤答位置）",
                    "為了修理暖氣機。（誤答目的）"
                ],
                "answer": 0,
                "explanation": "Would you mind...? 回答 Not at all 表示「完全不介意（馬上幫你調）」，選 (A)！"
            },
            {
                "id": "l10_p2",
                "question_en": "Why don't we move the orientation to a larger room?",
                "question_zh": "我們何不把新生訓練改到更大的房間呢？",
                "options_en": [
                    "Because the company grew rapidly.",
                    "That's a good idea—Room 402 is available.",
                    "Yes, he moved to London."
                ],
                "options_zh": [
                    "因為公司快速成長。（誤把 Why don't we 當成真問原因的 Why！）",
                    "好主意——402 室目前是空的。",
                    "是的，他搬去倫敦了。（move 同字陷阱）"
                ],
                "answer": 1,
                "explanation": "Why don't we...? 不是問原因（絕不選 Because！），而是「提出建議」，選同意提議的 (B)！"
            }
        ],
        "passage_drill": {
            "id": "l10_c1",
            "type": "Part 3 同事互助",
            "script_en": "Woman: Excuse me, Oliver. Would you mind watching the reception desk for ten minutes? I need to take these urgent parcels down to the mailroom before the courier arrives.\nMan: No problem at all. Just transfer any incoming calls to my extension.",
            "script_zh": "女：不好意思 Oliver，你介意幫我看一下接待櫃檯十分鐘嗎？我得在快遞員抵達前把這些緊急包裹拿到郵務室。\n男：完全沒問題。把打進來的電話轉接到我的分機就好。",
            "questions": [
                {
                    "stem": "Why does the woman need to leave her desk?",
                    "options": ["To attend a seminar", "To buy lunch", "To drop off some packages", "To meet a job applicant"],
                    "answer": 2,
                    "explanation": "take these urgent parcels down to the mailroom = drop off some packages（parcels = packages 同義替換）！"
                },
                {
                    "stem": "What does Oliver ask the woman to do?",
                    "options": ["Lock the cabinet", "Forward phone calls to him", "Sign for a delivery", "Return in five minutes"],
                    "answer": 1,
                    "explanation": "transfer any incoming calls to my extension = forward phone calls to him，選 (B)。"
                }
            ]
        }
    },
    {
        "lab_id": "l11", "phase": 2, "accent": "en-AU", "accent_label": "澳洲口音 (AU)",
        "title": "Part 2「直述句 (Statement)」應答秘訣（近幾年題數暴增！）",
        "listening_tip": "新制多益 Part 2 後段常出現「根本不是問句的直述句」（如：The printer is out of paper. 或 Traffic is terrible today.）！應答三大方向：(1) 主動提供解決幫忙（I'll load some more right now）；(2) 表達同理與後續影響；(3) 提出相關問題！",
        "dictations": [
            {
                "id": "l11_d1",
                "full_en": "There isn't enough toner left to print all these handouts.",
                "masked_en": "There isn't enough _______ left to print all these _______.",
                "zh": "剩下的碳粉不夠印完所有這些講義了。",
                "answer": "toner / handouts",
                "choices": ["toner / handouts", "timer / handbooks", "owner / layouts", "honor / buyouts"]
            },
            {
                "id": "l11_d2",
                "full_en": "I still haven't received my security badge from HR.",
                "masked_en": "I still haven't _______ my security _______ from HR.",
                "zh": "我還沒收到人資部發的門禁識別證。",
                "answer": "received / badge",
                "choices": ["received / badge", "relieved / bag", "reviewed / batch", "reserved / bench"]
            }
        ],
        "part2_drills": [
            {
                "id": "l11_p1",
                "question_en": "The projector screen in Room B seems to be stuck.",
                "question_zh": "B 會議室的投影布幕好像卡住了。",
                "options_en": [
                    "Let me call technical support right away.",
                    "It was a fantastic movie.",
                    "No, stick it on the envelope."
                ],
                "options_zh": [
                    "我馬上打電話給技術支援部門。",
                    "那是一部很棒的電影。（screen 聯想陷阱）",
                    "不，把它貼在信封上。（stuck / stick 同根陷阱）"
                ],
                "answer": 0,
                "explanation": "聽到同事抱怨設備故障，主動提出解決行動 (A) Let me call technical support 最自然合適。"
            },
            {
                "id": "l11_p2",
                "question_en": "I'm taking Friday off to attend my sister's graduation.",
                "question_zh": "我這週五要請假去參加我妹妹的畢業典禮。",
                "options_en": [
                    "Turn the switch off before leaving.",
                    "Congratulations! Do you need someone to cover your shift?",
                    "A graduate degree in finance."
                ],
                "options_zh": [
                    "離開前把開關關掉。（off 同字陷阱）",
                    "恭喜！妳需要有人幫妳代班嗎？",
                    "財務碩士學位。（graduation / graduate 同根陷阱）"
                ],
                "answer": 1,
                "explanation": "聽到同事請假參加喜事，先道賀並主動詢問是否需要代班（cover your shift），選 (B)。"
            }
        ],
        "passage_drill": {
            "id": "l11_c1",
            "type": "Part 3 門市突發狀況",
            "script_en": "Man: Have you noticed the display spotlight over the new winter jackets is flickering?\nWoman: Oh, you're right. If it burns out completely, customers won't be able to see the colors clearly. I'll grab the ladder and a spare bulb from the storage closet.",
            "script_zh": "男：妳有注意到新款冬季外套上方的展示聚光燈一直在閃爍嗎？\n女：喔，你說得對。如果它完全燒壞，顧客就看不清楚衣服顏色了。我去儲藏室拿梯子跟備用燈泡。",
            "questions": [
                {
                    "stem": "Where do the speakers most likely work?",
                    "options": ["At a clothing store", "At an electrical plant", "At a photo studio", "At a dry cleaner's"],
                    "answer": 0,
                    "explanation": "展示新款冬季外套供顧客挑選顏色，地點為服飾店 (A)。"
                },
                {
                    "stem": "What will the woman do next?",
                    "options": ["Discount the winter jackets", "Move the display rack", "Replace a light bulb", "Call an electrician"],
                    "answer": 2,
                    "explanation": "grab the ladder and a spare bulb 準備自己換燈泡，選 (C)。"
                }
            ]
        }
    },
    {
        "lab_id": "l12", "phase": 2, "accent": "en-US", "accent_label": "美式口音 (US)",
        "title": "Part 2 否定疑問句與附加問句（不受中文「對／不對」干擾！）",
        "listening_tip": "英文回答 Yes / No 永遠只看【事實本身是肯定還是否定】，完全不管問句怎麼問！例如問：Haven't you eaten?（你還沒吃嗎？）如果「真的還沒吃」，英文必須說【No, I haven't】（中文卻說『對，還沒』，千萬別被中文騙選 Yes）！",
        "dictations": [
            {
                "id": "l12_d1",
                "full_en": "Didn't the supplier include an itemized invoice in the box?",
                "masked_en": "Didn't the supplier include an _______ _______ in the box?",
                "zh": "供應商沒有在箱子裡附上逐項列舉的發票嗎？",
                "answer": "itemized invoice",
                "choices": ["itemized invoice", "authorized advice", "organized device", "customized choice"]
            },
            {
                "id": "l12_d2",
                "full_en": "The warranty covers accidental water damage, doesn't it?",
                "masked_en": "The _______ covers accidental water damage, _______ it?",
                "zh": "保固範圍涵蓋意外進水損壞，對吧？",
                "answer": "warranty / doesn't",
                "choices": ["warranty / doesn't", "currency / wasn't", "vacancy / isn't", "agency / hasn't"]
            }
        ],
        "part2_drills": [
            {
                "id": "l12_p1",
                "question_en": "Aren't you attending the software workshop this afternoon?",
                "question_zh": "你今天下午不是要參加軟體工作坊嗎？",
                "options_en": [
                    "No, my manager asked me to finish a client bid instead.",
                    "Yes, at the computer store.",
                    "It's a very soft fabric."
                ],
                "options_zh": [
                    "沒有（我不去了），我主管改叫我把客戶標案趕完。",
                    "是的，在電腦門市。（地點答非所問）",
                    "這布料非常柔軟。（software / soft 陷阱）"
                ],
                "answer": 0,
                "explanation": "事實上「沒有去參加」，英文一律用 No 開頭說明改做別的事，選 (A)。"
            },
            {
                "id": "l12_p2",
                "question_en": "Ms. Alvarez has worked in our Madrid branch before, hasn't she?",
                "question_zh": "Alvarez 女士以前在我們的馬德里分公司工作過，對吧？",
                "options_en": [
                    "Yes, for nearly three years.",
                    "No, she didn't walk there.",
                    "To open a new branch."
                ],
                "options_zh": [
                    "對，工作了將近三年。",
                    "不，她不是走路去那裡的。（worked / walk 近音陷阱！）",
                    "為了開新分店。"
                ],
                "answer": 0,
                "explanation": "附加問句確認經歷，事實上有工作過將近三年，選 (A)；小心美式發音 worked 與 walked 的近音陷阱！"
            }
        ],
        "passage_drill": {
            "id": "l12_c1",
            "type": "Part 3 出貨核對",
            "script_en": "Woman: Didn't we order forty boxes of biodegradable cups for next week's marathon?\nMan: We did, and twenty boxes arrived this morning. The driver said the remaining twenty are on a second truck arriving after lunch.",
            "script_zh": "女：我們不是為下週的馬拉松訂了 40 箱生物可分解杯嗎？\n男：我們確實有訂，今天早上先到了 20 箱。司機說剩下的 20 箱在午餐後抵達的第二輛貨車上。",
            "questions": [
                {
                    "stem": "Why is the woman concerned?",
                    "options": ["The cups are the wrong size.", "Only part of an order has arrived.", "The marathon was postponed.", "The invoice amount is too high."],
                    "answer": 1,
                    "explanation": "訂了 40 箱現場卻只看到 20 箱，誤以為少訂或漏送，選 (B)。"
                },
                {
                    "stem": "When will the rest of the order arrive?",
                    "options": ["This afternoon", "Tomorrow morning", "Next Friday", "In two weeks"],
                    "answer": 0,
                    "explanation": "arriving after lunch = This afternoon（今天下午）。"
                }
            ]
        }
    },
    {
        "lab_id": "l13", "phase": 2, "accent": "en-GB", "accent_label": "英式口音 (UK)",
        "title": "破解多益最毒陷阱：同字重複、同根衍生與近音誘答",
        "listening_tip": "Part 1 與 Part 2 最實用的保命法則：當你聽不太懂某選項，卻發現它用了「跟題目一模一樣的單字」或「發音超像的字（如 file / pile、hire / higher、retire / tire、train / rain）」，在 750+ 難度題中，它有 85% 是出題官設計的誘答陷阱！正解反而常使用【同義代換詞】！",
        "dictations": [
            {
                "id": "l13_d1",
                "full_en": "Did the board approve our proposal to hire two interns?",
                "masked_en": "Did the board _______ our proposal to _______ two interns?",
                "zh": "董事會核准我們聘請兩名實習生的提案了嗎？",
                "answer": "approve / hire",
                "choices": ["approve / hire", "improve / higher", "remove / wire", "prove / fire"]
            },
            {
                "id": "l13_d2",
                "full_en": "Could you file these tax receipts in the bottom drawer?",
                "masked_en": "Could you _______ these tax _______ in the bottom drawer?",
                "zh": "你能把這些稅務收據歸檔在最底層抽屜嗎？",
                "answer": "file / receipts",
                "choices": ["file / receipts", "pile / recipes", "find / seats", "fill / repeats"]
            }
        ],
        "part2_drills": [
            {
                "id": "l13_p1",
                "question_en": "When is Mr. Nakamura retiring from the firm?",
                "question_zh": "中村先生什麼時候要從公司退休？",
                "options_en": [
                    "We changed all four tires.",
                    "I'm quite tired today too.",
                    "At the end of this fiscal quarter."
                ],
                "options_zh": [
                    "我們四顆輪胎都換了。（retiring → tires 陷阱！）",
                    "我今天也滿累的。（retiring → tired 陷阱！）",
                    "在本會計季度結束時。"
                ],
                "answer": 2,
                "explanation": "典型雙重近音誘答：retiring 引誘考生誤聽成 tire（輪胎）與 tired（疲倦），正解為時間點 (C)！"
            },
            {
                "id": "l13_p2",
                "question_en": "Has the new software license been renewed?",
                "question_zh": "新的軟體授權已經續約了嗎？",
                "options_en": [
                    "Yes, I saw the evening news.",
                    "Driver's licenses are checked at the gate.",
                    "Yes, our subscription is good for another year."
                ],
                "options_zh": [
                    "是的，我看了晚間新聞。（renewed → news 近音陷阱）",
                    "大門會檢查駕照。（license 一字多義陷阱）",
                    "是的，我們的訂閱效期又延長了一年。"
                ],
                "answer": 2,
                "explanation": "正解完全沒重複 renewed 與 license，而是用同義改寫 subscription is good for another year（訂閱又有一年效期），選 (C)！"
            }
        ],
        "passage_drill": {
            "id": "l13_c1",
            "type": "Part 3 合約續簽",
            "script_en": "Man: Our cleaning service contract expires on June thirtieth. Are we planning to renew with Sparkle Clean, or look for another vendor?\nWoman: Actually, their rates are going up by fifteen percent next quarter, so I've already requested quotes from three other local companies.",
            "script_zh": "男：我們的清潔服務合約在 6 月 30 日到期。我們打算跟 Sparkle Clean 續約，還是找其他廠商？\n女：其實他們下一季收費要調漲 15%，所以我已經向另外三家當地公司索取報價了。",
            "questions": [
                {
                    "stem": "Why might the company change its cleaning vendor?",
                    "options": ["The office is relocating.", "Cleaning quality has declined.", "The current vendor is raising prices.", "Sparkle Clean is closing down."],
                    "answer": 2,
                    "explanation": "rates are going up = raising prices（調漲價格同義替換），選 (C)。"
                },
                {
                    "stem": "What has the woman already done?",
                    "options": ["Signed a new contract", "Asked other firms for price estimates", "Hired in-house cleaners", "Complained to the manager"],
                    "answer": 1,
                    "explanation": "requested quotes = asked for price estimates（索取報價同義替換），選 (B)。"
                }
            ]
        }
    },
    {
        "lab_id": "l14", "phase": 2, "accent": "en-AU", "accent_label": "澳洲口音 (AU)",
        "title": "Part 2 高分關鍵：「反問回去」與「推翻題目假設」",
        "listening_tip": "800+ 分數段必破大關：當題目問「誰要演講？／幾點開會？／包裹寄了沒？」，高難度正解常是【推翻前提（其實活動取消了／我們改成線上了）】或【反問對方（Didn't you get the memo? 你沒收到通知嗎？）】！",
        "dictations": [
            {
                "id": "l14_d1",
                "full_en": "Didn't you hear? The merger talks were called off.",
                "masked_en": "Didn't you hear? The _______ talks were _______ _______.",
                "zh": "你沒聽說嗎？併購談判已經取消了。",
                "answer": "merger / called off",
                "choices": ["merger / called off", "major / carried on", "manager / cut off", "measure / caught up"]
            },
            {
                "id": "l14_d2",
                "full_en": "Actually, customers can download the manual directly online.",
                "masked_en": "Actually, customers can _______ the _______ directly online.",
                "zh": "事實上，顧客可以直接在線上載使用手冊。",
                "answer": "download / manual",
                "choices": ["download / manual", "downgrade / menu", "upload / annual", "unload / venue"]
            }
        ],
        "part2_drills": [
            {
                "id": "l14_p1",
                "question_en": "Which hotel are we staying at during the Melbourne conference?",
                "question_zh": "墨爾本研討會期間我們住哪間飯店？",
                "options_en": [
                    "For three nights.",
                    "Didn't Sarah tell you? We're attending virtually this year.",
                    "Yes, the conference room is booked."
                ],
                "options_zh": [
                    "住三個晚上。（誤答 How long）",
                    "Sarah 沒告訴你嗎？我們今年改為線上參加（根本不用住飯店）。",
                    "是的，會議室訂好了。（Wh- 問句不答 Yes）"
                ],
                "answer": 1,
                "explanation": "推翻「需要去住飯店」的前提：今年改線上參加，所以沒訂飯店！這是金色證書必拿的高鑑別度題型，選 (B)。"
            },
            {
                "id": "l14_p2",
                "question_en": "Should I print thirty copies of the financial summary?",
                "question_zh": "我需要印三十份財務摘要嗎？",
                "options_en": [
                    "Let's just email the PDF to save paper.",
                    "At the local print shop.",
                    "A summary of the chapter."
                ],
                "options_zh": [
                    "我們直接寄 PDF 電子檔來省紙吧。",
                    "在當地的印刷店。",
                    "這一章的摘要。（summary 重複陷阱）"
                ],
                "answer": 0,
                "explanation": "不用 Yes/No，委婉提出替代方案「改寄 PDF 省紙（所以不用印）」推翻紙本列印，選 (A)。"
            }
        ],
        "passage_drill": {
            "id": "l14_c1",
            "type": "Part 3 政策變更",
            "script_en": "Woman: Hi Ben, where do I submit my paper receipts for last week's business trip to Brisbane?\nMan: Oh, accounting went completely paperless last month! Now you just snap a photo of each receipt and upload it through the employee app.",
            "script_zh": "女：嗨 Ben，我上週去布里斯本出差的紙本收據要交去哪裡？\n男：喔，會計部上個月全面無紙化了！現在妳只要把每張收據拍照，透過員工 App 上傳就可以了。",
            "questions": [
                {
                    "stem": "What changed last month?",
                    "options": ["Travel allowances were reduced.", "The accounting office moved.", "Expense reporting became digital.", "A new branch opened in Brisbane."],
                    "answer": 2,
                    "explanation": "went completely paperless... upload through the app = Expense reporting became digital，選 (C)。"
                },
                {
                    "stem": "What should the woman do with her receipts?",
                    "options": ["Mail them to headquarters", "Photograph and upload them", "Give them to Ben", "Discard them immediately"],
                    "answer": 1,
                    "explanation": "snap a photo of each receipt and upload it，選 (B)。"
                }
            ]
        }
    },
    {
        "lab_id": "l15", "phase": 2, "accent": "en-US", "accent_label": "美式口音 (US)",
        "title": "Part 3 雙人商務對話入門：黃金「前兩句」抓主旨與身分",
        "listening_tip": "播放題組編號（Questions 32 through 34...）那 8 秒鐘，絕對不要發呆！一定要先把 3 題題幹掃完！第 1 題通常問【主旨 / 地點 / 說話者身分】，答案 90% 出現在男女開口的【前兩句話】裡，聽到立刻勾選，眼光馬上移到第 2 題！",
        "dictations": [
            {
                "id": "l15_d1",
                "full_en": "I'm calling to inquire about leasing commercial retail space.",
                "masked_en": "I'm calling to _______ about _______ commercial retail space.",
                "zh": "我打電話來詢問承租商業零售空間的事宜。",
                "answer": "inquire / leasing",
                "choices": ["inquire / leasing", "require / leaving", "acquire / leading", "admire / releasing"]
            },
            {
                "id": "l15_d2",
                "full_en": "Your prescription will be ready for pickup in twenty minutes.",
                "masked_en": "Your _______ will be ready for _______ in twenty minutes.",
                "zh": "您的處方藥將在二十分鐘後準備好可供領取。",
                "answer": "prescription / pickup",
                "choices": ["prescription / pickup", "description / backup", "subscription / checkup", "inscription / setup"]
            }
        ],
        "part2_drills": [
            {
                "id": "l15_p1",
                "question_en": "What's the agenda for tomorrow's department meeting?",
                "question_zh": "明天部門會議的議程是什麼？",
                "options_en": [
                    "Mainly reviewing Q4 hiring targets.",
                    "Tomorrow at ten A.M.",
                    "In the executive suite."
                ],
                "options_zh": [
                    "主要是檢視第四季的徵才目標。",
                    "明天早上十點。（誤答 When）",
                    "在主管套房會議室。（誤答 Where）"
                ],
                "answer": 0,
                "explanation": "詢問會議議程內容（agenda），(A) 說明主要討論 Q4 徵才目標。"
            },
            {
                "id": "l15_p2",
                "question_en": "Do we need to wear safety goggles in the packaging zone?",
                "question_zh": "我們在包裝區需要戴護目鏡嗎？",
                "options_en": [
                    "Only when the strapping machines are running.",
                    "Three boxes of fragile glass.",
                    "Yes, it's a safe neighborhood."
                ],
                "options_zh": [
                    "只有在打包機運轉的時候才需要。",
                    "三箱易碎玻璃。",
                    "是的，這是個安全的社區。（safety / safe 陷阱）"
                ],
                "answer": 0,
                "explanation": "不用死板的 Yes/No，以條件限定 Only when... 精準回答規定，選 (A)。"
            }
        ],
        "passage_drill": {
            "id": "l15_c1",
            "type": "Part 3 商務空間租賃",
            "script_en": "Man: Good afternoon. I'm opening a specialty bakery next spring, and I saw your sign outside the vacant corner unit on Elm Street.\nWoman: Welcome to Metro Realty! That ground-floor unit gets terrific foot traffic, and it already has commercial kitchen plumbing installed. Would you like to tour it this afternoon?",
            "script_zh": "男：午安。我明年春天要開一家特色烘焙坊，看到你們立在榆樹街轉角空店面外的招牌。\n女：歡迎來到都會不動產！那個一樓店面人潮流量極佳，而且已經裝好營業用廚房管線了。您今天下午想實地參觀嗎？",
            "questions": [
                {
                    "stem": "Who most likely is the woman?",
                    "options": ["A bakery chef", "A real estate agent", "An interior designer", "A city inspector"],
                    "answer": 1,
                    "explanation": "Welcome to Metro Realty 且帶看轉角空店面，身分為房仲經紀人 (B) real estate agent。"
                },
                {
                    "stem": "What advantage of the property does the woman mention?",
                    "options": ["Free parking spaces", "Low monthly rent", "Existing kitchen pipes", "A newly painted storefront"],
                    "answer": 2,
                    "explanation": "commercial kitchen plumbing installed = Existing kitchen pipes（已有廚房管線），選 (C)。"
                }
            ]
        }
    },
    {
        "lab_id": "l16", "phase": 2, "accent": "en-GB", "accent_label": "英式口音 (UK)",
        "title": "Part 3 轉折問題與「下一步行動題 (What will X do next?)」",
        "listening_tip": "Part 3 中間第 2 題最愛聽【However / Unfortunately / Actually / The thing is】後面發生的突發問題！而最後第 3 題問【What will the man/woman do next?】，答案永遠在對話【最後兩句（I'll... / Why don't you... + Sure）】！",
        "dictations": [
            {
                "id": "l16_d1",
                "full_en": "Unfortunately, the keynote speaker's flight was diverted due to fog.",
                "masked_en": "Unfortunately, the _______ speaker's flight was _______ due to fog.",
                "zh": "很遺憾，主題講者的班機因濃霧而轉降他處。",
                "answer": "keynote / diverted",
                "choices": ["keynote / diverted", "remote / divided", "devoted / converted", "noted / departed"]
            },
            {
                "id": "l16_d2",
                "full_en": "I'll swap the schedule slots so the panel discussion goes first.",
                "masked_en": "I'll _______ the schedule slots so the _______ discussion goes first.",
                "zh": "我來對調議程時段，讓座談討論先進行。",
                "answer": "swap / panel",
                "choices": ["swap / panel", "stop / final", "sweep / channel", "shop / annual"]
            }
        ],
        "part2_drills": [
            {
                "id": "l16_p1",
                "question_en": "Can you stay late tonight to help with the inventory count?",
                "question_zh": "你今晚能留下來加班幫忙盤點庫存嗎？",
                "options_en": [
                    "You can count on him.",
                    "Sorry, I have a dentist appointment at six.",
                    "Over two thousand items."
                ],
                "options_zh": [
                    "你可以信賴他。（count 一字多義陷阱）",
                    "抱歉，我六點有預約看牙醫。",
                    "超過兩千件商品。（誤答數量）"
                ],
                "answer": 1,
                "explanation": "婉拒請求的標準結構：Sorry + 具體既有行程原因，選 (B)。"
            },
            {
                "id": "l16_p2",
                "question_en": "Has the caterer confirmed the vegetarian menu options?",
                "question_zh": "外燴廠商確認素食菜單選項了嗎？",
                "options_en": [
                    "I'm about to call them right now.",
                    "Fresh vegetables from the market.",
                    "At the annual awards banquet."
                ],
                "options_zh": [
                    "我現在正要打電話給他們。",
                    "市場買的新鮮蔬菜。（vegetarian → vegetables 陷阱）",
                    "在年度頒獎晚宴上。（誤答 Where）"
                ],
                "answer": 0,
                "explanation": "尚未確認但「正要打電話去問」，自然交代當前進度，選 (A)。"
            }
        ],
        "passage_drill": {
            "id": "l16_c1",
            "type": "Part 3 活動應變",
            "script_en": "Woman: David, we have a slight problem. The printing shop just called—our event banners won't be ready until tomorrow morning, but registration opens at eight A.M.\nMan: Hmm, the shop doesn't open until eight-thirty, right? Wait—their warehouse door opens at seven for commercial pickups! I'll drive over at seven sharp and bring them straight to the hall.",
            "script_zh": "女：David，我們有點小狀況。印刷店剛打來——我們的活動布條要到明早才會印好，但報到處八點就開了。\n男：嗯，店面八點半才開對吧？等等——他們的倉庫門七點就開放商業取件了！我七點整開車過去拿，直接載到會場。",
            "questions": [
                {
                    "stem": "What problem does the woman mention?",
                    "options": ["The banners contain a spelling error.", "Promotional materials were delayed.", "The registration hall is double-booked.", "Too few volunteers showed up."],
                    "answer": 1,
                    "explanation": "event banners = promotional materials，won't be ready until tomorrow = delayed，選 (B)。"
                },
                {
                    "stem": "What will David do at 7:00 A.M. tomorrow?",
                    "options": ["Set up chairs in the hall", "Call the printing manager", "Pick up the banners in person", "Greet early attendees"],
                    "answer": 2,
                    "explanation": "對話結尾 I'll drive over at seven sharp and bring them straight to the hall = Pick up the banners in person。"
                }
            ]
        }
    },

    # ==================== Phase 3: Part 3/4 實戰同義替換 & 圖表意圖題 (l17 - l24) ====================
    {
        "lab_id": "l17", "phase": 3, "accent": "en-US", "accent_label": "美式口音 (US)",
        "title": "Part 3 採購物流與「同義字替換 (Paraphrasing)」特訓",
        "listening_tip": "想衝破聽力 400+ 分，耳朵聽到的詞跟眼睛選的詞「長得不一樣」才是常態！必背替換：out of stock = unavailable；expedite shipping = speed up delivery；complimentary = at no extra charge；defective = does not work properly！",
        "dictations": [
            {
                "id": "l17_d1",
                "full_en": "We'll waive the overnight shipping fee to make up for the delay.",
                "masked_en": "We'll _______ the overnight shipping fee to _______ _______ for the delay.",
                "zh": "我們將免除隔夜快遞運費，以補償這次延誤。",
                "answer": "waive / make up",
                "choices": ["waive / make up", "wave / take up", "save / wake up", "weigh / look up"]
            },
            {
                "id": "l17_d2",
                "full_en": "That model is temporarily out of stock at our regional warehouse.",
                "masked_en": "That model is _______ out of _______ at our regional warehouse.",
                "zh": "該型號在我們的區域倉庫暫時缺貨。",
                "answer": "temporarily / stock",
                "choices": ["temporarily / stock", "contemporary / store", "typically / dock", "tentatively / block"]
            }
        ],
        "part2_drills": [
            {
                "id": "l17_p1",
                "question_en": "Can you expedite our order of ceramic tiles?",
                "question_zh": "你們能加速處理我們的磁磚訂單嗎？",
                "options_en": [
                    "Yes, we can ship it via express air freight today.",
                    "On the kitchen floor.",
                    "An experienced tour guide."
                ],
                "options_zh": [
                    "可以，我們今天就能用航空快遞寄出。",
                    "在廚房地板上。（tiles 聯想陷阱）",
                    "一位經驗豐富的導遊。（expedite → experienced 近音陷阱）"
                ],
                "answer": 0,
                "explanation": "expedite（加快處理）對應 ship via express air freight today，選 (A)。"
            },
            {
                "id": "l17_p2",
                "question_en": "Why was there an extra charge on our monthly invoice?",
                "question_zh": "為什麼我們本月的請款單上多了一筆額外費用？",
                "options_en": [
                    "I'll recharge the battery.",
                    "You requested rush weekend delivery on the tenth.",
                    "By corporate credit card."
                ],
                "options_zh": [
                    "我去幫電池充電。（charge 一字多義陷阱）",
                    "你們在十號那天要求了週末急件配送。",
                    "用公司信用卡付款。（誤答 How）"
                ],
                "answer": 1,
                "explanation": "直接解釋多出額外費用的原因為「週末急件配送費」，選 (B)。"
            }
        ],
        "passage_drill": {
            "id": "l17_c1",
            "type": "Part 3 供應商協調",
            "script_en": "Woman: Hello, I'm calling from Greenleaf Cafe. We received fifty bags of roasted coffee beans this morning, but ten of the bags had torn seals.\nMan: I'm terribly sorry about that! I'll dispatch a courier this afternoon with ten replacement bags, and we'll also include a ten-percent credit toward your next order.",
            "script_zh": "女：您好，我是綠葉咖啡館打來的。我們今早收到 50 袋烘焙咖啡豆，但其中 10 袋封口破裂了。\n男：非常抱歉！我今天下午就派快遞補送 10 袋新品過去，而且我們還會在您下次訂購時提供九折抵免優惠。",
            "questions": [
                {
                    "stem": "What problem does the woman report?",
                    "options": ["The wrong coffee roast was sent.", "The delivery arrived a day late.", "Some packaging was damaged.", "The invoice total was incorrect."],
                    "answer": 2,
                    "explanation": "ten of the bags had torn seals = Some packaging was damaged（包裝受損完美同義替換）！"
                },
                {
                    "stem": "What does the man offer in addition to replacement items?",
                    "options": ["A full cash refund", "A free coffee grinder", "A discount on a future purchase", "Free storage containers"],
                    "answer": 2,
                    "explanation": "a ten-percent credit toward your next order = A discount on a future purchase，選 (C)。"
                }
            ]
        }
    },
    {
        "lab_id": "l18", "phase": 3, "accent": "en-GB", "accent_label": "英式口音 (UK)",
        "title": "Part 3 人資招募、升遷調動與排班協商對話",
        "listening_tip": "人資類對話常考角色轉換（面試官 vs 應徵者、新進員工 vs 導師）以及職缺條件（bilingual 雙語能力、prior experience 先前經驗、relocation allowance 搬遷津貼）。注意聽男女性誰在提問、誰在做決定！",
        "dictations": [
            {
                "id": "l18_d1",
                "full_en": "Her fluency in Mandarin makes her an ideal candidate for the Taipei branch.",
                "masked_en": "Her _______ in Mandarin makes her an ideal _______ for the Taipei branch.",
                "zh": "她流利的中文使她成為台北分公司的理想人選。",
                "answer": "fluency / candidate",
                "choices": ["fluency / candidate", "frequency / delegate", "currency / graduate", "agency / associate"]
            },
            {
                "id": "l18_d2",
                "full_en": "The company provides a generous relocation allowance for overseas transfers.",
                "masked_en": "The company provides a generous _______ _______ for overseas transfers.",
                "zh": "公司為海外調任員工提供優渥的搬遷津貼。",
                "answer": "relocation allowance",
                "choices": ["relocation allowance", "vacation balance", "renovation assurance", "allocation compliance"]
            }
        ],
        "part2_drills": [
            {
                "id": "l18_p1",
                "question_en": "What stood out most about the final job applicant?",
                "question_zh": "最後一位應徵者最突出的亮點是什麼？",
                "options_en": [
                    "Please stand behind the yellow line.",
                    "Her extensive background in international logistics.",
                    "In Human Resources on Tuesday."
                ],
                "options_zh": [
                    "請站在黃線後方。（stood / stand 同字陷阱）",
                    "她在國際物流領域豐富的資歷背景。",
                    "週二在人資部。（誤答 Where/When）"
                ],
                "answer": 1,
                "explanation": "stand out 意為「表現突出、亮眼」，(B) 具體指出她豐富的國際物流資歷，選 (B)。"
            },
            {
                "id": "l18_p2",
                "question_en": "When will the new shift assignments be posted?",
                "question_zh": "新的排班表什麼時候會公佈？",
                "options_en": [
                    "At the local post office.",
                    "Before five P.M. this afternoon.",
                    "Yes, I shifted the boxes."
                ],
                "options_zh": [
                    "在當地的郵局。（posted / post 陷阱）",
                    "今天下午五點以前。",
                    "是的，我把箱子移開了。（shift 一字多義陷阱）"
                ],
                "answer": 1,
                "explanation": "When 詢問公佈時間，選 (B) Before five P.M. this afternoon。"
            }
        ],
        "passage_drill": {
            "id": "l18_c1",
            "type": "Part 3 人選討論",
            "script_en": "Woman: We've narrowed down the applicants for the senior graphic designer role to two people: Jason Wu and Clara Mendez. What do you think?\nMan: Both have terrific portfolios, honestly. However, Clara has five years of experience designing packaging for organic food brands, which aligns directly with our biggest new client.\nWoman: Good point. Let's contact her references today and prepare an offer letter.",
            "script_zh": "女：我們已經把資深平面設計師的應徵者縮小到兩位：吳傑森與 Clara Mendez。你怎麼看？\n男：老實說兩位的作品集都很棒。不過，Clara 有五年為有機食品品牌設計包裝的經驗，完全契合我們最大的新客戶需求。\n女：說得對。我們今天就聯絡她的推薦人，並準備錄取通知書吧。",
            "questions": [
                {
                    "stem": "Why does the man prefer Clara Mendez?",
                    "options": ["She asked for a lower salary.", "She already works at the company.", "She has relevant industry experience.", "She can start immediately."],
                    "answer": 2,
                    "explanation": "five years of experience designing packaging for organic food brands = relevant industry experience，選 (C)。"
                },
                {
                    "stem": "What will the speakers do next?",
                    "options": ["Schedule a first-round interview", "Check a candidate's references", "Post the job ad online", "Meet with the food client"],
                    "answer": 1,
                    "explanation": "Let's contact her references today = Check a candidate's references，選 (B)。"
                }
            ]
        }
    },
    {
        "lab_id": "l19", "phase": 3, "accent": "en-AU", "accent_label": "澳洲口音 (AU)",
        "title": "Part 3「口語意圖題 (What does the speaker mean when he says '...')」",
        "listening_tip": "新制多益招牌題型：題幹會引號括出一句超短的口語（如 'Tell me about it!'、'I wouldn't count on it.'、'You're telling me!'、'Let's not jump to conclusions.'），千萬不能照字面翻！要聽前後句語氣判斷他是【贊同、婉拒、懷疑、還是驚喜】！",
        "dictations": [
            {
                "id": "l19_d1",
                "full_en": "That's easier said than done with our tight deadline.",
                "masked_en": "That's _______ said than _______ with our tight deadline.",
                "zh": "考量我們緊迫的期限，那說起來容易做起來難。",
                "answer": "easier / done",
                "choices": ["easier / done", "earlier / gone", "eager / none", "either / one"]
            },
            {
                "id": "l19_d2",
                "full_en": "I have a lot on my plate this week already.",
                "masked_en": "I have a lot on my _______ this week _______.",
                "zh": "我這週手頭上的工作已經非常滿了。",
                "answer": "plate / already",
                "choices": ["plate / already", "plane / alright", "place / always", "plan / ready"]
            }
        ],
        "part2_drills": [
            {
                "id": "l19_p1",
                "question_en": "Could you take on one more translation project this week?",
                "question_zh": "你這週還能多接一個翻譯專案嗎？",
                "options_en": [
                    "I already have a lot on my plate right now.",
                    "Put the plates in the dishwasher.",
                    "French and Spanish."
                ],
                "options_zh": [
                    "我現在手頭的工作已經忙不過來了（婉拒）。",
                    "把盤子放進洗碗機。（plate 字面陷阱）",
                    "法文和西班牙文。"
                ],
                "answer": 0,
                "explanation": "have a lot on one's plate 為高頻商務慣用語「手頭事情很多、忙不過來」，用來委婉拒絕新工作，選 (A)。"
            },
            {
                "id": "l19_p2",
                "question_en": "This new expense software is so complicated to navigate!",
                "question_zh": "這套新的報帳軟體操作起來也太複雜了吧！",
                "options_en": [
                    "Tell me about it—it took me an hour to file one receipt!",
                    "I told the software developer yesterday.",
                    "Turn left at the traffic light."
                ],
                "options_zh": [
                    "可不是嗎（完全同意）——我光報一張收據就花了一小時！",
                    "我昨天告訴軟體工程師了。（Tell / told 陷阱）",
                    "在紅綠燈左轉。（navigate 導航字面陷阱）"
                ],
                "answer": 0,
                "explanation": "口語中『Tell me about it!』不是叫你講給我聽，而是「你不用說我也深有同感／可不是嗎！」，選 (A)！"
            }
        ],
        "passage_drill": {
            "id": "l19_c1",
            "type": "Part 3 口語意圖題實戰",
            "script_en": "Man: We still need final approval from the city council before we can break ground on the new community library next Monday.\nWoman: Next Monday? Have you seen how slow their permit office is? I wouldn't hold my breath.\nMan: Fair point. Maybe we should warn the construction contractor about a potential delay.",
            "script_zh": "男：在我們下週一為新社區圖書館動工之前，還需要市議會的最終核准。\n女：下週一？你有看過他們許可證辦公室效率多慢嗎？我可不會抱太大期望（I wouldn't hold my breath）。\n男：說得也是。也許我們該先提醒建築承包商可能會延後。",
            "questions": [
                {
                    "stem": "What does the woman mean when she says, 'I wouldn't hold my breath'?",
                    "options": ["The air quality at the site is poor.", "She doubts the permit will arrive by Monday.", "She is excited about the new library.", "She wants to call the council herself."],
                    "answer": 1,
                    "explanation": "前句抱怨市議會效率極慢，因此 I wouldn't hold my breath 意為「我不覺得會這麼快準時下來（表示懷疑）」，選 (B)。"
                },
                {
                    "stem": "What does the man suggest doing?",
                    "options": ["Hiring a different contractor", "Alerting the builder to a possible delay", "Visiting the permit office in person", "Redesigning the library entrance"],
                    "answer": 1,
                    "explanation": "warn the construction contractor about a potential delay = Alerting the builder to a possible delay，選 (B)。"
                }
            ]
        }
    },
    {
        "lab_id": "l20", "phase": 3, "accent": "en-US", "accent_label": "美式口音 (US)",
        "title": "Part 3/4 視覺圖表配合題（Look at the graphic）秒破公式",
        "listening_tip": "圖表題是送分題！秘訣：先看選項是哪一欄（例如選項是 Room A/B/C/D，那對話中就絕對不會直接唸出 Room B，而是唸出它【隔壁欄位的條件：容納 50 人 + 有視訊設備】）！眼睛盯著「隔壁欄條件」聽，一唸到條件馬上對過去選答案！",
        "dictations": [
            {
                "id": "l20_d1",
                "full_en": "Let's go with the standard package since it includes cloud backup.",
                "masked_en": "Let's go with the _______ package since it includes _______ backup.",
                "zh": "我們選標準方案吧，因為它有包含雲端備份。",
                "answer": "standard / cloud",
                "choices": ["standard / cloud", "standby / crowd", "stranded / loud", "started / proud"]
            },
            {
                "id": "l20_d2",
                "full_en": "Wait, there's a typo on the third line of the invoice.",
                "masked_en": "Wait, there's a _______ on the third line of the _______.",
                "zh": "等等，請款單第三行有個打字錯誤。",
                "answer": "typo / invoice",
                "choices": ["typo / invoice", "type / advice", "title / voice", "topic / choice"]
            }
        ],
        "part2_drills": [
            {
                "id": "l20_p1",
                "question_en": "Which internet plan gives us the best value for a twenty-person office?",
                "question_zh": "哪一個網路方案對二十人辦公室來說最划算？",
                "options_en": [
                    "The Business Plus tier at eighty dollars a month.",
                    "On the company website.",
                    "Yes, we planned it carefully."
                ],
                "options_zh": [
                    "每月 80 美元的商業進階方案。",
                    "在公司網站上。",
                    "是的，我們仔細規劃過了。（plan 一字多義陷阱）"
                ],
                "answer": 0,
                "explanation": "Which internet plan 詢問方案名稱，(A) The Business Plus tier 精準回答。"
            },
            {
                "id": "l20_p2",
                "question_en": "Didn't the graphic designer update the pie chart colors?",
                "question_zh": "平面設計師還沒更新圓餅圖的顏色嗎？",
                "options_en": [
                    "Apple pie is my favorite dessert.",
                    "Yes, the revised version is in the shared folder.",
                    "To illustrate market share."
                ],
                "options_zh": [
                    "蘋果派是我最愛的甜點。（pie 字面陷阱）",
                    "更新了，修訂版已經放在共用資料夾裡。",
                    "為了說明市占率。"
                ],
                "answer": 1,
                "explanation": "事實上已經更新了，英文用 Yes 開頭並告知新檔案位置，選 (B)。"
            }
        ],
        "passage_drill": {
            "id": "l20_c1",
            "type": "Part 3 圖表配合題模擬",
            "script_en": "[附表資訊：Courier Options — SpeedEx ($45, 隔日達, 上限10kg) | QuickShip ($35, 隔日達, 上限25kg) | EconoPost ($18, 3天達, 上限25kg) | MetroVan ($60, 當日達, 上限50kg)]\nWoman: We need to send these architectural models to Seattle so they arrive by tomorrow afternoon. The crate weighs fifteen kilograms.\nMan: Let's look at the shipping chart. SpeedEx only takes packages up to ten kilos, and we don't need same-day delivery. Let's use the other overnight service that handles up to twenty-five kilos.",
            "script_zh": "[對照上方運費表]\n女：我們需要把這些建築模型寄去西雅圖，明天下午前要到。木箱重 15 公斤。\n男：我們看一下運費表。SpeedEx 只收 10 公斤以下，而且我們不需要當日配。我們用另一家可收 25 公斤以內的隔日送達服務吧。",
            "questions": [
                {
                    "stem": "Look at the graphic. Which courier service will the speakers use?",
                    "options": ["SpeedEx", "QuickShip", "EconoPost", "MetroVan"],
                    "answer": 1,
                    "explanation": "條件：隔日送達 (overnight) + 可收 15kg (handles up to 25kg)，對照表格排除 SpeedEx (限10kg) 與 EconoPost (3天)，精準鎖定 (B) QuickShip！"
                },
                {
                    "stem": "How much will the shipment cost?",
                    "options": ["$18", "$35", "$45", "$60"],
                    "answer": 1,
                    "explanation": "選定 QuickShip 後對應費用為 $35，選 (B)。"
                }
            ]
        }
    },
    {
        "lab_id": "l21", "phase": 3, "accent": "en-US", "accent_label": "美式口音 (US)",
        "title": "Part 4 電話語音留言 (Voice Mail)：頭尾雙鎖定法",
        "listening_tip": "Part 4 語音留言結構 100% 固定：【開頭前兩句】一定講「我是誰 + 為什麼打來 (第1題)」；【中間】講「遇到什麼變更或問題 (第2題)」；【結尾最後兩句】講「請聽留言的人做什麼動作：回電確認 / 上網改密碼 / 帶某文件 (第3題)」！",
        "dictations": [
            {
                "id": "l21_d1",
                "full_en": "I'm calling regarding the dental appointment you scheduled for Thursday.",
                "masked_en": "I'm calling _______ the dental _______ you scheduled for Thursday.",
                "zh": "我打來是關於您預約在週四的牙科門診。",
                "answer": "regarding / appointment",
                "choices": ["regarding / appointment", "recording / apartment", "rewarding / department", "restarting / equipment"]
            },
            {
                "id": "l21_d2",
                "full_en": "Please call us back at your earliest convenience to reschedule.",
                "masked_en": "Please call us back at your earliest _______ to _______.",
                "zh": "請在您方便時盡快回電給我們改期。",
                "answer": "convenience / reschedule",
                "choices": ["convenience / reschedule", "conference / schedule", "confidence / recycle", "compliance / assemble"]
            }
        ],
        "part2_drills": [
            {
                "id": "l21_p1",
                "question_en": "Did anyone leave a voicemail while I was at lunch?",
                "question_zh": "我去吃午餐的時候有人留語音訊息嗎？",
                "options_en": [
                    "Yes, Mr. Ross called about the lease renewal.",
                    "A delicious lunch menu.",
                    "Leave it on the reception counter."
                ],
                "options_zh": [
                    "有，Ross 先生打來談租約續簽的事。",
                    "很美味的午餐菜單。（lunch 重複陷阱）",
                    "把它留在接待櫃檯上。（leave 一字多義陷阱）"
                ],
                "answer": 0,
                "explanation": "明確回答誰打了電話及來電事由，選 (A)。"
            },
            {
                "id": "l21_p2",
                "question_en": "What's the extension number for Technical Support?",
                "question_zh": "技術支援部的分機號碼是幾號？",
                "options_en": [
                    "We requested a two-week extension.",
                    "Dial four-zero-nine.",
                    "Yes, they're very supportive."
                ],
                "options_zh": [
                    "我們申請了兩週的展延。（extension 一字多義：分機 vs 延期！）",
                    "請撥 409。",
                    "是的，他們非常支持。（Support → supportive 陷阱）"
                ],
                "answer": 1,
                "explanation": "extension 在電話語境為「分機號碼」，Dial 409 為標準答案；小心 (A) extension 意為期限延長！"
            }
        ],
        "passage_drill": {
            "id": "l21_c1",
            "type": "Part 4 客服語音留言",
            "script_en": "Hello, Ms. Chang. This is Kevin from Horizon Custom Tailors. Good news—the business suits you ordered for your Tokyo trip have been altered and are ready two days ahead of schedule! However, please note that our store will close early at four P.M. tomorrow for staff training. If you plan to pick them up tomorrow, please stop by before four, and remember to bring your yellow claim ticket.",
            "script_zh": "張女士您好，我是地平線訂製西服的 Kevin。好消息——您為東京出差訂製的商務套裝已經修改完成，比原定進度提早了兩天！不過請留意，本店明天因員工訓練將提早於下午四點打烊。若您打算明天來取件，請在四點前過來，並記得攜帶您的黃色取件單。",
            "questions": [
                {
                    "stem": "Why is the speaker calling?",
                    "options": ["To ask for body measurements", "To notify a customer that an order is ready", "To apologize for a tailoring delay", "To request an overdue payment"],
                    "answer": 1,
                    "explanation": "開頭說明訂製套裝已修改完成可供領取，選 (B)。"
                },
                {
                    "stem": "What is Ms. Chang reminded to bring?",
                    "options": ["A credit card", "A garment bag", "A claim receipt", "A passport"],
                    "answer": 2,
                    "explanation": "結尾提醒 remember to bring your yellow claim ticket = A claim receipt，選 (C)。"
                }
            ]
        }
    },
    {
        "lab_id": "l22", "phase": 3, "accent": "en-GB", "accent_label": "英式口音 (UK)",
        "title": "Part 4 機場、鐵路與大樓廣播公告 (Announcements)",
        "listening_tip": "廣播題必考三件事：(1) 聽眾是誰（Passengers / Visitors / Employees）；(2) 發生了什麼變動（Gate change / Track maintenance / Fire drill）；(3) 聽眾現在該怎麼做或有什麼補償（complimentary meal voucher 免費餐券）！",
        "dictations": [
            {
                "id": "l22_d1",
                "full_en": "Passengers holding boarding passes for Zone One may now board.",
                "masked_en": "Passengers holding _______ passes for Zone One may now _______.",
                "zh": "持有第一區登機證的旅客現在可以開始登機。",
                "answer": "boarding / board",
                "choices": ["boarding / board", "bordering / broad", "boring / abroad", "hoarding / road"]
            },
            {
                "id": "l22_d2",
                "full_en": "Complimentary refreshment vouchers are available at the service counter.",
                "masked_en": "_______ refreshment _______ are available at the service counter.",
                "zh": "服務櫃檯備有免費的茶點兌換券。",
                "answer": "Complimentary / vouchers",
                "choices": ["Complimentary / vouchers", "Complementary / couches", "Compulsory / pouches", "Contemporary / ventures"]
            }
        ],
        "part2_drills": [
            {
                "id": "l22_p1",
                "question_en": "Has boarding started for Flight 308 to London?",
                "question_zh": "飛往倫敦的 308 號班機開始登機了嗎？",
                "options_en": [
                    "The board of directors met yesterday.",
                    "No, there's a thirty-minute mechanical delay.",
                    "Window seat 14A."
                ],
                "options_zh": [
                    "董事會昨天開過會了。（boarding → board 陷阱）",
                    "還沒，因為機件問題延誤了三十分鐘。",
                    "14A 靠窗座位。"
                ],
                "answer": 1,
                "explanation": "清楚說明尚未登機且因機件問題延誤 30 分鐘，選 (B)。"
            },
            {
                "id": "l22_p2",
                "question_en": "Where can I validate my parking ticket?",
                "question_zh": "我在哪裡可以折抵蓋章我的停車票卡？",
                "options_en": [
                    "At the security desk in the main lobby.",
                    "Valid until December thirty-first.",
                    "No, you can't park on the street."
                ],
                "options_zh": [
                    "在主大廳的保全櫃檯。",
                    "有效期限到 12 月 31 日。（validate → valid 同根陷阱）",
                    "不，你不能停在街上。（Where 不答 No）"
                ],
                "answer": 0,
                "explanation": "validate a parking ticket（折抵認證停車券），問地點選 (A)。"
            }
        ],
        "passage_drill": {
            "id": "l22_c1",
            "type": "Part 4 機場登機廣播",
            "script_en": "May I have your attention, please? This is an announcement for passengers booked on Northern Air Flight 612 to Edinburgh. Due to a late-arriving aircraft from Amsterdam, departure has been pushed back by one hour to five-fifteen P.M. In addition, the departure gate has changed from B4 to C19. Please show your boarding pass at any airport cafe to receive a free beverage voucher.",
            "script_zh": "各位旅客請注意，這是北方航空飛往愛丁堡 612 號班機的廣播。由於從阿姆斯特丹飛來的班機晚到，起飛時間順延一小時至下午 5 點 15 分。此外，登機門已由 B4 改為 C19。請於機場內任一咖啡廳出示登機證，即可領取免費飲料兌換券。",
            "questions": [
                {
                    "stem": "Why is the flight delayed?",
                    "options": ["Severe weather in Edinburgh", "A crew scheduling issue", "The incoming plane arrived late", "Runway maintenance"],
                    "answer": 2,
                    "explanation": "Due to a late-arriving aircraft = The incoming plane arrived late，選 (C)。"
                },
                {
                    "stem": "What are passengers offered as compensation?",
                    "options": ["Free Wi-Fi access", "A complimentary drink", "Lounge admission", "A ticket upgrade"],
                    "answer": 1,
                    "explanation": "free beverage voucher = A complimentary drink（beverage = drink 同義替換），選 (B)。"
                }
            ]
        }
    },
    {
        "lab_id": "l23", "phase": 3, "accent": "en-AU", "accent_label": "澳洲口音 (AU)",
        "title": "Part 4 企業導覽、會議致詞與產品發表 (Talks & Tours)",
        "listening_tip": "導覽與會議開場題常考「行程順序題（What will listeners do after lunch / first?）」，注意聽時間連接詞：【First / Following the tour / Afterward / Before we head to...】，別被提到但屬於「下午才做」的選項騙走！",
        "dictations": [
            {
                "id": "l23_d1",
                "full_en": "Photography is strictly prohibited inside the assembly facility.",
                "masked_en": "_______ is strictly _______ inside the assembly facility.",
                "zh": "組裝廠房內部嚴格禁止拍照。",
                "answer": "Photography / prohibited",
                "choices": ["Photography / prohibited", "Biography / promoted", "Geography / provided", "Typography / protected"]
            },
            {
                "id": "l23_d2",
                "full_en": "Following the factory tour, we'll gather in the tasting room.",
                "masked_en": "_______ the factory tour, we'll _______ in the tasting room.",
                "zh": "工廠導覽結束後，我們將在品嚐室集合。",
                "answer": "Following / gather",
                "choices": ["Following / gather", "Borrowing / rather", "Allowing / weather", "Flowing / bother"]
            }
        ],
        "part2_drills": [
            {
                "id": "l23_p1",
                "question_en": "Who is leading the orientation tour for the new hires?",
                "question_zh": "誰負責帶領新進人員的環境導覽？",
                "options_en": [
                    "A leading software firm.",
                    "Mr. Henderson from Facilities.",
                    "Around forty-five minutes."
                ],
                "options_zh": [
                    "一家領先的軟體公司。（leading 一字多義陷阱）",
                    "設施管理部的 Henderson 先生。",
                    "大約四十五分鐘。（誤答 How long）"
                ],
                "answer": 1,
                "explanation": "Who 問帶領人選，選 (B) Mr. Henderson from Facilities。"
            },
            {
                "id": "l23_p2",
                "question_en": "Don't visitors have to wear hard hats in the construction zone?",
                "question_zh": "訪客在施工區不是必須戴安全帽嗎？",
                "options_en": [
                    "Yes, we hand them out at the entrance.",
                    "No, the test wasn't very hard.",
                    "Next to the loading dock."
                ],
                "options_zh": [
                    "對（必須戴），我們會在入口處發放。",
                    "不，考試不會很難。（hard 一字多義陷阱）",
                    "在卸貨區旁邊。"
                ],
                "answer": 0,
                "explanation": "hard hat 專指工地「安全帽」，事實上必須配戴，選 (A)。"
            }
        ],
        "passage_drill": {
            "id": "l23_c1",
            "type": "Part 4 工廠參訪導覽",
            "script_en": "Welcome to Barossa Valley Olive Oil! My name is Chloe, and I'll be guiding your tour this morning. First, we'll watch a ten-minute video on how our organic olives are harvested. After that, please put on the hairnets in your welcome packets before we step onto the bottling floor. Finally, we'll conclude at our gift shop, where you'll get to sample five award-winning oils.",
            "script_zh": "歡迎來到巴羅莎谷橄欖油莊園！我是 Chloe，今天早上由我為各位導覽。首先，我們會觀賞一段十分鐘的影片，了解有機橄欖如何採收。接著，在我們踏進裝瓶廠房前，請先戴上歡迎袋裡的髮網。最後，我們會在禮品店結束行程，屆時各位可以試吃五款獲獎橄欖油。",
            "questions": [
                {
                    "stem": "What will the listeners do first?",
                    "options": ["Taste olive oil samples", "Visit the gift shop", "Watch an informational video", "Walk through an olive grove"],
                    "answer": 2,
                    "explanation": "First, we'll watch a ten-minute video...，選 (C)。"
                },
                {
                    "stem": "What are listeners asked to wear before entering the bottling area?",
                    "options": ["Earplugs", "Safety boots", "Hairnets", "Lab coats"],
                    "answer": 2,
                    "explanation": "please put on the hairnets... before we step onto the bottling floor，選 (C)。"
                }
            ]
        }
    },
    {
        "lab_id": "l24", "phase": 3, "accent": "en-US", "accent_label": "美式高速實戰 (US)",
        "title": "金色證書聽力綜合抗壓總驗收（建議開啟 1.15x 倍速挑戰！）",
        "listening_tip": "考前衝刺秘訣：平常練習用 1.15x 語速訓練大腦抓取關鍵字的速度，上考場聽 1.0x 原速會覺得像慢動作一樣清晰！遇到一題沒聽懂千萬別糾結回想，立刻放掉看下一題題幹，穩住節奏就是 860+！",
        "dictations": [
            {
                "id": "l24_d1",
                "full_en": "All reimbursement claims must be accompanied by original itemized receipts.",
                "masked_en": "All _______ claims must be _______ by original itemized receipts.",
                "zh": "所有報帳申請都必須附上正本明細收據。",
                "answer": "reimbursement / accompanied",
                "choices": ["reimbursement / accompanied", "reinforcement / accomplished", "replacement / accommodated", "requirement / accumulated"]
            },
            {
                "id": "l24_d2",
                "full_en": "Preliminary market feedback indicates overwhelming demand for the wireless model.",
                "masked_en": "_______ market feedback indicates _______ demand for the wireless model.",
                "zh": "初步市場回饋顯示消費者對無線機型有壓倒性的需求。",
                "answer": "Preliminary / overwhelming",
                "choices": ["Preliminary / overwhelming", "Primary / underwhelming", "Temporary / overlapping", "Parliamentary / overflowing"]
            }
        ],
        "part2_drills": [
            {
                "id": "l24_p1",
                "question_en": "Hasn't the legal department signed off on the merger press release yet?",
                "question_zh": "法務部還沒簽核併購案的新聞稿嗎？",
                "options_en": [
                    "They asked for one minor revision to the second paragraph.",
                    "Yes, press the green button to start.",
                    "At the newsstand downstairs."
                ],
                "options_zh": [
                    "他們要求對第二段做一處微調修改（代表還沒簽核通過）。",
                    "是的，按下綠色按鈕啟動。（press 一字多義陷阱）",
                    "在樓下的報攤。"
                ],
                "answer": 0,
                "explanation": "不直接答 No，而是說明「他們要求微調第二段」，間接交代尚未最終簽核的原因，選 (A)。"
            },
            {
                "id": "l24_p2",
                "question_en": "We really ought to upgrade our customer relationship software soon.",
                "question_zh": "我們真的應該盡快升級我們的客戶關係管理軟體了。",
                "options_en": [
                    "First-class upgrades are unavailable.",
                    "It's already included in next quarter's IT budget!",
                    "A close business relationship."
                ],
                "options_zh": [
                    "頭等艙升等目前已滿。（upgrade 語境陷阱）",
                    "那已經編進下一季的 IT 預算裡了！",
                    "緊密的商業關係。（relationship 重複陷阱）"
                ],
                "answer": 1,
                "explanation": "針對直述句提議，回應「已經列入下一季 IT 預算」，完美接球，選 (B)。"
            }
        ],
        "passage_drill": {
            "id": "l24_c1",
            "type": "Part 4 高階經營報告",
            "script_en": "Good afternoon, board members. I'm pleased to report that our expansion into Southeast Asia has exceeded expectations. Revenue from our Singapore and Bangkok stores grew by twenty-eight percent in the third quarter alone. Much of this success stems from our localized mobile loyalty program. Looking ahead, however, rising sea freight costs could squeeze our profit margins next year. To mitigate this, I propose partnering with a regional packaging supplier in Vietnam rather than shipping boxes from headquarters.",
            "script_zh": "各位董事午安。我很高興報告我們進軍東南亞的表現超乎預期。光在第三季，新加坡與曼谷門市的營收就成長了 28%。這項成功很大程度歸功於我們在地化的手機會員忠誠計畫。然而展望未來，不斷上漲的海運費用可能會在明年壓縮我們的利潤率。為了減緩此衝擊，我提議與越南當地的區域包裝供應商合作，而不再從總部寄送包裝盒。",
            "questions": [
                {
                    "stem": "What does the speaker credit for the strong third-quarter performance?",
                    "options": ["Lower shipping tariffs", "Television commercials", "A mobile customer rewards app", "Store renovations"],
                    "answer": 2,
                    "explanation": "localized mobile loyalty program = A mobile customer rewards app（會員忠誠計畫同義替換），選 (C)。"
                },
                {
                    "stem": "How does the speaker propose addressing rising freight costs?",
                    "options": ["Increasing product prices", "Closing one store", "Using a supplier closer to the region", "Switching from sea to air transport"],
                    "answer": 2,
                    "explanation": "partnering with a regional packaging supplier in Vietnam rather than shipping from headquarters = Using a supplier closer to the region，選 (C)。"
                }
            ]
        }
    }
]

def build_listening():
    out_path = os.path.join(DATA_DIR, "listening_units.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(LISTENING_LABS, f, ensure_ascii=False, indent=2)
    total_drills = sum(len(l["dictations"]) + len(l["part2_drills"]) + len(l["passage_drill"]["questions"]) for l in LISTENING_LABS)
    print(f"Generated {len(LISTENING_LABS)} listening labs ({total_drills} interactive audio questions) -> {out_path}")

if __name__ == "__main__":
    build_listening()
