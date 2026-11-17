# -*- coding: utf-8 -*-
"""
😂 諧音單字（關鍵字記憶法）
==========================
每個單字找一個「音近、而且本身有意思」的中文詞當諧音，
再用一個好笑的畫面把「諧音」和「中文意思」綁在一起：看到畫面就同時想起發音和意思。

欄位：
- word / kana / romaji / meaning：日文單字、假名、羅馬拼音、中文意思
- pun：中文諧音（有意思的詞）
- scene：把諧音和意思連起來的畫面（一句話）
- emoji：畫面用的表情符號
- example / example_zh：例句與翻譯
※ 諧音只是幫你先記住，發音請以日文為準（長音、促音、清濁音要照日文念）。
"""

PUN_WORDS = [
    {"word": "好き", "kana": "すき", "romaji": "suki", "meaning": "喜歡", "pun": "酥雞",
     "scene": "宵夜最喜歡的就是鹹酥雞！", "emoji": "🍗❤️",
     "example": "猫が好きです。", "example_zh": "我喜歡貓。"},
    {"word": "嫌い", "kana": "きらい", "romaji": "kirai", "meaning": "討厭", "pun": "奇賴",
     "scene": "又奇怪又愛耍賴的人，最討厭了！", "emoji": "🙅😖",
     "example": "ピーマンが嫌いです。", "example_zh": "我討厭青椒。"},
    {"word": "高い", "kana": "たかい", "romaji": "takai", "meaning": "貴；高", "pun": "她開",
     "scene": "她開的價錢，貴到嚇死人！", "emoji": "💰😱",
     "example": "このかばんは高いです。", "example_zh": "這個包包很貴。"},
    {"word": "安い", "kana": "やすい", "romaji": "yasui", "meaning": "便宜", "pun": "壓碎",
     "scene": "價格被老闆壓碎了，超便宜！", "emoji": "🏷️⬇️",
     "example": "このお店は安いです。", "example_zh": "這家店很便宜。"},
    {"word": "痛い", "kana": "いたい", "romaji": "itai", "meaning": "痛", "pun": "姨太",
     "scene": "姨太被高跟鞋踩到，大叫好痛！", "emoji": "👠😫",
     "example": "頭が痛いです。", "example_zh": "我頭痛。"},
    {"word": "怖い", "kana": "こわい", "romaji": "kowai", "meaning": "可怕", "pun": "口歪",
     "scene": "鬼片太可怕，嚇到嘴巴都口歪了！", "emoji": "👻😱",
     "example": "この映画は怖いです。", "example_zh": "這部電影很可怕。"},
    {"word": "甘い", "kana": "あまい", "romaji": "amai", "meaning": "甜", "pun": "阿麥",
     "scene": "阿麥每天都要喝全糖珍奶，甜到不行。", "emoji": "🧋🍬",
     "example": "このケーキは甘いです。", "example_zh": "這個蛋糕很甜。"},
    {"word": "辛い", "kana": "からい", "romaji": "karai", "meaning": "辣", "pun": "卡賴",
     "scene": "辣椒卡在喉嚨賴著不走，辣到噴火！", "emoji": "🌶️🔥",
     "example": "このラーメンは辛いです。", "example_zh": "這碗拉麵很辣。"},
    {"word": "暑い", "kana": "あつい", "romaji": "atsui", "meaning": "熱（天氣）", "pun": "阿翠",
     "scene": "阿翠熱到一直搧扇子、狂流汗。", "emoji": "☀️🥵",
     "example": "今日は暑いですね。", "example_zh": "今天好熱喔。"},
    {"word": "肉", "kana": "にく", "romaji": "niku", "meaning": "肉", "pun": "你哭",
     "scene": "烤肉被搶光了，你哭什麼哭？", "emoji": "🥩😭",
     "example": "肉が好きです。", "example_zh": "我喜歡吃肉。"},
    {"word": "鳥", "kana": "とり", "romaji": "tori", "meaning": "鳥", "pun": "偷梨",
     "scene": "小鳥偷梨，被果農抓個正著！", "emoji": "🐦🍐",
     "example": "鳥が飛んでいます。", "example_zh": "鳥在飛。"},
    {"word": "山", "kana": "やま", "romaji": "yama", "meaning": "山", "pun": "鴨媽",
     "scene": "鴨媽媽帶著一排小鴨去爬山。", "emoji": "🦆⛰️",
     "example": "山に登ります。", "example_zh": "去爬山。"},
    {"word": "雨", "kana": "あめ", "romaji": "ame", "meaning": "雨", "pun": "阿妹",
     "scene": "阿妹忘了帶傘，淋了一身雨。", "emoji": "🌧️👧",
     "example": "雨が降っています。", "example_zh": "正在下雨。"},
    {"word": "窓", "kana": "まど", "romaji": "mado", "meaning": "窗戶", "pun": "馬肚",
     "scene": "馬的肚子太大，卡在窗戶出不去！", "emoji": "🐴🪟",
     "example": "窓を開けてください。", "example_zh": "請打開窗戶。"},
    {"word": "傘", "kana": "かさ", "romaji": "kasa", "meaning": "雨傘", "pun": "卡紗",
     "scene": "雨傘的骨架卡到紗裙，拉都拉不開。", "emoji": "☂️👗",
     "example": "傘を持っていますか。", "example_zh": "你有帶傘嗎？"},
    {"word": "見る", "kana": "みる", "romaji": "miru", "meaning": "看", "pun": "迷路",
     "scene": "不好好看地圖，就會迷路！", "emoji": "👀🗺️",
     "example": "テレビを見ます。", "example_zh": "看電視。"},
    {"word": "聞く", "kana": "きく", "romaji": "kiku", "meaning": "聽；問", "pun": "奇哭",
     "scene": "半夜聽到奇怪的哭聲，嚇得豎起耳朵。", "emoji": "👂😢",
     "example": "音楽を聞きます。", "example_zh": "聽音樂。"},
    {"word": "書く", "kana": "かく", "romaji": "kaku", "meaning": "寫", "pun": "卡哭",
     "scene": "寫作業一直卡關，卡到哭出來。", "emoji": "✍️😭",
     "example": "名前を書いてください。", "example_zh": "請寫下名字。"},
    {"word": "泣く", "kana": "なく", "romaji": "naku", "meaning": "哭", "pun": "那哭",
     "scene": "聽他那哭聲，就知道真的很傷心。", "emoji": "😭💧",
     "example": "赤ちゃんが泣いています。", "example_zh": "嬰兒在哭。"},
    {"word": "逃げる", "kana": "にげる", "romaji": "nigeru", "meaning": "逃跑", "pun": "你給路",
     "scene": "小偷邊逃跑邊大喊：「你給路！」", "emoji": "🏃💨",
     "example": "猫が逃げました。", "example_zh": "貓逃走了。"},
    {"word": "待って", "kana": "まって", "romaji": "matte", "meaning": "等一下", "pun": "媽爹",
     "scene": "小孩追在後面喊：「媽、爹，等一下我！」", "emoji": "✋👨‍👩‍👧",
     "example": "ちょっと待ってください。", "example_zh": "請等一下。"},
    {"word": "友達", "kana": "ともだち", "romaji": "tomodachi", "meaning": "朋友", "pun": "偷摸搭機",
     "scene": "跟朋友偷偷摸摸搭飛機去日本玩！", "emoji": "👫✈️",
     "example": "友達と遊びます。", "example_zh": "跟朋友玩。"},
    {"word": "歩く", "kana": "あるく", "romaji": "aruku", "meaning": "走路", "pun": "阿魯哭",
     "scene": "阿魯走路走太遠，腳痠到哭。", "emoji": "🚶😭",
     "example": "駅まで歩きます。", "example_zh": "走路到車站。"},
    {"word": "猫", "kana": "ねこ", "romaji": "neko", "meaning": "貓", "pun": "捏扣",
     "scene": "貓咪一直用爪子捏你衣服的扣子。", "emoji": "🐱🔘",
     "example": "猫がかわいいです。", "example_zh": "貓很可愛。"},
]
