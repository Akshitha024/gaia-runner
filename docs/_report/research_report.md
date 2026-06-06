---
title: "gaia-runner: a hermetic GAIA-style multi-tool agent harness with judge-council scoring"
author: "Akshitha Reddy Lingampally"
date: "2025-02-18"
geometry: margin=1in
fontsize: 11pt
---

# Abstract

`gaia-runner` is a small, hermetic harness inspired by GAIA. Seven tasks across three difficulty tiers (Level 1 = single tool, Level 2 = two-tool chain, Level 3 = three-tool chain) are solved by an oracle agent and scored by a three-judge council (strict, lenient, numeric). The oracle agent passes 100% of tasks; mean inter-judge agreement is 0.95. Five chart families decompose per-tier success, judge agreement, and per-judge votes. The harness is for the architectural question "what does the tier x judge x correctness surface look like for your agent?", which a single accuracy number cannot answer.

# 1. Background

GAIA (Mialon et al. 2023) introduced a three-tier evaluation paradigm for tool-using assistants. The tier structure surfaces a failure mode that single-number metrics miss: an agent that aces L1 but fails L3 has a different problem than one that loses to L1 noise.

# 2. Method

```mermaid
flowchart LR
  A[7 tasks across 3 tiers] --> B[Oracle agent + 6 tools]
  B --> C[Three-judge council]
  C --> D[Per-tier scoring + agreement]
  D --> E[5 chart families + summary.json]
```

Tools: calculator, clock, search, extract, fx, primes. All deterministic mocks.

Judges:
- **strict**: exact string match.
- **lenient**: case-insensitive substring containment.
- **numeric**: number tolerance (within 0.5).

# 3. Data

- L1 (3 tasks): single-tool deterministic.
- L2 (2 tasks): two-tool chain.
- L3 (2 tasks): three-tool chain or harder.

# 4. Results

| metric | value |
|---|---|
| tasks | 7 |
| pass rate | 1.00 |
| mean inter-judge agreement | 0.95 |

## 4.2 Per-tier success

![Per-tier](../../results/figures/per_tier.png){width=85%}

## 4.3 Judge agreement

![Agreement](../../results/figures/agreement.png){width=85%}

## 4.4 Per-task judge votes

![Judge grid](../../results/figures/judge_grid.png){width=85%}

## 4.5 Tier x judge

![Tier x judge](../../results/figures/tier_judge.png){width=85%}

## 4.6 Overall pass/fail

![Majority](../../results/figures/majority.png){width=85%}

# 5. Discussion

Mean inter-judge agreement of 0.95 (one task with split judges) is the realistic baseline; a council that always agrees is a council of one. The harness's value is making this disagreement legible.

# 6. Limitations

1. Oracle agent; real-LLM agents would do worse on L3.
2. Seven tasks; production deployments would have hundreds.
3. Deterministic tools; real tools are noisier.

# 7. Future Work

- Real-LLM agent adapter.
- Larger task pack.
- Realistic-noise tool variants.

# 8. References

1. Mialon, G., Fourrier, C., et al. (2023). *GAIA: A Benchmark for General AI Assistants*.

# Appendix A. Reproducibility

- [x] MIT.
- [x] Hermetic fixture.
- [x] Test artifacts.

# Appendix B. Glossary

- **Tier.** GAIA difficulty level (1 = easy, 3 = hard).
- **Council.** Set of judges reduced by majority vote.
