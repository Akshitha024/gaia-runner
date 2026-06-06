"""Tests for the deterministic mock tools."""

from __future__ import annotations

from gaia.tools.registry import default_registry


def test_calculator_known_squares() -> None:
    tools = default_registry()
    assert tools["calculator"]("17^2") == "289"
    assert tools["calculator"]("12^2") == "144"


def test_search_eiffel() -> None:
    tools = default_registry()
    assert "330" in tools["search"]("eiffel")


def test_extract_pulls_digits() -> None:
    tools = default_registry()
    assert tools["extract"]("price is 330 dollars") == "330"


def test_fx_known_legs() -> None:
    tools = default_registry()
    assert tools["fx"]("USD-EUR-100") == "85"
    assert tools["fx"]("EUR-JPY-85") == "14500"


def test_primes_first_10_sum() -> None:
    tools = default_registry()
    assert tools["primes"]("first-10") == "129"
