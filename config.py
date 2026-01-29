"""
Configuration settings and constants for the Taxi Simulator.
"""

# ---------- Grid Settings -----------
GRID = 8
CELL = 55
SIZE = GRID * CELL
PANEL_HEIGHT = 100
WINDOW_WIDTH = SIZE
WINDOW_HEIGHT = SIZE + PANEL_HEIGHT

# ---------- Colors -----------
ROAD_COLOR = (50, 50, 50)
ROAD_LINE_COLOR = (255, 255, 100)
SIDEWALK_COLOR = (160, 160, 160)
GRASS_COLOR = (76, 153, 76)
BUILDING_COLORS = [(139, 90, 43), (160, 82, 45), (105, 105, 105), (119, 136, 153), (178, 102, 102)]
TAXI_YELLOW = (255, 204, 0)
TAXI_BLACK = (30, 30, 30)
PASSENGER_COLOR = (65, 105, 225)
DEST_COLOR = (50, 205, 50)
PANEL_COLOR = (40, 44, 52)
BUTTON_COLOR = (70, 130, 180)
BUTTON_HOVER = (100, 149, 237)
TEXT_COLOR = (255, 255, 255)

# ---------- Highlight Colors -----------
HIGHLIGHT_TAXI = (255, 220, 100, 150)
HIGHLIGHT_PICKUP = (100, 200, 255, 150)
HIGHLIGHT_DROP = (100, 255, 100, 150)
PATH_COLOR = (255, 165, 0, 100)

# ---------- Obstacle Colors -----------
OBSTACLE_COLOR = (80, 80, 80)
CONSTRUCTION_COLOR = (255, 165, 0)
PARK_COLOR = (34, 139, 34)
WATER_COLOR = (64, 164, 223)

# ---------- Obstacle Types -----------
OBSTACLE_BUILDING = "building"
OBSTACLE_CONSTRUCTION = "construction"
OBSTACLE_PARK = "park"
OBSTACLE_WATER = "water"

# ---------- Movement Directions -----------
MOVES = {
    "UP": (-1, 0),
    "DOWN": (1, 0),
    "LEFT": (0, -1),
    "RIGHT": (0, 1)
}

# ---------- Game Settings -----------
MOVE_DELAY = 200  # milliseconds between taxi moves
FARE_PER_BLOCK = 2.5  # dollars per block traveled
