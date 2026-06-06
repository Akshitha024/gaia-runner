"""Five chart families for gaia-runner."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.figure import Figure

from gaia.types import CouncilOutcome


def _save(fig: Figure, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(out, dpi=160)
    plt.close(fig)
    return out


def per_tier_success(outcomes: list[CouncilOutcome], out: Path) -> Path:
    tiers = sorted({c.tier for c in outcomes})
    rates = [
        sum(c.majority_correct for c in outcomes if c.tier == t)
        / max(1, sum(1 for c in outcomes if c.tier == t))
        for t in tiers
    ]
    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar([f"L{t}" for t in tiers], rates, color=["#5b8d4a", "#3b6fa1", "#c25a4f"])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("majority-correct rate")
    ax.set_title("Per-tier success rate")
    for bar, r in zip(bars, rates, strict=True):
        ax.text(bar.get_x() + bar.get_width() / 2, r + 0.02, f"{r:.0%}", ha="center", fontsize=9)
    return _save(fig, out)


def judge_agreement_hist(outcomes: list[CouncilOutcome], out: Path) -> Path:
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(
        [c.agreement for c in outcomes],
        bins=[0.5, 0.66, 0.83, 1.01],
        color="#5b8d4a",
        edgecolor="white",
    )
    ax.set_xlabel("inter-judge agreement")
    ax.set_ylabel("tasks")
    ax.set_title("Judge agreement distribution")
    return _save(fig, out)


def judge_grid(outcomes: list[CouncilOutcome], out: Path) -> Path:
    if not outcomes:
        fig, ax = plt.subplots(figsize=(6, 3))
        ax.text(0.5, 0.5, "no data", ha="center")
        return _save(fig, out)
    judges = [v.judge for v in outcomes[0].verdicts]
    mat = np.zeros((len(outcomes), len(judges)))
    for i, c in enumerate(outcomes):
        for j, v in enumerate(c.verdicts):
            mat[i, j] = int(v.correct)
    fig, ax = plt.subplots(figsize=(7, 4))
    im = ax.imshow(mat, aspect="auto", cmap="viridis")
    ax.set_xticks(range(len(judges)))
    ax.set_xticklabels(judges)
    ax.set_ylabel("task index")
    ax.set_title("Per-task judge votes")
    fig.colorbar(im, ax=ax, label="correct (1) / wrong (0)")
    return _save(fig, out)


def tier_x_judge_heatmap(outcomes: list[CouncilOutcome], out: Path) -> Path:
    if not outcomes:
        fig, ax = plt.subplots()
        return _save(fig, out)
    tiers = sorted({c.tier for c in outcomes})
    judges = [v.judge for v in outcomes[0].verdicts]
    mat = np.zeros((len(tiers), len(judges)))
    cnt = np.zeros_like(mat)
    for c in outcomes:
        ti = tiers.index(c.tier)
        for j, v in enumerate(c.verdicts):
            mat[ti, j] += int(v.correct)
            cnt[ti, j] += 1
    mat = np.where(cnt > 0, mat / np.maximum(cnt, 1), 0)
    fig, ax = plt.subplots(figsize=(7, 4))
    im = ax.imshow(mat, aspect="auto", cmap="viridis", vmin=0, vmax=1)
    ax.set_xticks(range(len(judges)))
    ax.set_xticklabels(judges)
    ax.set_yticks(range(len(tiers)))
    ax.set_yticklabels([f"L{t}" for t in tiers])
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            ax.text(j, i, f"{mat[i, j]:.0%}", ha="center", va="center", color="w", fontsize=10)
    ax.set_title("Tier x judge agreement")
    fig.colorbar(im, ax=ax)
    return _save(fig, out)


def majority_pie(outcomes: list[CouncilOutcome], out: Path) -> Path:
    ok = sum(c.majority_correct for c in outcomes)
    fail = len(outcomes) - ok
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.pie([ok, fail], labels=["pass", "fail"], autopct="%1.0f%%", colors=["#5b8d4a", "#c25a4f"])
    ax.set_title("Overall pass/fail")
    return _save(fig, out)
