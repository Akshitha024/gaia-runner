"""Three-judge council."""

from __future__ import annotations

from collections.abc import Callable

from gaia.types import AgentRun, CouncilOutcome, GaiaTask, Verdict

Judge = Callable[[GaiaTask, AgentRun], Verdict]


def strict(task: GaiaTask, run: AgentRun) -> Verdict:
    return Verdict(
        judge="strict", correct=run.final_answer.strip() == task.answer.strip(), confidence=0.95
    )


def lenient(task: GaiaTask, run: AgentRun) -> Verdict:
    pred = run.final_answer.lower().strip()
    gt = task.answer.lower().strip()
    return Verdict(
        judge="lenient", correct=(pred in gt or gt in pred) and bool(pred), confidence=0.7
    )


def numeric(task: GaiaTask, run: AgentRun) -> Verdict:
    """Compare numeric tokens only."""

    def num(s: str) -> float | None:
        try:
            return float("".join(c for c in s if c.isdigit() or c == "." or c == "-"))
        except ValueError:
            return None

    p = num(run.final_answer)
    g = num(task.answer)
    if p is None or g is None:
        return Verdict(judge="numeric", correct=False, confidence=0.0)
    return Verdict(judge="numeric", correct=abs(p - g) < 0.5, confidence=0.9)


def run_council(task: GaiaTask, run: AgentRun) -> CouncilOutcome:
    judges: list[Judge] = [strict, lenient, numeric]
    verdicts = [j(task, run) for j in judges]
    yes = sum(1 for v in verdicts if v.correct)
    n = len(verdicts)
    return CouncilOutcome(
        tid=task.tid,
        tier=int(task.tier),
        verdicts=verdicts,
        majority_correct=yes > n / 2,
        agreement=max(yes, n - yes) / n,
    )
