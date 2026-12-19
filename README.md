# CSAI 301 - Robot Path Planning

**Team:** Maze Runners
**Course:** CSAI 301 - Artificial Intelligence

## 1. Project Overview

This project investigates different Artificial Intelligence search algorithms for solving the Robot Path Planning problem in a weighted grid environment.

The robot must navigate from a fixed starting position to a goal while avoiding obstacles and minimizing the total movement cost.

The project is divided into two phases:

- **Phase 1:** Uninformed Search Algorithms.
- **Phase 2:** Informed Search, Local Search, and Adversarial Search.

The original Phase 1 implementation is preserved in the `phase1_archive/` directory.

## 2. Problem Environment

All standard path-planning algorithms operate on the same reproducible grid environment.

| Property | Value |
|---|---|
| Grid Size | 40 × 40 |
| Total Cells | 1,600 |
| Start Position | (0, 0) |
| Goal Position | (39, 39) |
| Movement | Up, Down, Left, Right |
| Normal Terrain Cost | 1 |
| Rough Terrain Cost | 3 |
| Obstacles | -1 (Blocked) |
| Map Generation Seed | 42 |

### Movement Rules

The robot can move in four directions:

- Up
- Down
- Left
- Right

Diagonal movement is not allowed.

The robot cannot move outside the grid or enter obstacle cells.

Movement cost is calculated when entering a destination cell. The starting cell has no entry cost.

## 3. Search Algorithms

The project implements ten algorithms across the two phases.

### 3.1 Uninformed Search - Phase 1

1. Breadth-First Search (BFS)
2. Depth-First Search (DFS)
3. Uniform-Cost Search (UCS)
4. Iterative Deepening Search (IDS)

### 3.2 Informed Search - Phase 2

5. Greedy Best-First Search
6. A* Search

Both algorithms are evaluated using two heuristic functions:

- Manhattan Distance
- Euclidean Distance

### 3.3 Local Search - Phase 2

7. Hill Climbing
8. Simulated Annealing
9. Genetic Algorithm

Each stochastic algorithm is evaluated over ten runs using different algorithm seeds.

### 3.4 Adversarial Search - Minimax

10. Minimax

Minimax extends the path-planning problem by introducing an adversary.

- The robot acts as the maximizing player (MAX).
- The adversary acts as the minimizing player (MIN).
- Both players alternate their moves.
- The robot attempts to reach the goal while avoiding capture by the adversary.

The recorded experiment uses:

| Setting | Value |
|---|---|
| Robot Start | (0, 0) |
| Adversary Start | (39, 0) |
| Goal | (39, 39) |
| Maximum Search Depth | 6 |
| Map Seed | 42 |

Minimax is included as the tenth algorithm in the project comparison. Since it solves an adversarial decision problem, its utility and search metrics are considered separately from ordinary path-cost measurements.

## 4. Experimental Methodology

### 4.1 Shared Environment

All standard path-planning algorithms use the same grid generated with map seed 42.

The grid is generated once and reused across the experiments to ensure a consistent environment.

### 4.2 Stochastic Experiments

Hill Climbing, Simulated Annealing, and Genetic Algorithm are evaluated over ten algorithm seeds:

`42, 43, 44, 45, 46, 47, 48, 49, 50, 51`

The experiments report:

- Success rate.
- Best successful path cost.
- Average successful path cost.
- Worst successful path cost.
- Average number of moves.
- Runtime.
- Applicable algorithm-specific metrics.

### 4.3 Evaluation Metrics

The project uses the following metrics:

- **Success:** Whether the algorithm reaches the goal.
- **Path Cost:** Sum of destination-cell entry costs, excluding the starting cell.
- **Moves:** Number of movements in a successful path.
- **Nodes Generated:** Number of generated states, where applicable.
- **Nodes Expanded:** Number of states whose successors were examined.
- **Maximum Frontier Size:** Maximum number of pending states, where applicable.
- **Evaluations:** Number of objective or fitness evaluations.
- **Iterations:** Number of algorithm iterations or generations.
- **Runtime:** Execution time in seconds.

Metrics that do not apply to an algorithm are reported as N/A rather than zero.

## 5. Experimental Results

The following results were recorded using map seed 42.

### 5.1 Uninformed and Informed Search

| Algorithm | Configuration | Success Rate | Path Cost |
|---|---|---:|---:|
| BFS | Default | 100% | 92 |
| DFS | Default | 100% | 628 |
| UCS | Default | 100% | 78 |
| IDS | Default | 100% | 92 |
| Greedy Best-First Search | Manhattan | 100% | 114 |
| A* Search | Manhattan | 100% | 78 |
| Greedy Best-First Search | Euclidean | 100% | 84 |
| A* Search | Euclidean | 100% | 78 |

### 5.2 Stochastic Search

Each algorithm was executed ten times.

