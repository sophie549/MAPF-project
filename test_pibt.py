"""Unit tests for PIBT algorithm."""

import pytest
from mapf_bench.core import GridMap, Agent
from mapf_bench.algorithms import PIBT, PIBTPlanner


class TestPIBT:
    """Test cases for PIBT algorithm."""
    
    def test_simple_scenario(self):
        """Test PIBT on a simple scenario."""
        grid = GridMap(3, 3)
        
        agents = [
            Agent(id=0, start=(0, 0), goal=(2, 2)),
            Agent(id=1, start=(2, 0), goal=(0, 2)),
        ]
        
        solver = PIBT()
        result = solver.solve(grid, agents, time_limit=5)
        
        assert result['success'] is True
        assert len(result['paths']) == 2
    
    def test_no_conflicts_needed(self):
        """Test PIBT when agents don't need to interact."""
        grid = GridMap(4, 4)
        
        agents = [
            Agent(id=0, start=(0, 0), goal=(0, 1)),
            Agent(id=1, start=(3, 3), goal=(3, 2)),
        ]
        
        solver = PIBT()
        result = solver.solve(grid, agents, time_limit=5)
        
        assert result['success'] is True
    
    def test_multiple_agents(self):
        """Test PIBT with multiple agents."""
        grid = GridMap(4, 4)
        
        agents = [
            Agent(id=i, start=(i, 0), goal=(i, 3))
            for i in range(4)
        ]
        
        solver = PIBT()
        result = solver.solve(grid, agents, time_limit=5)
        
        assert result['success'] is True
    
    def test_planner_step(self):
        """Test PIBTPlanner step-by-step execution."""
        grid = GridMap(3, 3)
        
        agents = [
            Agent(id=0, start=(0, 0), goal=(2, 2)),
            Agent(id=1, start=(2, 2), goal=(0, 0)),
        ]
        
        planner = PIBTPlanner(grid, agents)
        
        # Execute a few steps
        for _ in range(5):
            next_pos = planner.step()
            assert len(next_pos) == 2
    
    def test_priorities(self):
        """Test that priority ordering is respected."""
        grid = GridMap(3, 3)
        
        agents = [
            Agent(id=0, start=(0, 0), goal=(2, 2)),
            Agent(id=1, start=(0, 2), goal=(2, 0)),
        ]
        
        planner = PIBTPlanner(grid, agents)
        
        # Check priorities are set
        assert planner.priorities[0] == 0
        assert planner.priorities[1] == 1
    
    def test_with_obstacles(self):
        """Test PIBT with obstacles."""
        grid = GridMap.from_string("""
            . . . .
            . # # .
            . . . .
            . . . .
        """)
        
        agents = [
            Agent(id=0, start=(0, 0), goal=(0, 3)),
            Agent(id=1, start=(3, 3), goal=(3, 0)),
        ]
        
        solver = PIBT()
        result = solver.solve(grid, agents, time_limit=5)
        
        assert result['success'] is True
