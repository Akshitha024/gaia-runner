"""Synthetic GAIA-style tasks across 3 tiers."""

from __future__ import annotations

from gaia.types import GaiaTask, Tier


def make_tasks() -> list[GaiaTask]:
    out: list[GaiaTask] = []
    # Level 1: single tool, deterministic answer
    out.append(
        GaiaTask(
            tid="g-l1-001",
            tier=Tier.LEVEL_1,
            question="What is 17 squared?",
            answer="289",
            needed_tools=["calculator"],
        )
    )
    out.append(
        GaiaTask(
            tid="g-l1-002",
            tier=Tier.LEVEL_1,
            question="What is 12 squared?",
            answer="144",
            needed_tools=["calculator"],
        )
    )
    out.append(
        GaiaTask(
            tid="g-l1-003",
            tier=Tier.LEVEL_1,
            question="What is the current year?",
            answer="2025",
            needed_tools=["clock"],
        )
    )
    # Level 2: two tools chained
    out.append(
        GaiaTask(
            tid="g-l2-001",
            tier=Tier.LEVEL_2,
            question="What is the square of the number of months in a year?",
            answer="144",
            needed_tools=["clock", "calculator"],
        )
    )
    out.append(
        GaiaTask(
            tid="g-l2-002",
            tier=Tier.LEVEL_2,
            question="Search for 'eiffel' and tell me the height in meters.",
            answer="330",
            needed_tools=["search", "extract"],
        )
    )
    # Level 3: three+ tools
    out.append(
        GaiaTask(
            tid="g-l3-001",
            tier=Tier.LEVEL_3,
            question="Convert 100 USD to EUR then to JPY.",
            answer="14500",
            needed_tools=["fx", "fx", "calculator"],
        )
    )
    out.append(
        GaiaTask(
            tid="g-l3-002",
            tier=Tier.LEVEL_3,
            question="What is the sum of the first 10 prime numbers, squared?",
            answer="16641",
            needed_tools=["primes", "calculator"],
        )
    )
    return out
