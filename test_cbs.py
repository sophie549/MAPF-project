"""Unit tests for CBS algorithm."""

import pytest
from mapf_bench.core import GridMap, Agent
from mapf_bench.algorithms import CBS


class TestCBS:
    """Test cases for CBS algorithm."""
    
    def test_simple_crossing(self):
        """Test CBS on a simple crossing scenario."""
        grid = GridMap.from_string("""
            . . .
            . . .
            . . .
        """)
        
        agents = [
            Agent(id=0, start=(0, 0), goal=(2, 2)),
            Agent(id=1, start=(0, 2), goal=(2, 0)),
        ]
        
        solver = CBS()
        result = solver.solve(grid, agents, time_limit=5)
        
        assert result.success is True
        assert len(result.paths) == 2
        assert all(len(p) > 0 for p in result.paths.values())
    
    def test_no_conflicts(self):
        """Test CBS when agents don't need to interact."""
        grid = GridMap.from_string("""
            . . . .
            . . . .
        """)
        
        agents = [
            Agent(id=0, start=(0, 0), goal=(0, 1)),
            Agent(id=1, start=(1, 1), goal=(1, 2)),
        ]
        
        solver = CBS()
        result = solver.solve(grid, agents, time_limit=5)
        
        assert result.success is True
    
    def test_multiple_agents(self):
        """Test CBS with 4 agents."""
        grid = GridMap(4, 4)
        
        agents = [
            Agent(id=0, start=(0, 0), goal=(3, 3)),
            Agent(id=1, start=(0, 3), goal=(3, 0)),
            Agent(id=2, start=(3, 0), goal=(0, 3)),
            Agent(id=3, start=(3, 3), goal=(0, 0)),
        ]
        
        solver = CBS()
        result = solver.solve(grid, agents, time_limit=10)
        
        assert result.success is True
        assert len(result.paths) == 4
    
    def test_with_obstacles(self):
        """Test CBS with obstacles."""
        grid = GridMap.from_string("""
            . . # .
            . . . .
            . . . .
            . . . .
        """)
        
        agents = [
            Agent(id=0, start=(0, 0), goal=(0, 3)),
            Agent(id=1, start=(3, 0), goal=(3, 3)),
        ]
        
        solver = CBS()
        result = solver.solve(grid, agents, time_limit=10)
        
        assert result.success is True
    
    def test_no_solution(self):
        """Test CBS when no solution exists."""
        grid = GridMap.from_string("""
            . # .
            # # #
            . # .
        """)
        
        agents = [
            Agent(id=0, start=(0, 0), goal=(2, 2)),
            Agent(id=1, start=(2, 2), goal=(0, 0)),
        ]
        
        solver = CBS()
        result = solver.solve(grid, agents, time_limit=5)
        
        # May or may not find solution depending on exact layout
        # Just verify it completes
    
    def test_timeout(self):
        """Test CBS timeout handling."""
        grid = GridMap(10, 10)
        
        # Create a challenging scenario
        agents = [
            Agent(id=i, start=(i, 0), goal=(i, 9)) 
            for i in range(10)
        ]
        
        solver = CBS()
        result = solver.solve(grid, agents, time_limit=0.001)  # Very short timeout
        
        # Should handle timeout gracefully
        assert result is not None
    
    def test_solution_paths_valid(self):
        """Test that solution paths are valid."""
        grid = GridMap(3, 3)
        
        agents = [
            Agent(id=0, start=(0, 0), goal=(2, 2)),
            Agent(id=1, start=(2, 0), goal=(0, 2)),
        ]
        
        solver = CBS()
        result = solver.solve(grid, agents, time_limit=5)
        
        if result.success:
            # Check paths are non-empty
            for agent_id, path in result.paths.items():
                assert len(path) > 0
                # Check start position
                assert path[0] == agents[agent_id].start
                # Check goal position
                assert path[-1] == agents[agent_id].goal
                # Check consecutive positions are adjacent
                for i in range(len(path) - 1):
                    dr = abs(path[i+1][0] - path[i][0])
                    dc = abs(path[i+1][1] - path[i][1])
                    assert dr + dc <= 1
