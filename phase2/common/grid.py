import random

NORMAL = 1
ROUGH = 3
OBSTACLE = -1

ROWS = 40
COLS = 40
START = (0, 0)
GOAL = (39, 39)


def create_grid(rows=ROWS, cols=COLS, obstacle_count=200, rough_count=160, seed=42):
    """Generate a reproducible grid using the given seed and terrain counts."""

    grid = [[NORMAL for _ in range(cols)] for _ in range(rows)]

    start = (0, 0)
    goal = (rows - 1, cols - 1)

    possible_cells = []
    for r in range(rows):
        for c in range(cols):
            if (r, c) != start and (r, c) != goal:
                possible_cells.append((r, c))

    rng = random.Random(seed)

    obstacle_cells = rng.sample(possible_cells, obstacle_count)
    for r, c in obstacle_cells:
        grid[r][c] = OBSTACLE

    available_cells = []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == NORMAL and (r, c) != start and (r, c) != goal:
                available_cells.append((r, c))

    rough_cells = rng.sample(available_cells, rough_count)
    for r, c in rough_cells:
        grid[r][c] = ROUGH

    return grid

    
def get_neighbors(grid, state):
    """Return valid neighboring cells and their entry costs in U, D, L, R order."""
    
    row, col = state
    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    neighbors = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        inside_grid = (
            0 <= new_row < len(grid)
            and 0 <= new_col < len(grid[0])
        )

        if inside_grid and grid[new_row][new_col] != OBSTACLE:
            next_state = (new_row, new_col)
            step_cost = grid[new_row][new_col]
            neighbors.append((next_state, step_cost))

    return neighbors

    


def count_cells(grid):
    """Count normal, rough, and obstacle cells in the grid."""
    
    normal_count = 0
    rough_count = 0
    obstacle_count = 0

    for row in grid:
        for cell in row:
            if cell == NORMAL:
                normal_count += 1
            elif cell == ROUGH:
                rough_count += 1
            elif cell == OBSTACLE:
                obstacle_count += 1

    return normal_count, rough_count, obstacle_count

    

def show_grid(grid, start=START, goal=GOAL):
    for r in range(len(grid)):
        line = ""
        for c in range(len(grid[0])):
            if (r, c) == start:
                line += "S "
            elif (r, c) == goal:
                line += "G "
            elif grid[r][c] == OBSTACLE:
                line += "# "
            elif grid[r][c] == ROUGH:
                line += "R "
            else:
                line += ". "
        print(line)


if __name__ == "__main__":
    grid = create_grid()
    normal, rough, obstacles = count_cells(grid)

    print("Grid size:", len(grid), "x", len(grid[0]))
    print("Start:", START)
    print("Goal:", GOAL)
    print("Normal cells:", normal)
    print("Rough cells:", rough)
    print("Obstacle cells:", obstacles)
    print("Neighbors of Start:", get_neighbors(grid, START))
