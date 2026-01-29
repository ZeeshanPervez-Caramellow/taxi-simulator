"""
Graphics and rendering functions for the Taxi Simulator.
"""

import pygame
from config import (
    CELL, SIZE, WINDOW_WIDTH, PANEL_HEIGHT,
    ROAD_COLOR, ROAD_LINE_COLOR, SIDEWALK_COLOR,
    BUILDING_COLORS, TAXI_YELLOW, TAXI_BLACK,
    PASSENGER_COLOR, DEST_COLOR, PANEL_COLOR,
    BUTTON_COLOR, BUTTON_HOVER, TEXT_COLOR,
    HIGHLIGHT_TAXI, HIGHLIGHT_PICKUP, HIGHLIGHT_DROP,
    CONSTRUCTION_COLOR, PARK_COLOR, WATER_COLOR,
    OBSTACLE_BUILDING, OBSTACLE_CONSTRUCTION, OBSTACLE_PARK, OBSTACLE_WATER
)


def draw_road_cell(screen, row, col):
    """Draw a road cell with lane markings."""
    x = col * CELL
    y = row * CELL
    
    # Main road
    pygame.draw.rect(screen, ROAD_COLOR, (x, y, CELL, CELL))
    
    # Road border (sidewalk effect)
    pygame.draw.rect(screen, SIDEWALK_COLOR, (x, y, CELL, CELL), 2)
    
    # Road markings (dashed lines)
    dash_length = 8
    gap = 6
    
    # Horizontal dashes
    for i in range(0, CELL, dash_length + gap):
        pygame.draw.line(screen, ROAD_LINE_COLOR, 
                        (x + i, y + CELL // 2), 
                        (x + min(i + dash_length, CELL), y + CELL // 2), 1)
    
    # Vertical dashes
    for i in range(0, CELL, dash_length + gap):
        pygame.draw.line(screen, ROAD_LINE_COLOR, 
                        (x + CELL // 2, y + i), 
                        (x + CELL // 2, y + min(i + dash_length, CELL)), 1)


def draw_obstacle(screen, row, col, obstacle_type, seed):
    """Draw an obstacle based on its type."""
    x = col * CELL
    y = row * CELL
    
    if obstacle_type == OBSTACLE_BUILDING:
        _draw_building(screen, x, y, seed)
    elif obstacle_type == OBSTACLE_CONSTRUCTION:
        _draw_construction(screen, x, y)
    elif obstacle_type == OBSTACLE_PARK:
        _draw_park(screen, x, y)
    elif obstacle_type == OBSTACLE_WATER:
        _draw_water(screen, x, y)


def _draw_building(screen, x, y, seed):
    """Draw a building obstacle."""
    margin = 3
    color = BUILDING_COLORS[seed % len(BUILDING_COLORS)]
    pygame.draw.rect(screen, color, (x + margin, y + margin, CELL - margin*2, CELL - margin*2))
    pygame.draw.rect(screen, (30, 30, 30), (x + margin, y + margin, CELL - margin*2, CELL - margin*2), 2)
    
    # Windows
    window_color = (200, 220, 255) if seed % 3 != 0 else (255, 255, 150)
    for wy in range(y + 10, y + CELL - 10, 14):
        for wx in range(x + 10, x + CELL - 10, 14):
            pygame.draw.rect(screen, window_color, (wx, wy, 8, 8))


def _draw_construction(screen, x, y):
    """Draw a construction zone obstacle."""
    pygame.draw.rect(screen, (100, 80, 60), (x + 2, y + 2, CELL - 4, CELL - 4))
    
    # Striped barrier
    for i in range(0, CELL, 12):
        pygame.draw.polygon(screen, CONSTRUCTION_COLOR, [
            (x + i, y + 2), (x + min(i + 8, CELL - 2), y + 2),
            (x + min(i + 14, CELL - 2), y + 12), (x + i + 6, y + 12)
        ])
    
    # Construction equipment
    pygame.draw.rect(screen, (255, 200, 0), (x + CELL//3, y + CELL//3, CELL//3, CELL//3))
    pygame.draw.rect(screen, (50, 50, 50), (x + CELL//3, y + CELL//3, CELL//3, CELL//3), 2)
    
    # Warning sign
    pygame.draw.polygon(screen, (255, 200, 0), [
        (x + CELL//2, y + 15), (x + CELL//2 - 12, y + 35), (x + CELL//2 + 12, y + 35)
    ])
    pygame.draw.polygon(screen, (0, 0, 0), [
        (x + CELL//2, y + 15), (x + CELL//2 - 12, y + 35), (x + CELL//2 + 12, y + 35)
    ], 2)


def _draw_park(screen, x, y):
    """Draw a park obstacle."""
    pygame.draw.rect(screen, PARK_COLOR, (x + 2, y + 2, CELL - 4, CELL - 4))
    
    # Trees
    tree_positions = [(x + 15, y + 15), (x + CELL - 20, y + 15), (x + CELL//2, y + CELL - 20)]
    for tx, ty in tree_positions:
        pygame.draw.rect(screen, (101, 67, 33), (tx - 3, ty + 8, 6, 12))  # Trunk
        pygame.draw.circle(screen, (34, 100, 34), (tx, ty), 10)  # Foliage
        pygame.draw.circle(screen, (50, 120, 50), (tx - 4, ty + 4), 7)
        pygame.draw.circle(screen, (50, 120, 50), (tx + 4, ty + 4), 7)
    
    # Bench
    pygame.draw.rect(screen, (101, 67, 33), (x + CELL//2 - 12, y + CELL//2 + 5, 24, 6))


def _draw_water(screen, x, y):
    """Draw a water obstacle."""
    pygame.draw.rect(screen, WATER_COLOR, (x + 2, y + 2, CELL - 4, CELL - 4))
    
    # Water ripples
    for i in range(3):
        pygame.draw.arc(screen, (100, 180, 240), 
                      (x + 10 + i*15, y + 20 + i*10, 20, 10), 0, 3.14, 2)
    
    # Small waves
    pygame.draw.line(screen, (100, 180, 240), (x + 10, y + CELL//2), (x + 25, y + CELL//2 - 5), 2)
    pygame.draw.line(screen, (100, 180, 240), (x + 25, y + CELL//2 - 5), (x + 40, y + CELL//2), 2)
    pygame.draw.line(screen, (100, 180, 240), (x + 40, y + CELL//2), (x + 55, y + CELL//2 - 5), 2)


def draw_taxi(screen, row, col, angle, has_passenger):
    """Draw the taxi."""
    cx = col * CELL + CELL // 2
    cy = row * CELL + CELL // 2
    
    # Shadow
    pygame.draw.ellipse(screen, (30, 30, 30, 100), (cx - 22, cy + 8, 44, 12))
    
    # Body
    pygame.draw.rect(screen, TAXI_YELLOW, pygame.Rect(cx - 20, cy - 12, 40, 24), border_radius=6)
    
    # Roof
    pygame.draw.rect(screen, (230, 180, 0), pygame.Rect(cx - 12, cy - 8, 24, 16), border_radius=3)
    
    # Windows
    pygame.draw.rect(screen, (100, 150, 200), (cx - 10, cy - 6, 8, 12), border_radius=2)
    pygame.draw.rect(screen, (100, 150, 200), (cx + 2, cy - 6, 8, 12), border_radius=2)
    
    # Wheels
    pygame.draw.circle(screen, TAXI_BLACK, (cx - 14, cy + 10), 5)
    pygame.draw.circle(screen, TAXI_BLACK, (cx + 14, cy + 10), 5)
    
    # Sign on top (red = occupied, green = available)
    sign_color = (255, 80, 80) if has_passenger else (80, 255, 80)
    pygame.draw.rect(screen, sign_color, (cx - 8, cy - 15, 16, 7), border_radius=2)
    
    # Headlights
    pygame.draw.circle(screen, (255, 255, 200), (cx - 16, cy - 2), 3)
    pygame.draw.circle(screen, (255, 255, 200), (cx + 16, cy - 2), 3)


def draw_passenger(screen, row, col):
    """Draw a waiting passenger."""
    cx = col * CELL + CELL // 2
    cy = row * CELL + CELL // 2
    
    # Shadow
    pygame.draw.ellipse(screen, (30, 30, 30, 100), (cx - 10, cy + 15, 20, 6))
    
    # Head
    pygame.draw.circle(screen, (255, 220, 180), (cx, cy - 10), 8)
    
    # Body
    pygame.draw.rect(screen, PASSENGER_COLOR, (cx - 6, cy - 2, 12, 16), border_radius=3)
    
    # Legs
    pygame.draw.rect(screen, (50, 50, 100), (cx - 5, cy + 14, 4, 8))
    pygame.draw.rect(screen, (50, 50, 100), (cx + 1, cy + 14, 4, 8))
    
    # Waving hand
    pygame.draw.line(screen, (255, 220, 180), (cx + 6, cy + 2), (cx + 14, cy - 10), 3)
    
    # Suitcase
    pygame.draw.rect(screen, (139, 69, 19), (cx - 16, cy + 5, 8, 12), border_radius=2)
    pygame.draw.rect(screen, (100, 50, 10), (cx - 14, cy + 3, 4, 2))


def draw_destination(screen, row, col):
    """Draw the drop-off destination."""
    cx = col * CELL + CELL // 2
    cy = row * CELL + CELL // 2
    
    # Checkered ground
    for i in range(4):
        for j in range(4):
            color = (255, 255, 255) if (i + j) % 2 == 0 else (40, 40, 40)
            pygame.draw.rect(screen, color, (cx - 20 + i*10, cy + 5 + j*10, 10, 10))
    
    # Flag pole
    pygame.draw.rect(screen, (80, 80, 80), (cx - 2, cy - 25, 4, 35))
    
    # Flag
    points = [(cx + 2, cy - 25), (cx + 22, cy - 17), (cx + 2, cy - 9)]
    pygame.draw.polygon(screen, DEST_COLOR, points)
    pygame.draw.polygon(screen, (30, 130, 30), points, 2)
    
    # Star on flag
    pygame.draw.circle(screen, (255, 255, 255), (cx + 10, cy - 17), 4)


def draw_path_preview(screen, path_positions, obstacles):
    """Draw preview of the planned path."""
    for i, pos in enumerate(path_positions):
        if pos in obstacles:
            continue
        row, col = pos
        x = col * CELL + CELL // 2
        y = row * CELL + CELL // 2
        
        # Draw path dot
        s = pygame.Surface((CELL, CELL), pygame.SRCALPHA)
        pygame.draw.circle(s, (255, 165, 0, 80), (CELL // 2, CELL // 2), CELL // 4)
        screen.blit(s, (col * CELL, row * CELL))
        
        # Draw line to next position
        if i < len(path_positions) - 1:
            next_pos = path_positions[i + 1]
            nx = next_pos[1] * CELL + CELL // 2
            ny = next_pos[0] * CELL + CELL // 2
            pygame.draw.line(screen, (255, 140, 0), (x, y), (nx, ny), 2)


def draw_highlight(screen, row, col, color):
    """Draw a highlight overlay on a cell."""
    s = pygame.Surface((CELL, CELL), pygame.SRCALPHA)
    s.fill(color)
    screen.blit(s, (col * CELL, row * CELL))
    pygame.draw.rect(screen, color[:3], (col * CELL, row * CELL, CELL, CELL), 3)


def draw_panel(screen, font, state, taxi, taxi_start, pickup_pos, drop_pos, current_map, path_length):
    """Draw the control panel at the bottom of the screen."""
    # Panel background
    pygame.draw.rect(screen, PANEL_COLOR, (0, SIZE, WINDOW_WIDTH, PANEL_HEIGHT))
    pygame.draw.line(screen, (100, 100, 100), (0, SIZE), (WINDOW_WIDTH, SIZE), 2)
    
    # Title and map name
    title_font = pygame.font.Font(None, 28)
    title = title_font.render(f"TAXI SIM - {current_map['name']}", True, TAXI_YELLOW)
    screen.blit(title, (10, SIZE + 5))
    
    # Status info
    status, status_color = _get_status_text(state, taxi, path_length)
    status_text = font.render(status, True, status_color)
    screen.blit(status_text, (10, SIZE + 28))
    
    # Instructions
    small_font = pygame.font.Font(None, 16)
    inst = small_font.render("R:Reset | M:Map | ESC:Quit", True, (120, 120, 120))
    screen.blit(inst, (10, SIZE + 48))
    
    # Draw appropriate button
    return _draw_button(screen, state, taxi, small_font)


def _get_status_text(state, taxi, path_length):
    """Get status text and color based on game state."""
    status_map = {
        "select_taxi": ("1/3: Click TAXI start position (yellow)", HIGHLIGHT_TAXI[:3]),
        "select_pickup": ("2/3: Click PICKUP location (blue)", HIGHLIGHT_PICKUP[:3]),
        "select_drop": ("3/3: Click DROP-OFF location (green)", HIGHLIGHT_DROP[:3]),
        "no_path": ("NO PATH! Try again.", (255, 80, 80)),
    }
    
    if state in status_map:
        return status_map[state]
    
    if state == "running" and taxi:
        if taxi.trip_complete:
            return f"Complete! Fare: ${taxi.fare:.2f}", DEST_COLOR
        elif taxi.has_passenger:
            return f"To drop-off | ${taxi.fare:.2f}", TAXI_YELLOW
        else:
            return f"To pickup | {taxi.distance} blocks", PASSENGER_COLOR
    
    if path_length > 0:
        return f"Path: {path_length} blocks", TEXT_COLOR
    
    return "Ready", TEXT_COLOR


def _draw_button(screen, state, taxi, font):
    """Draw the appropriate button based on state."""
    button_rect = pygame.Rect(WINDOW_WIDTH - 75, SIZE + 65, 65, 28)
    mouse_pos = pygame.mouse.get_pos()
    
    if state == "ready":
        color = BUTTON_HOVER if button_rect.collidepoint(mouse_pos) else BUTTON_COLOR
        pygame.draw.rect(screen, color, button_rect, border_radius=5)
        btn_text = font.render("START", True, TEXT_COLOR)
        screen.blit(btn_text, (button_rect.x + 15, button_rect.y + 7))
        return button_rect
    
    elif state == "running" and taxi and taxi.trip_complete:
        color = BUTTON_HOVER if button_rect.collidepoint(mouse_pos) else BUTTON_COLOR
        pygame.draw.rect(screen, color, button_rect, border_radius=5)
        btn_text = font.render("NEW", True, TEXT_COLOR)
        screen.blit(btn_text, (button_rect.x + 18, button_rect.y + 7))
        return button_rect
    
    elif state == "no_path":
        color = (180, 80, 80) if button_rect.collidepoint(mouse_pos) else (150, 60, 60)
        pygame.draw.rect(screen, color, button_rect, border_radius=5)
        btn_text = font.render("RETRY", True, TEXT_COLOR)
        screen.blit(btn_text, (button_rect.x + 13, button_rect.y + 7))
        return button_rect
    
    return None
