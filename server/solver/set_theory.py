"""
非言語: 集合 (ベン図)
"""
import re


def solve_set(question: str) -> str | None:
    q = question.strip()
    result = _try_two_sets(q)
    if result is not None:
        return str(result)
    return None


def _extract_num(pattern: str, text: str) -> int | None:
    m = re.search(pattern, text)
    return int(m.group(1)) if m else None


def _try_two_sets(q: str) -> int | None:
    """2集合のベン図問題"""
    total = _extract_num(r'(\d+)人中', q)
    if total is None:
        total = _extract_num(r'全体[はで]?(\d+)人', q)

    both = _extract_num(r'両方.*?好きな人が(\d+)人', q)
    if both is None:
        both = _extract_num(r'[AB]と[AB].*?両方.*?(\d+)人', q)

    a_only = _extract_num(r'Aだけ好きな人が(\d+)人', q)
    b_only = _extract_num(r'Bだけ好きな人が(\d+)人', q)

    if total and both is not None and a_only is not None and b_only is not None:
        neither = total - a_only - b_only - both
        if 'どちらも' in q and ('ない' in q or 'いない' in q):
            return neither
        if 'どちらか' in q:
            return a_only + b_only + both

    return None
