#!/usr/bin/env python3
"""
Example 01: Basic CBS (Conflict-Based Search)

This example demonstrates the basic usage of CBS algorithm
on a simple grid with crossing agents.
"""

from mapf_bench.core import GridMap, Agent
from mapf_bench.algorithms import CBS
from mapf_bench.utils import validate_solution


def main():
    # Create a simple 4x4 grid
    grid = GridMap.from_string("""
        . . . .
        . . . .
        . . . .
        . . . .
    """)
    
    # Define 4 agents that will cross each other
    agents = [
        Agent(id=0, start=(0, 0), goal=(3, 3)),  # Top-left to Bottom-right
        Agent(id=1, start=(0, 3), goal=(3, 0)),  # Top-right to Bottom-left
        Agent(id=2, start=(3, 0), goal=(0, 3)),  # Bottom-left to Top-right
        Agent(id=3, start=(3, 3), goal=(0, 0)),  # Bottom-right to Top-left
    ]
    
    print("=" * 60)
    print("Example 01: Basic CBS")
    print("=" * 60)
    print(f"\nGrid: {grid.width}x{grid.height}")
    print(f"Agents: {len(agents)}")
    for agent in agents:
        print(f"  Agent {agent.id}: {agent.start} -> {agent.goal}")
    
    # Solve with CBS
    print("\nSolving with CBS...")
    solver = CBS()
    solution = solver.solve(grid, agents, time_limit=10)
    
    if solution.success:
        print(f"\n✓ Solution found!")
        print(f"  Cost (SIC): {solution.cost}")
        print(f"  Makespan: {solution.makespan}")
        print(f"  Nodes expanded: {solution.nodes_expanded}")
        print(f"  Time: {solution.time_elapsed:.4f}s")
        
        # Print paths
        print("\nPaths:")
        for agent_id, path in solution.paths.items():
            path_str = " -> ".join(f"({p[0]},{p[1]})" for p in path[:8])
            if len(path) > 8:
                path_str += " -> ..."
            print(f"  Agent {agent_id}: {path_str}")
        
        # Validate solution
        valid, errors = validate_solution(grid, agents, solution.paths)
        if valid:
            print("\n✓ Solution is valid!")
        else:
            print(f"\n✗ Validation errors:")
            for error in errors:
                print(f"  - {error}")
    else:
        print("\n✗ No solution found")


if __name__ == "__main__":
    main()
