from .arithmetic import solve_arithmetic
from .probability import solve_probability
from .set_theory import solve_set
from .inference import solve_inference
from .verbal import solve_verbal


def solve(question_type: str, question: str, choices: list[str] = None) -> str | None:
    choices = choices or []
    match question_type:
        case "arithmetic" | "speed" | "ratio" | "work":
            return solve_arithmetic(question)
        case "probability" | "combination":
            return solve_probability(question)
        case "set":
            return solve_set(question)
        case "inference" | "order":
            return solve_inference(question, choices)
        case _:
            return solve_verbal(question, choices)
