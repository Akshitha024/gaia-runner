# gaia-runner

> GAIA-style multi-tool agent harness with three difficulty tiers and a three-judge council.
> Last updated: 2025-02-18.

`gaia-runner` is a hermetic micro-benchmark inspired by GAIA: tasks across three difficulty tiers (Level 1 = single tool; Level 2 = two-tool chain; Level 3 = three or more tools). Each task is solved by an oracle agent and scored by a three-judge council (strict exact, lenient substring, numeric tolerance). Five chart families surface per-tier success, judge agreement, and per-judge votes per task.

## Headline

| metric | value |
|---|---|
| tasks | 7 (3 L1 + 2 L2 + 2 L3) |
| overall pass rate | 1.00 (oracle agent) |
| mean judge agreement | reported at runtime |

Reproduce: `make install && make bench`.

## Pipeline

```mermaid
flowchart LR
  A[GAIA-style tasks across 3 tiers] --> B[Oracle agent with 6 tools]
  B --> C[Three-judge council]
  C --> D[Per-tier scoring]
  D --> E[5 chart families + summary.json]
```

## Five chart families

- `results/figures/per_tier.png` - per-tier success rate
- `results/figures/agreement.png` - inter-judge agreement histogram
- `results/figures/judge_grid.png` - per-task judge votes
- `results/figures/tier_judge.png` - tier x judge heatmap
- `results/figures/majority.png` - overall pass/fail pie

## Repo layout

```
src/gaia/
  types.py             # Tier, GaiaTask, AgentRun, Verdict, CouncilOutcome
  tasks/synthetic.py   # 7 tasks across 3 tiers
  tools/registry.py    # 6 deterministic mock tools
  agent/oracle.py      # oracle policy
  judges/council.py    # strict / lenient / numeric + reducer
  viz/charts.py
  cli/main.py
  runner.py
tests/                 # 7 tests, all green
docs/research_report.pdf
docs/_report/, docs/test_results/, results/figures/
CITATION.cff, LICENSE, Makefile, .github/workflows/ci.yml
```

## Quick start

```bash
make install
make test
make bench
make pdf
```

## Documentation

[`docs/research_report.pdf`](./docs/research_report.pdf) (15 pages).
Test artifacts in [`docs/test_results/`](./docs/test_results/).

## References

- Mialon, G., Fourrier, C., Swift, C., et al. "GAIA: a benchmark for General AI Assistants" (2023)

## License

MIT.
