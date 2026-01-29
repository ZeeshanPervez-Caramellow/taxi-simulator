"""
Pathfinding algorithms for the Taxi Simulator.
"""

from collections import deque
from config import GRID, MOVES


def bfs(start, goal, obstacles):
    """
    Breadth-First Search pathfinding algorithm.
    
    Args:
        start: Starting position (row, col)
        goal: Goal position (row, col)
        obstacles: Set of obstacle positions to avoid
        
    Returns:
        List of actions (UP, DOWN, LEFT, RIGHT) or None if no path found
    """
    if start == goal:
        return []
    if start in obstacles or goal in obstacles:
        return None
    
    queue = deque([(start, [])])
    visited = set()

    while queue:
        pos, path = queue.popleft()

        if pos == goal:
            return path

        if pos in visited:
            continue

        visited.add(pos)

        for action, (dx, dy) in MOVES.items():
            nx, ny = pos[0] + dx, pos[1] + dy
            if 0 <= nx < GRID and 0 <= ny < GRID and (nx, ny) not in obstacles:
                queue.append(((nx, ny), path + [action]))
    
    return None


def get_path_positions(start, path):
    """
    Convert path actions to list of positions.
    
    Args:
        start: Starting position (row, col)
        path: List of actions
        
    Returns:
        List of positions along the path
    """
    positions = [start]
    pos = start
    for action in path:
        dx, dy = MOVES[action]
        pos = (pos[0] + dx, pos[1] + dy)
        positions.append(pos)
    return positions


def calculate_full_path(taxi_start, pickup_pos, drop_pos, obstacles):
    """
    Calculate complete path from taxi start to pickup to drop-off.
    
    Args:
        taxi_start: Taxi starting position
        pickup_pos: Passenger pickup position
        drop_pos: Drop-off destination position
        obstacles: Set of obstacle positions
        
    Returns:
        Tuple of (full_path, path_positions) or (None, None) if no path
    """
    path1 = bfs(taxi_start, pickup_pos, obstacles)
    path2 = bfs(pickup_pos, drop_pos, obstacles)
    
    if path1 is None or path2 is None:
        return None, None
    
    full_path = path1 + path2
    path_positions = get_path_positions(taxi_start, full_path)
    
    return full_path, path_positions
