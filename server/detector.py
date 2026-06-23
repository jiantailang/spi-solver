"""
問題テキストから問題タイプを判定する
"""

TYPE_KEYWORDS: dict[str, list[str]] = {
    "speed":       ["時速", "分速", "秒速", "距離", "何分で", "何時間で"],
    "ratio":       ["割合", "%", "パーセント", "何割", "何%", "増し", "引き"],
    "work":        ["仕事", "日で仕上げ", "人で仕上げ"],
    "probability": ["確率", "何%の確率"],
    "combination": ["組み合わせ", "場合の数", "何通り", "順列"],
    "set":         ["どちらも", "両方", "集合", "ベン図"],
    "inference":   ["推論", "必ず正しい", "確実にいえる", "＞", ">", "順位"],
    "verbal":      ["意味", "用法", "同義語", "対義語", "空欄", "文章整序"],
}


def detect_type(question: str) -> str:
    for qtype, keywords in TYPE_KEYWORDS.items():
        if any(kw in question for kw in keywords):
            return qtype
    return "verbal"
