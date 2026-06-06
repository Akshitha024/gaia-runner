"""Tests for the synthetic GAIA tasks."""

from __future__ import annotations

from gaia.tasks.synthetic import make_tasks
from gaia.types import Tier


def test_all_tiers_represented() -> None:
    tiers = {t.tier for t in make_tasks()}
    assert tiers == {Tier.LEVEL_1, Tier.LEVEL_2, Tier.LEVEL_3}


def test_each_task_has_needed_tools() -> None:
    for t in make_tasks():
        assert t.needed_tools, f"{t.tid} has no needed_tools"
