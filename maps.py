"""
Map layouts with obstacle definitions.
"""

from config import (
    OBSTACLE_BUILDING, 
    OBSTACLE_CONSTRUCTION, 
    OBSTACLE_PARK, 
    OBSTACLE_WATER
)

MAP_LAYOUTS = [
    {
        "name": "Downtown",
        "obstacles": {
            (1, 1): OBSTACLE_BUILDING, (1, 2): OBSTACLE_BUILDING,
            (1, 5): OBSTACLE_BUILDING, (1, 6): OBSTACLE_BUILDING,
            (3, 3): OBSTACLE_CONSTRUCTION, (3, 4): OBSTACLE_CONSTRUCTION,
            (5, 1): OBSTACLE_BUILDING, (6, 1): OBSTACLE_BUILDING,
            (5, 6): OBSTACLE_BUILDING, (6, 6): OBSTACLE_BUILDING,
            (7, 3): OBSTACLE_PARK, (7, 4): OBSTACLE_PARK,
        }
    },
    {
        "name": "Waterfront",
        "obstacles": {
            (0, 6): OBSTACLE_WATER, (0, 7): OBSTACLE_WATER, (1, 7): OBSTACLE_WATER,
            (2, 2): OBSTACLE_BUILDING, (3, 2): OBSTACLE_BUILDING,
            (4, 4): OBSTACLE_PARK, (4, 5): OBSTACLE_PARK, (5, 4): OBSTACLE_PARK,
            (6, 1): OBSTACLE_CONSTRUCTION, (6, 2): OBSTACLE_CONSTRUCTION,
        }
    },
    {
        "name": "Industrial",
        "obstacles": {
            (1, 2): OBSTACLE_BUILDING, (1, 3): OBSTACLE_BUILDING, (2, 2): OBSTACLE_BUILDING,
            (3, 5): OBSTACLE_CONSTRUCTION, (4, 5): OBSTACLE_CONSTRUCTION,
            (5, 1): OBSTACLE_BUILDING, (5, 2): OBSTACLE_BUILDING,
            (6, 5): OBSTACLE_PARK, (6, 6): OBSTACLE_PARK,
        }
    },
    {
        "name": "Maze City",
        "obstacles": {
            (1, 1): OBSTACLE_BUILDING, (1, 3): OBSTACLE_BUILDING, (1, 5): OBSTACLE_BUILDING,
            (3, 2): OBSTACLE_BUILDING, (3, 4): OBSTACLE_BUILDING, (3, 6): OBSTACLE_BUILDING,
            (5, 1): OBSTACLE_BUILDING, (5, 3): OBSTACLE_BUILDING, (5, 5): OBSTACLE_BUILDING,
            (7, 2): OBSTACLE_PARK, (7, 4): OBSTACLE_CONSTRUCTION, (7, 6): OBSTACLE_WATER,
        }
    },
]


def get_map(index):
    """Get map by index with wrapping."""
    return MAP_LAYOUTS[index % len(MAP_LAYOUTS)]


def get_map_count():
    """Get total number of maps."""
    return len(MAP_LAYOUTS)
