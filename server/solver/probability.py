"""
非言語: 確率・場合の数
"""
import re
from math import comb, factorial


def solve_probability(question: str) -> str | None:
    q = question.strip()

    result = _try_combination(q)
    if result is not None:
        return str(result)

    result = _try_basic_prob(q)
    if result is not None:
        return _format_fraction(result)

    return None


def _try_combination(q: str) -> int | None:
    """組み合わせ: n個からr個選ぶ場合の数"""
    # 例: 10人から3人を選ぶ組み合わせは何通り？
    m = re.search(r'(\d+)人から(\d+)人', q)
    if m and ('組み合わせ' in q or '選ぶ' in q):
        n, r = int(m.group(1)), int(m.group(2))
        if '順列' in q or '並べ' in q:
            return factorial(n) // factorial(n - r)
        return comb(n, r)

    # 例: 5枚のカードから3枚
    m = re.search(r'(\d+)枚.*?(\d+)枚', q)
    if m and ('組み合わせ' in q or '選ぶ' in q):
        n, r = int(m.group(1)), int(m.group(2))
        return comb(n, r)

    return None


def _try_basic_prob(q: str) -> tuple | None:
    """基本的な確率計算"""
    # サイコロ: 2つのサイコロで和が7になる確率
    if 'サイコロ' in q and '和が' in q:
        m = re.search(r'和が(\d+)', q)
        if m:
            target = int(m.group(1))
            total = 36
            count = sum(
                1 for i in range(1, 7) for j in range(1, 7)
                if i + j == target
            )
            return (count, total)

    # コイン: 3回投げて2回表が出る確率
    if 'コイン' in q or '硬貨' in q:
        m = re.search(r'(\d+)回.*?(\d+)回表', q)
        if m:
            n, k = int(m.group(1)), int(m.group(2))
            count = comb(n, k)
            total = 2 ** n
            return (count, total)

    return None


def _format_fraction(ratio: tuple) -> str:
    from math import gcd
    n, d = ratio
    g = gcd(n, d)
    return f"{n // g}/{d // g}"
