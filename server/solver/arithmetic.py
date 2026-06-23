"""
非言語: 四則演算・割合・速度・仕事算
"""
import re
from fractions import Fraction


def solve_arithmetic(question: str) -> str | None:
    q = question.strip()
    for fn in [_try_speed, _try_ratio, _try_work, _try_profit]:
        result = fn(q)
        if result is not None:
            return str(result)
    return None


def _try_speed(q: str) -> float | None:
    # 時速Xkm × Y時間 = 距離
    m = re.search(r'時速(\d+(?:\.\d+)?)km.*?(\d+(?:\.\d+)?)時間', q)
    if m and ('何km' in q or '距離' in q):
        return float(m.group(1)) * float(m.group(2))
    # 距離Xkm ÷ 時速Ykm = 時間
    m = re.search(r'(\d+(?:\.\d+)?)km.*?時速(\d+(?:\.\d+)?)km', q)
    if m and ('何時間' in q or '時間はいくら' in q):
        return float(m.group(1)) / float(m.group(2))
    return None


def _try_ratio(q: str) -> float | None:
    # X円のY%は何円
    m = re.search(r'(\d+(?:\.\d+)?)円.*?(\d+(?:\.\d+)?)%', q)
    if m and '何円' in q:
        return float(m.group(1)) * float(m.group(2)) / 100
    # X円がY%なら元値は
    if m and '元値' in q:
        val, pct = float(m.group(1)), float(m.group(2))
        return val / (pct / 100)
    return None


def _try_work(q: str) -> float | None:
    # Aはa日、BはB日でできる仕事を2人で
    m = re.search(r'Aは(\d+)日.*?Bは(\d+)日', q)
    if m and '2人' in q:
        a, b = int(m.group(1)), int(m.group(2))
        return float(1 / (Fraction(1, a) + Fraction(1, b)))
    return None


def _try_profit(q: str) -> float | None:
    # 原価X円の商品をY%増しで売ると利益は
    m = re.search(r'原価(\d+)円.*?(\d+)%増', q)
    if m and ('利益' in q or '儲け' in q):
        cost, markup = float(m.group(1)), float(m.group(2))
        return cost * markup / 100
    return None
