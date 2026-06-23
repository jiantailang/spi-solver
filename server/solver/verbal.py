"""
言語: 語句の意味・用法・文章整序 (AI fallback)
"""
import anthropic
from config import AI_MODEL


def solve_verbal(question: str, choices: list[str]) -> str | None:
    """言語問題をAIで解く"""
    client = anthropic.Anthropic()

    choices_text = "\n".join(f"{i+1}. {c}" for i, c in enumerate(choices))
    prompt = f"""SPIの言語問題を解いてください。

問題:
{question}

選択肢:
{choices_text}

正しい選択肢の番号だけを答えてください（数字1文字のみ）。"""

    message = client.messages.create(
        model=AI_MODEL,
        max_tokens=10,
        messages=[{"role": "user", "content": prompt}],
    )

    answer = message.content[0].text.strip()
    m = re.search(r'\d', answer) if __import__('re').search(r'\d', answer) else None

    import re
    m = re.search(r'\d', answer)
    if m:
        idx = int(m.group()) - 1
        if 0 <= idx < len(choices):
            return choices[idx]

    return None
