"""Unit tests for conflict detection."""

import pytest
from mapf_bench.core import GridMap, Agent
from mapf_bench.core.conflict import (
    VertexConflict,
    EdgeConflict,
    detect_conflicts,
    find_first_conflict,
    has_conflict,
)


class TestConflictDetection:
    """Test cases for conflict detection."""
    
    def test_vertex_conflict(self):
        """Test vertex conflict detection."""
        paths = {
            0: [(0, 0), (1, 0), (2, 0)],
            1: [(2, 0), (1, 0), (0, 0)],
        }
        
        conflicts = detect_conflicts(paths)
        
        # At t=1, both agents are at (1, 0)
        assert len(conflicts) >= 1
        vertex_conflicts = [c for c in conflicts if isinstance(c, VertexConflict)]
        assert len(vertex_conflicts) >= 1
    
    def test_edge_conflict(self):
        """Test edge conflict (swap) detection."""
        paths = {
            0: [(0, 0), (0, 1)],
            1: [(0, 1), (0, 0)],
        }
        
        conflicts = detect_conflicts(paths)
        
        # Agents swap positions at t=0->1
        edge_conflicts = [c for c in conflicts if isinstance(c, EdgeConflict)]
        assert len(edge_conflicts) >= 1
    
    def test_no_conflict(self):
        """Test paths without conflicts."""
        paths = {
            0: [(0, 0), (0, 1), (0, 2)],
            1: [(2, 0), (2, 1), (2, 2)],
        }
        
        conflicts = detect_conflicts(paths)
        
        assert len(conflicts) == 0
    
    def test_find_first_conflict(self):
        """Test finding the first conflict."""
        paths = {
            0: [(0, 0), (1, 0), (2, 0)],
            1: [(2, 0), (2, 0), (2, 0)],  # Wait at goal
            2: [(0, 2), (0, 2), (0, 2)],  # Wait at goal
        }
        
        # Agent 0 and 1 meet at t=1
        first = find_first_conflict(paths)
        
        assert first is not None
        assert first.timestep == 1
    
    def test_has_conflict_function(self):
        """Test has_conflict function."""
        path1 = [(0, 0), (1, 0), (2, 0)]
        path2 = [(2, 0), (1, 0), (0, 0)]
        
        assert has_conflict(path1, path2) is True
        
        path3 = [(0, 0), (0, 1), (0, 2)]
        path4 = [(2, 0), (2, 1), (2, 2)]
        
        assert has_conflict(path3, path4) is False
    
    def test_conflict_at_goal(self):
        """Test conflict when agents are at goals."""
        paths = {
            0: [(0, 0), (0, 1), (0, 1)],  # Stays at goal
            1: [(2, 0), (2, 1), (0, 1)],  # Moves into goal
        }
        
        conflicts = detect_conflicts(paths)
        
        # Should detect vertex conflict at goal position
        vertex_conflicts = [c for c in conflicts if isinstance(c, VertexConflict)]
        assert len(vertex_conflicts) >= 1
    
    def test_multiple_agents(self):
        """Test conflict detection with multiple agents."""
        paths = {
            0: [(0, 0), (1, 0), (2, 0)],
            1: [(2, 0), (1, 0), (0, 0)],
            2: [(0, 2), (1, 2), (2, 2)],
        }
        
        conflicts = detect_conflicts(paths)
        
        # Should detect conflicts between agents 0 and 1
        assert len(conflicts) >= 1
    
    def test_vertex_conflict_dataclass(self):
        """Test VertexConflict dataclass."""
        conflict = VertexConflict(
            agent1=0,
            agent2=1,
            position=(1, 1),
            timestep=5
        )
        
        assert conflict.agent1 == 0
        assert conflict.agent2 == 1
        assert conflict.position == (1, 1)
        assert conflict.timestep == 5
    
    def test_edge_conflict_dataclass(self):
        """Test EdgeConflict dataclass."""
        conflict = EdgeConflict(
            agent1=0,
            agent2=1,
            pos1=(0, 0),
            pos2=(0, 1),
            timestep=3
        )
        
        assert conflict.agent1 == 0
        assert conflict.agent2 == 1
        assert conflict.pos1 == (0, 0)
        assert conflict.pos2 == (0, 1)
        assert conflict.timestep == 3
