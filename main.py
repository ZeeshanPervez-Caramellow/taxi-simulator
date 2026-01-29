"""
Taxi Simulator - AI Pathfinding Demo

A visual simulation demonstrating BFS pathfinding with obstacles.
The taxi navigates from start position to pickup a passenger,
then delivers them to the drop-off destination.

Project Structure:
    - main.py       : Entry point
    - config.py     : Settings and constants
    - maps.py       : Map layouts with obstacles
    - pathfinding.py: BFS algorithm
    - entities.py   : Taxi class
    - graphics.py   : Drawing functions
    - game.py       : Game loop and state management

Controls:
    - Click to select: Taxi start → Pickup → Drop-off
    - R: Reset
    - M: Change map
    - ESC: Quit
"""

from game import Game


def main():
    """Entry point for the Taxi Simulator."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
