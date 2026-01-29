"""
Game entities: Taxi and related classes.
"""

from config import GRID, MOVES, FARE_PER_BLOCK


class Taxi:
    """Represents the taxi in the simulation."""
    
    def __init__(self, start_pos, passenger_pos, dest_pos):
        """
        Initialize a new Taxi.
        
        Args:
            start_pos: Starting position (row, col)
            passenger_pos: Passenger pickup position
            dest_pos: Drop-off destination position
        """
        self.pos = start_pos
        self.passenger = passenger_pos
        self.dest = dest_pos
        self.has_passenger = False
        self.trip_complete = False
        self.fare = 0
        self.distance = 0
        self.angle = 0
        self.target_angle = 0

    def move(self, action):
        """
        Move the taxi in the specified direction.
        
        Args: action: Direction to move (UP, DOWN, LEFT, RIGHT)
            
        Returns: String indicating result: "pickup", "dropoff", or "move"
        """
        dx, dy = MOVES[action]
        x, y = self.pos
        nx, ny = x + dx, y + dy

        # Update taxi angle based on direction
        angle_map = {
            "UP": 0,
            "DOWN": 180,
            "LEFT": 90,
            "RIGHT": -90
        }
        self.target_angle = angle_map.get(action, 0)

        if 0 <= nx < GRID and 0 <= ny < GRID:
            self.pos = (nx, ny)
            self.distance += 1
            self.fare = self.distance * FARE_PER_BLOCK

        # Check for pickup
        if self.pos == self.passenger and not self.has_passenger:
            self.has_passenger = True
            return "pickup"

        # Check for drop-off
        if self.pos == self.dest and self.has_passenger:
            self.trip_complete = True
            return "dropoff"
        
        return "move"

    def reset(self, start_pos, passenger_pos, dest_pos):
        """Reset the taxi for a new trip."""
        self.pos = start_pos
        self.passenger = passenger_pos
        self.dest = dest_pos
        self.has_passenger = False
        self.trip_complete = False
        self.fare = 0
        self.distance = 0
        self.angle = 0
