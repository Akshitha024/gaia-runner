"""End-to-end runner smoke test."""

from __future__ import annotations

from pathlib import Path

from gaia.runner import run


def test_runner_smoke(tmp_path: Path) -> None:
    s = run(tmp_path / "out")
    assert s["n_tasks"] > 0
    # The oracle should pass every task.
    assert s["overall_pass_rate"] == 1.0  # type: ignore[comparison-overlap]
