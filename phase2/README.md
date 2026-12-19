# Phase 2 - Advanced Robot Path Planning

## 1. Overview

Phase 2 extends the original Robot Path Planning project by implementing informed search, local search, and adversarial search algorithms.

The phase also introduces a shared experiment structure, repeated stochastic experiments, performance comparisons, and visualizations.

All standard path-planning algorithms use the same 40 × 40 weighted grid environment established in Phase 1.

## 2. Algorithms

Phase 2 implements six algorithms, including two informed search algorithms, three local search algorithms, and one adversarial search algorithm.

### 2.1 Informed Search

**1. Greedy Best-First Search**

Greedy Best-First Search selects the next state based on its heuristic distance to the goal.

It is evaluated using:
- Manhattan Distance
- Euclidean Distance

**2. A* Search**

A* combines the accumulated path cost and heuristic estimate to select the next state.

It is evaluated using:
- Manhattan Distance
- Euclidean Distance

Both algorithms use the shared heuristic functions in `common/heuristics.py`.

### 2.2 Local Search

**3. Hill Climbing**

Hill Climbing selects a neighboring state that improves the current heuristic value. It may become trapped in local optima or fail to reach the goal.

**4. Simulated Annealing**

Simulated Annealing allows certain non-improving moves according to a temperature-based acceptance mechanism. The temperature decreases during the search.

**5. Genetic Algorithm**

Genetic Algorithm maintains a population of candidate solutions and evolves them through selection, crossover, and mutation.

### 2.3 Adversarial Search

**6. Minimax**

Minimax extends the problem by introducing an adversary.

- The robot is the maximizing player (MAX).
- The adversary is the minimizing player (MIN).
- The two players alternate moves.
- MAX attempts to reach the goal.
- MIN attempts to capture the robot.

Minimax is included as the tenth algorithm in the overall project, alongside the nine standard path-planning algorithms from Phases 1 and 2.

## 3. Shared Environment

All standard path-planning algorithms use the same environment.

| Property | Value |
|---|---|
| Grid Size | 40 × 40 |
| Start Position | (0, 0) |
| Goal Position | (39, 39) |
| Movement | Up, Down, Left, Right |
| Normal Terrain Cost | 1 |
| Rough Terrain Cost | 3 |
| Obstacle Value | -1 |
| Map Generation Seed | 42 |

The robot cannot move diagonally, outside the grid, or into obstacles.

The cost of a move is the cost of entering the destination cell. The starting cell has no entry cost.

The grid is generated once and reused across the standard path-planning experiments.

## 4. Shared Components

The `common/` directory contains reusable components used by the algorithms.

| File | Responsibility |
|---|---|
| `grid.py` | Grid generation, terrain constants, and valid neighbors |
| `heuristics.py` | Manhattan and Euclidean distance functions |
| `metrics.py` | Shared result structure and metric handling |

### Shared Result Structure

Algorithms return a common result dictionary containing:

- `algorithm`
- `success`
- `path`
- `path_cost`
- `moves`
- `nodes_generated`
- `nodes_expanded`
- `max_frontier_size`
- `running_time`
- `expansion_order`
- `iterations`
- `evaluations`
- `population_size`
- `seed`
- `details`

Metrics that do not apply to an algorithm are represented as `None` rather than zero.

## 5. Experiment Configuration

### 5.1 Deterministic and Informed Search

The following algorithms are evaluated on the shared map:

- Breadth-First Search
- Depth-First Search
- Uniform-Cost Search
- Iterative Deepening Search
- Greedy Best-First Search with both heuristics
- A* Search with both heuristics

The four Phase 1 implementations are loaded from `phase1_archive/` without modifying the archived source files.

### 5.2 Stochastic Experiments

Hill Climbing, Simulated Annealing, and Genetic Algorithm are each executed ten times.

Map seed:

`42`

Algorithm seeds:

`42, 43, 44, 45, 46, 47, 48, 49, 50, 51`

The same generated map is reused for every run.

The experiment runner validates successful paths by checking:

1. The path begins at the Start position.
2. The path ends at the Goal position.
3. No path position is an obstacle.
4. Every pair of consecutive positions is four-directionally adjacent.
5. The calculated path cost matches the reported path cost.

The stochastic summary reports:
- Total runs
- Successful runs
- Failed runs
- Success rate
- Best successful cost
- Average successful cost
- Worst successful cost
- Average moves
- Average runtime
- Applicable iterations and evaluations

### 5.3 Minimax Experiment

The recorded Minimax experiment uses:

| Setting | Value |
|---|---|
| Robot Start | (0, 0) |
| Adversary Start | (39, 0) |
| Goal | (39, 39) |
| Maximum Search Depth | 6 |
| Map Seed | 42 |

