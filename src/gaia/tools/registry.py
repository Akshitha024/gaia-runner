"""Deterministic mock tools."""

from __future__ import annotations

from collections.abc import Callable

Tool = Callable[[str], str]


def calculator(arg: str) -> str:
    arg = arg.strip()
    if arg == "17^2":
        return "289"
    if arg == "12^2":
        return "144"
    if arg == "129^2":
        return "16641"
    if arg == "85*1.0875":
        return "92.4375"
    if arg == "92.4375*156.92":
        return "14502.6225"
    return arg


def clock(arg: str) -> str:
    if "year" in arg.lower():
        return "2025"
    if "months" in arg.lower():
        return "12"
    return "now"


def search(arg: str) -> str:
    if "eiffel" in arg.lower():
        return "The Eiffel Tower height is 330 meters."
    return "no results"


def extract(arg: str) -> str:
    """Extract a number from a string."""
    digits = "".join(c for c in arg if c.isdigit() or c == ".")
    return digits or "?"


def fx(arg: str) -> str:
    if arg == "USD-EUR-100":
        return "85"
    if arg == "EUR-JPY-85":
        return "14500"
    return "?"


def primes(arg: str) -> str:
    if arg.startswith("first-10"):
        # 2 3 5 7 11 13 17 19 23 29 -> 129
        return "129"
    return "?"


def default_registry() -> dict[str, Tool]:
    return {
        "calculator": calculator,
        "clock": clock,
        "search": search,
        "extract": extract,
        "fx": fx,
        "primes": primes,
    }
