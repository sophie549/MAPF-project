# MAPF-Bench: Multi-Agent Path Finding Benchmark

A comprehensive MAPF algorithm library for warehouse automation (WCS/WES) scenarios.

## Features

- **Complete MAPF Algorithms**: CBS, ECBS, PBS, PIBT
- **Warehouse Scenarios**: Realistic warehouse layouts with shelves and aisles
- **Visualization**: Animation and GIF export for solution visualization
- **Benchmarks**: Standard benchmark scenarios for algorithm comparison
- **Well-Documented**: Both English docs and Chinese algorithm notes

## Installation

```bash
pip install -e .
```

## Quick Start

```python
from mapf_bench.core import GridMap, Agent
from mapf_bench.algorithms import CBS
from mapf_bench.scenarios import create_scenario

# Create a simple 4x4 scenario
grid = GridMap.from_string("""
. . . .
. # . .
. . . .
. . . .
""")
agents = [
    Agent(id=0, start=(0, 0), goal=(3, 3)),
    Agent(id=1, start=(3, 0), goal=(0, 3)),
]

# Solve with CBS
solver = CBS()
solution = solver.solve(grid, agents)

if solution and solution.success:
    print(f"Cost: {solution.cost}")
    print(f"Makespan: {solution.makespan}")
```

## Algorithms

| Algorithm | Optimal | Suboptimal | Online | Priority |
|-----------|---------|------------|--------|----------|
| CBS       | ✅      | ❌          | ❌     | -        |
| ECBS      | ❌      | ✅ (w)      | ❌     | -        |
| PBS       | ❌      | ✅          | ❌     | Dynamic  |
| PIBT      | ❌      | ✅          | ✅     | Priority Inheritance |

## Performance Benchmarks

Run the comparison script to get actual performance data:

```bash
python examples/03_algorithm_comparison.py
```

The comparison script tests CBS, ECBS, PBS, and PIBT algorithms on various scenarios
and reports actual runtime, cost, makespan, and nodes expanded.

## Project Structure

```
mapf-bench/
├── mapf_bench/
│   ├── core/          # Core data structures
│   ├── algorithms/    # MAPF algorithm implementations
│   ├── scenarios/     # Scenario generators
│   ├── visualization/ # Visualization tools
│   └── utils/         # Utility functions
├── examples/          # Example scripts
├── tests/             # Unit tests
└── docs/              # Documentation
```

## Examples

```bash
# Run basic CBS example
python examples/01_basic_cbs.py

# Generate warehouse scenario
python examples/02_warehouse_scenario.py

# Compare algorithms
python examples/03_algorithm_comparison.py

# Deadlock detection demo
python examples/04_deadlock_demo.py
```

## Citation

If you use this library in your research, please cite:

```bibtex
@software{mapf_bench,
  title = {MAPF-Bench: A Multi-Agent Path Finding Benchmark},
  author = {MAPF Team},
  year = {2024}
}
```

## References

- CBS: Sharon et al. "Conflict-based search for optimal multi-agent pathfinding" (JAIR 2015)
- ECBS: Barer et al. "Suboptimal variants of conflict-based search for multi-agent path finding" (AAAI 2014)
- PBS: Ma et al. "Priority-based search for multi-agent path finding" (AAAI 2016)
- PIBT: Okumura et al. "Priority Inheritance with Backtracking in Iterative Deepening for Multi-Agent Path Finding" AAAI 2022

## License

MIT License - see LICENSE file for details