Recorded results:

| Metric | Result |
|---|---:|
| Outcome | depth_limit |
| Success | False |
| Utility | -679 |
| Nodes Generated | 51 |
| Nodes Expanded | 23 |
| Evaluations | 28 |
| Runtime | Approximately 0.00008 seconds |
| Principal Variation Actions | 6 |
| Path Cost | N/A |
| Moves | N/A |

The search reached the depth limit before a terminal win or capture state was reached.

The principal variation records the selected actions of MAX and MIN in alternating order.

Because Minimax solves an adversarial decision problem, its utility and search metrics are interpreted separately from ordinary shortest-path metrics.

## 6. Experimental Results

The recorded stochastic results are:

| Algorithm | Runs | Success Rate | Best Cost | Average Cost | Worst Cost |
|---|---:|---:|---:|---:|---:|
| Hill Climbing | 10 | 10% | 90 | 90 | 90 |
| Simulated Annealing | 10 | 90% | 94 | 119.78 | 144 |
| Genetic Algorithm | 10 | 100% | 84 | 90 | 98 |

Average path cost is calculated using successful runs only.

These results describe the recorded map and algorithm seeds. Runtime and stochastic outcomes may vary in other executions.

## 7. Project Directories

### Algorithms

`algorithms/` contains the Phase 2 algorithm implementations.

- `algorithms/informed/`: Greedy Best-First Search and A*.
- `algorithms/local/`: Hill Climbing, Simulated Annealing, and Genetic Algorithm.
- `algorithms/game/`: Minimax.

### Experiments

The `experiments/` directory contains:

| File | Responsibility |
|---|---|
| `run_stochastic.py` | Executes repeated stochastic experiments |
| `run_comparison.py` | Compares Phase 1 and Phase 2 standard algorithms |
| `run_minimax.py` | Runs Minimax and adds its result to the comparison summary |

### Visualization

The `visualization/` directory contains:

| File | Responsibility |
|---|---|
| `draw_grid.py` | Draws the shared grid, explored states, and successful paths |
| `draw_minimax.py` | Visualizes the Minimax principal variation |
| `plot_results.py` | Generates comparison and statistical plots |

## 8. Generated Results

All experiment outputs are stored in `results/`.

| File | Description |
|---|---|
| `comparison_summary.csv` | Combined algorithm comparison |
| `comparison_paths.json` | Successful path records |
| `stochastic_runs.csv` | Detailed results for stochastic runs |
| `stochastic_summary.csv` | Summary statistics for stochastic algorithms |
| `minimax_result.json` | Minimax experiment configuration and result |
| `visualizations/` | Generated PNG images and charts |

### Visualization Outputs

The visualization directory includes:

- Individual successful path images.
- `path_cost_comparison.png`
- `success_rate.png`
- `runtime_comparison.png`
- `search_effort.png`
- `evaluation_comparison.png`
- `stochastic_cost_distribution.png`
- `minimax_principal_variation.png`

The Minimax image displays the robot's and adversary's positions and the order of their selected actions.

## 9. How to Run

Run all Phase 2 experiments from the repository root.

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Execute the Complete Workflow

```bash
python -m phase2.main
```

The main program performs the following stages:

1. Runs stochastic experiments.
2. Runs the standard algorithm comparison.
3. Executes Minimax.
4. Generates successful path visualizations.
5. Generates the Minimax principal variation visualization.
6. Generates comparison plots.

The generated CSV, JSON, and PNG files are saved in `phase2/results/`.

## 10. Testing

Run the available unit tests:

```bash
python -m unittest discover -s tests -v
```

Check Python compilation:

```bash
python -m compileall -q phase2 tests
```

The current test suite includes four Minimax tests:

- Immediate robot win.
- Avoiding immediate capture.
- Forced capture.
- Robot already at the goal.

## 11. Reproducibility

The map-generation seed is fixed at 42.

Stochastic algorithms use separate algorithm seeds from 42 to 51.

The same map is used throughout the standard comparison experiments. Runtime measurements may vary depending on the computer and system workload.

## 12. Related Documentation

The following project documents provide additional information:

- `docs/algorithm_contract.md`: Shared algorithm interfaces, metrics, and implementation rules.
- `docs/phase2_plan.md`: Phase 2 development plan and collaboration structure.
- `../README.md`: Overall project description and comparison summary.

The original Phase 1 implementation and report remain preserved in `phase1_archive/`.

## 13. Final Report

The complete Phase 2 report, including algorithm explanations, experimental results, visualizations, and analysis, is available here:

- [Download Phase 2 Final Report (PDF)](report/CSAI301_Robot_Path_Planning_Phase2_Final_Report.pdf)
