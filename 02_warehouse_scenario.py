#!/usr/bin/env python3
"""
Example 02: Warehouse Scenario

This example demonstrates creating a warehouse scenario
with shelves and aisles, then solving it with CBS.
"""

from mapf_bench.core import GridMap, Agent
from mapf_bench.algorithms import CBS
from mapf_bench.scenarios import create_warehouse_8x8, generate_random_agents
from mapf_bench.visualization import animate_solution, visualize_grid
from mapf_bench.utils import validate_solution


def main():
    print("=" * 60)
    print("Example 02: Warehouse Scenario")
    print("=" * 60)
    
    # Create 8x8 warehouse layout
    grid = create_warehouse_8x8()
    print(f"\nGrid: {grid.width}x{grid.height}")
    print(f"Obstacles: {len(grid.obstacles)}")
    
    # Generate random agents
    agents = generate_random_agents(grid, num_agents=4, corner_spawns=True, random_seed=42)
    print(f"Agents: {len(agents)}")
    for agent in agents:
        print(f"  Agent {agent.id}: {agent.start} -> {agent.goal}")
    
    # Visualize the warehouse
    print("\nVisualizing warehouse layout...")
    fig, ax = visualize_grid(grid, agents)
    ax.set_title("Warehouse Layout (S=Start, G=Goal)")
    # Add legend
    import matplotlib.patches as mpatches
    start_patch = mpatches.Patch(color='lightgreen', label='Start')
    goal_patch = mpatches.Patch(color='gold', label='Goal')
    obstacle_patch = mpatches.Patch(color='gray', label='Shelf')
    ax.legend(handles=[start_patch, goal_patch, obstacle_patch], loc='upper right')
    fig.savefig("warehouse_layout.png", dpi=150, bbox_inches='tight')
    print("  Saved: warehouse_layout.png")
    import matplotlib.pyplot as plt
    plt.close(fig)
    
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
        
        # Validate
        valid, errors = validate_solution(grid, agents, solution.paths)
        if valid:
            print("  ✓ Solution is valid!")
        
        # Create animation
        print("\nCreating animation...")
        animate_solution(
            grid, agents, solution.paths,
            interval=400,
            save_path="warehouse_solution.gif"
        )
        print("  Saved: warehouse_solution.gif")
    else:
        print("\n✗ No solution found")


if __name__ == "__main__":
    main()
