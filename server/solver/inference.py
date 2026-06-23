"""
非言語: 推論・順序・嘘つき問題
"""
import re
from itertools import permutations


def solve_inference(question: str, choices: list[str]) -> str | None:
    """推論問題: 選択肢の中から必ず正しいものを選ぶ"""
    q = question.strip()

    result = _try_order(q, choices)
    if result is not None:
        return result

    return None


def _try_order(q: str, choices: list[str]) -> str | None:
    """
    順序問題: 条件から順序を絞り込む
    例: A>B, C>B, A>Cが確定しているとき、必ず正しいのは？
    """
    conditions = re.findall(r'([A-Z])\s*[>＞]\s*([A-Z])', q)
    if not conditions:
        return None

    people = list({p for pair in conditions for p in pair})

    valid_orders = []
    for perm in permutations(people):
        rank = {p: i for i, p in enumerate(perm)}
        if all(rank[a] < rank[b] for a, b in conditions):
            valid_orders.append(perm)

    if not valid_orders:
        return None

    for choice in choices:
        m = re.search(r'([A-Z])\s*[>＞]\s*([A-Z])', choice)
        if m:
            a, b = m.group(1), m.group(2)
            if all(
                {p: i for i, p in enumerate(order)}[a] <
                {p: i for i, p in enumerate(order)}[b]
                for order in valid_orders
            ):
                return choice

    return None
