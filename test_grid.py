"""Unit tests for GridMap."""

import pytest
from mapf_bench.core.grid import GridMap


class TestGridMap:
    """Test cases for GridMap class."""
    
    def test_create_from_string(self):
        """Test creating grid from string."""
        grid = GridMap.from_string("""
            . . . .
            . # . .
            . . . .
        """)
        
        assert grid.width == 4
        assert grid.height == 3
        assert (1, 1) in grid.obstacles
    
    def test_create_from_list(self):
        """Test creating grid from 2D list."""
        grid_list = [
            [0, 0, 0],
            [0, 1, 0],
            [0, 0, 0],
        ]
        grid = GridMap.from_list(grid_list)
        
        assert grid.width == 3
        assert grid.height == 3
        assert (1, 1) in grid.obstacles
    
    def test_is_valid(self):
        """Test position validation."""
        grid = GridMap(5, 5)
        
        assert grid.is_valid((0, 0)) is True
        assert grid.is_valid((4, 4)) is True
        assert grid.is_valid((-1, 0)) is False
        assert grid.is_valid((0, 5)) is False
        assert grid.is_valid((5, 5)) is False
    
    def test_is_free(self):
        """Test free cell checking."""
        grid = GridMap(5, 5, obstacles={(2, 2)})
        
        assert grid.is_free((0, 0)) is True
        assert grid.is_free((2, 2)) is False
        assert grid.is_free((6, 6)) is False
    
    def test_get_neighbors_4_directions(self):
        """Test getting 4-direction neighbors."""
        grid = GridMap(3, 3)
        
        neighbors = grid.get_neighbors((1, 1), include_wait=False)
        expected = [(0, 1), (2, 1), (1, 0), (1, 2)]
        
        assert set(neighbors) == set(expected)
    
    def test_get_neighbors_with_wait(self):
        """Test getting 5-direction neighbors (with wait)."""
        grid = GridMap(3, 3)
        
        neighbors = grid.get_neighbors((1, 1), include_wait=True)
        expected = [(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)]
        
        assert set(neighbors) == set(expected)
    
    def test_get_neighbors_with_obstacles(self):
        """Test neighbors with obstacles."""
        grid = GridMap(3, 3, obstacles={(0, 1), (1, 0)})
        
        neighbors = grid.get_neighbors((1, 1), include_wait=False)
        
        assert (0, 1) not in neighbors
        assert (1, 0) not in neighbors
        assert (2, 1) in neighbors
        assert (1, 2) in neighbors
    
    def test_manhattan_distance(self):
        """Test Manhattan distance calculation."""
        grid = GridMap(10, 10)
        
        assert grid.manhattan_distance((0, 0), (3, 4)) == 7
        assert grid.manhattan_distance((0, 0), (0, 0)) == 0
        assert grid.manhattan_distance((2, 3), (5, 7)) == 7
    
    def test_empty_grid(self):
        """Test empty grid (no obstacles)."""
        grid = GridMap(2, 2)
        
        assert len(grid.obstacles) == 0
        assert grid.is_free((0, 0)) is True
        assert grid.is_free((1, 1)) is True
    
    def test_to_list(self):
        """Test converting grid to list."""
        grid = GridMap(2, 2, obstacles={(0, 1)})
        result = grid.to_list()
        
        assert result == [[0, 1], [0, 0]]
    
    def test_repr(self):
        """Test string representation."""
        grid = GridMap(3, 3, obstacles={(1, 1)})
        repr_str = repr(grid)
        
        assert "GridMap" in repr_str
        assert "width=3" in repr_str
        assert "height=3" in repr_str
