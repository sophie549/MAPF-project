#!/usr/bin/env python3
"""
Example 04: Conflict Detection and CBS Resolution

This example demonstrates:
1. Creating a simple scenario with agents that must pass through a corridor
2. Detecting conflicts in naive paths
3. Using CBS to find a conflict-free solution
"""

from mapf_bench.core import GridMap, Agent
from mapf_bench.core.conflict import detect_conflicts, VertexConflict, EdgeConflict
from mapf_bench.algorithms import CBS, ECBS, PBS, PIBT
from mapf_bench.utils import validate_solution


def create_corridor_scenario():
    """
    Create a simple 2-agent scenario in a corridor.
    
    Both agents need to pass through a narrow corridor.
    Agent 0: Left side to Right side
    Agent 1: Right side to Left side
    
    This creates a head-on conflict that CBS can resolve.
    """
    # Create a 3x3 grid (simple corridor)
    grid = GridMap.from_string("""
        . . .
        . . .
        . . .
    """)
    
    # Two agents crossing through the corridor
    agents = [
        Agent(id=0, start=(0, 1), goal=(2, 1)),  # Left to Right
        Agent(id=1, start=(2, 1), goal=(0, 1)),  # Right to Left
    ]
    
    return grid, agents


def demonstrate_naive_conflict(grid, agents):
    """
    Show what happens with naive path planning.
    
    Without coordination, agents will conflict at the corridor.
    """
    print("\n" + "="*60)
    print("Naive Path Planning (Without Coordination)")
    print("="*60)
    
    # Get individual shortest paths
    paths = {}
    for agent in agents:
        # Both agents will try to go straight through (0,1)->(1,1)->(2,1)
        # This creates a conflict at (1,1)
        path = [agent.start]
        current = agent.start
        while current != agent.goal:
            # Simple greedy: move towards goal
            dx = agent.goal[0] - current[0]
            dy = agent.goal[1] - current[1]
            if dx != 0:
                current = (current[0] + (1 if dx > 0 else -1), current[1])
            elif dy != 0:
                current = (current[0], current[1] + (1 if dy > 0 else -1))
            path.append(current)
        paths[agent.id] = path
        print(f"\nAgent {agent.id}: {' -> '.join(f'({p[0]},{p[1]})' for p in path)}")
    
    # Detect conflicts
    conflicts = detect_conflicts(paths)
    print(f"\n{len(conflicts)} conflict(s) detected:")
    for conflict in conflicts:
        if isinstance(conflict, VertexConflict):
            print(f"  - Vertex conflict at ({conflict.position[0]},{conflict.position[1]}) at t={conflict.timestep}")
            print(f"    Agents {conflict.agent1} and {conflict.agent2} both want this cell")
        elif isinstance(conflict, EdgeConflict):
            print(f"  - Edge conflict: agents crossing through same edge")
            print(f"    Agent {conflict.agent1} going {conflict.pos1}->{conflict.pos2}")
            print(f"    Agent {conflict.agent2} going {conflict.pos2}->{conflict.pos1}")
    
    return conflicts


def demonstrate_cbs_solution(grid, agents):
    """
    Use CBS to find a conflict-free solution.
    """
    print("\n" + "="*60)
    print("CBS Resolution (Conflict-Based Search)")
    print("="*60)
    
    solver = CBS()
    solution = solver.solve(grid, agents, time_limit=10)
    
    if solution.success:
        print(f"\n✓ CBS found a solution!")
        print(f"  Cost (SIC): {solution.cost}")
        print(f"  Makespan: {solution.makespan}")
        print(f"  Nodes expanded: {solution.nodes_expanded}")
        print(f"  Time: {solution.time_elapsed:.4f}s")
        
        print("\nPaths:")
        for agent_id, path in solution.paths.items():
            print(f"  Agent {agent_id}: {' -> '.join(f'({p[0]},{p[1]})' for p in path)}")
        
        # Validate
        valid, errors = validate_solution(grid, agents, solution.paths)
        if valid:
            print("\n✓ Solution is valid - no conflicts!")
        else:
            print(f"\n✗ Validation errors: {errors}")
        
        return solution
    else:
        print("\n✗ CBS failed to find a solution")
        return None


def main():
    print("="*60)
    print("Example 04: Conflict Detection and Resolution")
    print("="*60)
    
    # Use the corridor scenario
    print("\nCreating corridor scenario...")
    grid, agents = create_corridor_scenario()
    
    print(f"\nGrid: {grid.width}x{grid.height}")
    print(f"Agents: {len(agents)}")
    for agent in agents:
        print(f"  Agent {agent.id}: ({agent.start[0]},{agent.start[1]}) -> ({agent.goal[0]},{agent.goal[1]})")
    
    # Demonstrate naive conflict
    conflicts = demonstrate_naive_conflict(grid, agents)
    
    # Use CBS to resolve
    solution = demonstrate_cbs_solution(grid, agents)
    
    # Now test other algorithms
    print("\n" + "="*60)
    print("Testing Other Algorithms")
    print("="*60)
    
    algorithms = [
        ("ECBS (w=1.2)", lambda: ECBS(suboptimal_factor=1.2)),
        ("PBS", lambda: PBS()),
        ("PIBT", lambda: PIBT()),
    ]
    
    for name, solver_factory in algorithms:
        print(f"\n{name}:")
        solver = solver_factory()
        
        if name == "PIBT":
            result = solver.solve(grid, agents, time_limit=10)
            success = result.get('success', False)
            paths = result.get('paths', {})
            cost = result.get('cost', -1)
            makespan = result.get('makespan', -1)
            time_s = result.get('time_elapsed', 0)
        elif name == "PBS":
            result = solver.solve(grid, agents, time_limit=10)
            success = result.get('success', False)
            paths = result.get('paths', {})
            cost = result.get('cost', -1)
            makespan = result.get('makespan', -1)
            time_s = result.get('time_elapsed', 0)
        else:
            result = solver.solve(grid, agents, time_limit=10)
            success = result.success
            paths = result.paths
            cost = result.cost
            makespan = result.makespan
            time_s = result.time_elapsed
        
        if success:
            # Validate
            valid, errors = validate_solution(grid, agents, paths)
            
            print(f"  ✓ Solved")
            print(f"    Cost: {cost}, Makespan: {makespan}, Time: {time_s:.4f}s")
            print(f"    Valid: {valid}")
            
            if valid:
                print(f"    Paths:")
                for agent_id, path in paths.items():
                    print(f"      Agent {agent_id}: {' -> '.join(f'({p[0]},{p[1]})' for p in path)}")
        else:
            print(f"  ✗ No solution found")


if __name__ == "__main__":
    main()
