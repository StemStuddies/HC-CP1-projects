# HC, 1, Maze Generator
import random
import turtle

ROWS = 8
COLS = 8
CELL = 40            # size of each square in pixels
WALL_CHANCE = 0.35   # chance an extra cell becomes a wall
grid = []
for row in range(0,ROWS):
    grid.append([])
    for col in range(0,COLS):
        grid[row].append("n") 

def setup_screen(grid):
    """Create the screen and the drawing turtle, and return them."""
    screen = turtle.screen()
    return screen


def carve_path(grid):
    """Mark a path of 0s from the top-left to the bottom-right."""
    grid[][]


def generate_maze():
    """Return a ROWS x COLS grid: 0 = path, 1 = wall."""
    pass


def draw_square(pen, x, y, color):
    """Draw one filled square with its top-left corner at (x, y)."""
    pass


def draw_maze(pen, grid):
    """Use nested loops to draw every cell in the grid."""
    pass


def main():
    screen, pen = setup_screen()
    grid = generate_maze()
    draw_maze(pen, grid)
    screen.update()
    screen.mainloop()


main()

