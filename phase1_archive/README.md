# Robot Path Planning

## Project Overview

Robot Path Planning is a search-based project developed for the CSAI 301 course.

The project focuses on finding a path for a robot moving through a 2D grid environment. The grid contains normal terrain, rough terrain, and obstacles. The robot must move from the starting position to the goal while avoiding obstacles and minimizing the path cost.

Phase I implements and compares four uninformed search algorithms:

- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Uniform-Cost Search (UCS)
- Iterative Deepening Search (IDS)

## Problem Description

The environment is represented as a 40 × 40 grid.

| Property | Value |
|---|---|
| Grid Size | 40 × 40 |
| Total Cells | 1,600 |
| Normal Cells | 1,240 |
| Rough Terrain Cells | 160 |
| Obstacle Cells | 200 |
| Traversable States | 1,400 |
| Start Position | (0, 0) |
| Goal Position | (39, 39) |
| Random Seed | 42 |

### Movement Rules

The robot can move in four directions:

- Up
- Down
- Left
- Right

Diagonal movement is not allowed. The robot cannot move outside the grid or enter obstacle cells.

### Movement Costs

| Cell Type | Cost |
|---|---:|
| Normal Terrain | 1 |
| Rough Terrain | 3 |
| Obstacle | Not allowed |

The cost is paid when entering a cell. The starting cell has no entry cost.

## Search Algorithms

### 1. Breadth-First Search (BFS)

Uses a FIFO queue to explore states level by level. It finds a path with the minimum number of moves, but it does not guarantee the minimum path cost when movement costs differ.

### 2. Depth-First Search (DFS)

Uses a LIFO stack to explore one path deeply before backtracking. It can find a valid path, but it does not guarantee a shortest or minimum-cost solution.

### 3. Uniform-Cost Search (UCS)

Uses a priority queue to expand the state with the lowest accumulated path cost. It considers the different terrain costs and finds an optimal solution in terms of total path cost.

### 4. Iterative Deepening Search (IDS)

Repeatedly performs depth-limited DFS while increasing the depth limit. It finds a solution at the minimum depth but repeats search work across iterations.

## Project Structure

```text
Robot_Path_Planning/
│
├── algorithms/
│   ├── __init__.py
│   ├── bfs.py
│   ├── dfs.py
│   ├── ucs.py
│   └── ids.py
│
├── visualization/
│   ├── __init__.py
│   └── draw_grid.py
│
├── results/
│   ├── bfs_result.png
│   ├── dfs_result.png
│   ├── ucs_result.png
│   ├── ids_result.png
│   └── comparison.csv
│
├── report/
│   └── Robot_Path_Planning_Phase1_Report.pdf
│
├── grid.py
├── experiments.py
├── main.py
├── requirements.txt
└── README.md
```

### Main Files

- **main.py:** Entry point used to run the complete project.
- **grid.py:** Creates the grid, defines terrain types, and generates valid neighboring states.
- **experiments.py:** Runs the four algorithms, prints their results, and saves the comparison data.
- **algorithms/:** Contains the individual implementations of BFS, DFS, UCS, and IDS.
- **visualization/draw_grid.py:** Generates visual representations of the grid and the search results.
- **results/:** Stores the generated images and CSV comparison file.
- **report/:** Contains the Phase I project report.
- **requirements.txt:** Lists the required Python packages.

## Requirements

- Python 3
- Matplotlib

Install the required package using:

```bash
python -m pip install -r requirements.txt
```

## How to Run

1. Open the project folder in VS Code.
2. Open the integrated terminal.
3. Make sure the terminal is located in the project root directory.
4. Install the requirements:

```bash
python -m pip install -r requirements.txt
```

5. Run the main program:

```bash
python main.py
```

The program will generate the grid, execute all four search algorithms, display the performance results, save the comparison data, and generate the visualizations.

The program displays each algorithm's visualization in a separate window. Close the current visualization window to continue to the next one.

## Experimental Results

The following table shows one recorded execution using the grid generated with random seed 42.

| Algorithm | Path Cost | Moves | Generated | Expanded | Max Frontier |
|---|---:|---:|---:|---:|---:|
| BFS | 92 | 78 | 1,397 | 1,397 | 40 |
| DFS | 628 | 508 | 1,207 | 647 | 561 |
| UCS | 78 | 78 | 1,397 | 1,397 | 49 |
| IDS | 92 | 78 | 558,182 | 558,138 | 92 |

**Note:** Running time may vary between executions depending on the computer and its current workload. The values above represent one execution.

### Result Summary

- **BFS:** Found a path with the minimum number of moves.
- **DFS:** Found a valid but longer path.
- **UCS:** Found the minimum-cost path with a total cost of 78.
- **IDS:** Found a minimum-depth path but required many repeated search operations.

UCS achieved the lowest path cost because it considers the actual movement costs rather than only the number of moves.

## Output Files

After running the program, the following outputs are saved in the `results/` directory:

- `bfs_result.png` — BFS visualization.
- `dfs_result.png` — DFS visualization.
- `ucs_result.png` — UCS visualization.
- `ids_result.png` — IDS visualization.
- `comparison.csv` — Performance metrics and solution paths for all algorithms.

The CSV file includes the solution path, path cost, path length, generated nodes, expanded nodes, maximum frontier size, running time, and IDS-specific information when available.

The visualizations show the terrain types, obstacles, expanded cells, solution path, start position, and goal position. In the IDS visualization, expanded cells are displayed uniquely for readability, while the numerical metrics count the work across all iterations.

## Reproducibility

The grid is generated using a fixed random seed of `42`. This ensures that the same environment is used when the project is executed again, making the experimental comparison between algorithms reproducible.

## Phase I Scope

This phase focuses on problem formulation, implementation of uninformed search algorithms, performance evaluation, experimental comparison, and grid visualization.

The project is designed to be extended in the next phase with additional search strategies.