| Algorithm | Runs | Success Rate | Best Cost | Average Cost | Worst Cost |
|---|---:|---:|---:|---:|---:|
| Hill Climbing | 10 | 10% | 90 | 90 | 90 |
| Simulated Annealing | 10 | 90% | 94 | 119.78 | 144 |
| Genetic Algorithm | 10 | 100% | 84 | 90 | 98 |

Average path costs are calculated using successful runs only.

### 5.3 Minimax

The recorded Minimax experiment produced the following results:

| Metric | Result |
|---|---:|
| Number of Runs | 1 |
| Maximum Depth | 6 |
| Outcome | depth_limit |
| Success | False |
| Utility | -679 |
| Nodes Generated | 51 |
| Nodes Expanded | 23 |
| Evaluations | 28 |
| Path Cost | N/A |
| Moves | N/A |

The search reached the configured depth limit before the game reached a terminal win or capture state.

Therefore, no completed robot path was produced during this experiment.

The principal variation contains six alternating actions between the robot and the adversary.

### 5.4 Experimental Observations

- UCS and both A* configurations achieved the lowest recorded path cost of 78.
- Greedy Best-First Search produced different results depending on the selected heuristic.
- Hill Climbing achieved a 10% success rate in the recorded runs.
- Simulated Annealing achieved a 90% success rate.
- Genetic Algorithm achieved a 100% success rate in the recorded runs.
- Minimax evaluated an adversarial search tree and produced a six-action principal variation before reaching its depth limit.

These observations describe the recorded experiments and do not guarantee identical results on every machine or seed.

## 6. Project Structure

```text
CSAI301-Robot-Path-Planning/
│
├── phase1_archive/
│   ├── algorithms/
│   ├── report/
│   ├── results/
│   ├── visualization/
│   ├── grid.py
│   ├── experiments.py
│   ├── main.py
│   └── README.md
│
├── phase2/
│   ├── algorithms/
│   │   ├── informed/
│   │   ├── local/
│   │   └── game/
│   │
│   ├── common/
│   ├── experiments/
│   │   ├── run_stochastic.py
│   │   ├── run_comparison.py
│   │   └── run_minimax.py
│   │
│   ├── visualization/
│   │   ├── draw_grid.py
│   │   ├── draw_minimax.py
│   │   └── plot_results.py
│   │
│   ├── results/
│   │   ├── comparison_summary.csv
│   │   ├── comparison_paths.json
│   │   ├── stochastic_runs.csv
│   │   ├── stochastic_summary.csv
│   │   ├── minimax_result.json
│   │   └── visualizations/
│   │
│   ├── main.py
│   └── README.md
│
├── docs/
│   ├── algorithm_contract.md
│   └── phase2_plan.md
│
├── tests/
├── requirements.txt
└── README.md
```

## 7. Installation

### Requirements

- Python 3
- Matplotlib

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## 8. How to Run

Run the complete Phase 2 workflow from the repository root:

```bash
python -m phase2.main
```

The main program executes the following stages:

1. Run the stochastic experiments.
2. Run the standard algorithm comparison.
3. Run the Minimax experiment.
4. Generate successful algorithm path visualizations.
5. Generate the Minimax principal variation visualization.
6. Generate the comparison plots.

## 9. Running Tests

Run the unit tests:

```bash
python -m unittest discover -s tests -v
```

Check Python compilation:

```bash
python -m compileall -q phase2 tests
```

## 10. Generated Results

The `phase2/results/` directory contains the generated experiment data.

| File | Description |
|---|---|
| `comparison_summary.csv` | Overall algorithm comparison |
| `comparison_paths.json` | Successful path records |
| `stochastic_runs.csv` | Detailed stochastic experiment results |
| `stochastic_summary.csv` | Stochastic experiment summaries |
| `minimax_result.json` | Minimax result and principal variation |
| `visualizations/` | Generated visualization images |

### Visualization Outputs

The visualization directory includes:

- Individual path visualizations for successful algorithms.
- `path_cost_comparison.png`
- `success_rate.png`
- `runtime_comparison.png`
- `search_effort.png`
- `evaluation_comparison.png`
- `stochastic_cost_distribution.png`
- `minimax_principal_variation.png`

The Minimax visualization shows the robot and adversary positions and their selected actions during the principal variation.

## 11. Reproducibility

The map-generation seed is fixed at 42 to ensure that all standard algorithms use the same environment.

Stochastic algorithms use separate algorithm seeds from 42 to 51.

Runtime values may vary between machines and executions depending on the system workload.

## 12. Project Status

- **Phase 1:** Completed and preserved in the archive.
- **Phase 2:** Implemented and experimentally evaluated.
- **Minimax:** Included as the tenth algorithm.
- **Experiments:** Completed for the recorded configuration.
- **Visualizations:** Generated for the algorithm paths and comparison results.

## 13. Final Report

The complete Phase 2 report, including algorithm explanations, experimental results, visualizations, and analysis, is available here:

- [Download Phase 2 Final Report (PDF)](phase2/report/CSAI301_Robot_Path_Planning_Phase2_Final_Report.pdf)
