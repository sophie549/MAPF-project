#!/usr/bin/env python3
"""
Example 03: Algorithm Comparison

This example compares the performance of different MAPF algorithms
(CBS, ECBS, PBS, PIBT) on the same scenario.
"""

import time
from mapf_bench.core import GridMap, Agent
from mapf_bench.algorithms import CBS, ECBS, PBS, PIBT
from mapf_bench.scenarios import create_scenario
from mapf_bench.visualization import create_comparison_plot
from mapf_bench.utils import calculate_metrics


def run_algorithm(algorithm_name, solve_func, grid, agents):
    """Run an algorithm and return metrics."""
    print(f"\n  Running {algorithm_name}...")
    start_time = time.time()
    result = solve_func(grid, agents)
    elapsed = time.time() - start_time
    
    if isinstance(result, dict):
        # PBS/PIBT return dict
        success = result.get('success', False)
        paths = result.get('paths', {})
        cost = result.get('cost', -1)
        makespan = result.get('makespan', -1)
        nodes = result.get('nodes_expanded', -1)
        time_result = result.get('time_elapsed', elapsed)
    else:
        # CBS/ECBS return CBSSolution
        success = result.success
        paths = result.paths
        cost = result.cost
        makespan = result.makespan
        nodes = result.nodes_expanded
        time_result = result.time_elapsed
    
    if success:
        print(f"    ✓ Success! Cost={cost}, Makespan={makespan}, Time={time_result:.4f}s")
        return {
            'name': algorithm_name,
            'success': True,
            'cost': cost,
            'makespan': makespan,
            'time_elapsed': time_result,
            'nodes_expanded': nodes,
            'paths': paths,
        }
    else:
        print(f"    ✗ Failed")
        return {
            'name': algorithm_name,
            'success': False,
            'cost': -1,
            'makespan': -1,
            'time_elapsed': time_result,
            'nodes_expanded': -1,
            'paths': {},
        }


def main():
    print("=" * 60)
    print("Example 03: Algorithm Comparison")
    print("=" * 60)
    
    # Create a scenario
    sizes = ["4x4", "8x8"]
    agent_counts = [4, 6]
    
    for size, num_agents in zip(sizes, agent_counts):
        print(f"\n{'='*60}")
        print(f"Scenario: {size} grid with {num_agents} agents")
        print("="*60)
        
        grid, agents = create_scenario(size=size, num_agents=num_agents, random_seed=42)
        print(f"Grid: {grid.width}x{grid.height}, Free cells: {grid.width*grid.height - len(grid.obstacles)}")
        
        # Define algorithms
        algorithms = {
            'CBS': lambda g, a: CBS().solve(g, a, time_limit=30),
            'ECBS': lambda g, a: ECBS(suboptimal_factor=1.5).solve(g, a, time_limit=30),
            'PBS': lambda g, a: PBS().solve(g, a, time_limit=30),
            'PIBT': lambda g, a: PIBT().solve(g, a, time_limit=30),
        }
        
        results = {}
        for name, func in algorithms.items():
            result = run_algorithm(name, func, grid, agents)
            results[name] = result
        
        # Create comparison plot
        print("\nCreating comparison plot...")
        valid_results = {k: v for k, v in results.items() if v['success']}
        if valid_results:
            fig = create_comparison_plot(valid_results)
            fig.suptitle(f"Algorithm Comparison: {size} grid, {num_agents} agents")
            fig.savefig(f"comparison_{size}_{num_agents}agents.png", dpi=150, bbox_inches='tight')
            print(f"  Saved: comparison_{size}_{num_agents}agents.png")
            import matplotlib.pyplot as plt
            plt.close(fig)
        
        # Print summary
        print("\n" + "-"*40)
        print("Summary:")
        print("-"*40)
        print(f"{'Algorithm':<12} {'Cost':<10} {'Makespan':<12} {'Time (s)':<12} {'Expanded':<10}")
        print("-"*40)
        for name, result in results.items():
            status = "✓" if result['success'] else "✗"
            cost = result['cost'] if result['success'] else "N/A"
            makespan = result['makespan'] if result['success'] else "N/A"
            time_s = f"{result['time_elapsed']:.4f}" if result['success'] else "N/A"
            expanded = result['nodes_expanded'] if result['success'] else "N/A"
            print(f"{name:<12} {str(cost):<10} {str(makespan):<12} {time_s:<12} {str(expanded):<10}")
        print("-"*40)


if __name__ == "__main__":
    main()
