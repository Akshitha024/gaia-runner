"""End-to-end runner."""

from __future__ import annotations

import json
from pathlib import Path

from gaia.agent.oracle import oracle_run
from gaia.judges.council import run_council
from gaia.tasks.synthetic import make_tasks
from gaia.tools.registry import default_registry
from gaia.types import CouncilOutcome
from gaia.viz.charts import (
    judge_agreement_hist,
    judge_grid,
    majority_pie,
    per_tier_success,
    tier_x_judge_heatmap,
)


def run(out_dir: Path) -> dict[str, object]:
    out_dir.mkdir(parents=True, exist_ok=True)
    figs = Path("results/figures")
    tasks = make_tasks()
    tools = default_registry()
    outcomes: list[CouncilOutcome] = []
    for t in tasks:
        run_t = oracle_run(t, tools)
        outcomes.append(run_council(t, run_t))

    per_tier_success(outcomes, figs / "per_tier.png")
    judge_agreement_hist(outcomes, figs / "agreement.png")
    judge_grid(outcomes, figs / "judge_grid.png")
    tier_x_judge_heatmap(outcomes, figs / "tier_judge.png")
    majority_pie(outcomes, figs / "majority.png")

    n_pass = sum(c.majority_correct for c in outcomes)
    summary: dict[str, object] = {
        "n_tasks": len(tasks),
        "n_majority_pass": n_pass,
        "overall_pass_rate": n_pass / max(1, len(tasks)),
        "mean_agreement": sum(c.agreement for c in outcomes) / max(1, len(outcomes)),
        "outcomes": [c.model_dump() for c in outcomes],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2, default=str))
    return summary
