# CSAI 301 - Algorithm and Experiment Contract

## 1. Purpose

This document defines the shared environment, algorithm interfaces, result structure, evaluation metrics, and experiment rules used in the Robot Path Planning project.

The project contains nine standard path-planning algorithms and one adversarial search algorithm (Minimax).

The original Phase 1 implementation must remain preserved in `phase1_archive/`.

## 2. Shared Grid Environment

Location:

`phase2/common/grid.py`

The grid is represented as a two-dimensional Python list.

### Environment Configuration

| Property | Value |
|---|---|
| Grid Size | 40 × 40 |
| Start | (0, 0) |
| Goal | (39, 39) |
| Normal Terrain | 1 |
| Rough Terrain | 3 |
| Obstacle | -1 |
| Obstacle Count | 200 |
| Rough Cell Count | 160 |
| Map Generation Seed | 42 |

### Movement Rules

The robot can move in four directions:

- Up
- Down
- Left
- Right

Diagonal movement is not allowed.

The robot cannot move outside the grid or enter obstacle cells.

The cost of a move is the cost of entering the destination cell. The starting cell has no entry cost.

### Shared Functions

`create_grid(rows=40, cols=40, obstacle_count=200, rough_count=160, seed=42)`

Generates a reproducible grid.

`get_neighbors(grid, state)`

Returns valid neighboring states and their entry costs.

The returned neighbor order is:

1. Up
2. Down
3. Left
4. Right

Each neighbor is represented as:

`((row, col), step_cost)`

## 3. Shared Heuristics

Location:

`phase2/common/heuristics.py`

Available functions:

- `manhattan_distance(state, goal)`
- `euclidean_distance(state, goal)`

Heuristic-based algorithms receive a function using the interface:

`heuristic(state, goal)`

Both Greedy Best-First Search and A* must support both heuristics.

## 4. Algorithm Implementations

### 4.1 Phase 1 - Uninformed Search

The following algorithms remain in the original Phase 1 archive:

1. Breadth-First Search (BFS)
2. Depth-First Search (DFS)
3. Uniform-Cost Search (UCS)
4. Iterative Deepening Search (IDS)

Their original implementation files must not be modified.

### 4.2 Phase 2 - Informed Search

Location:

`phase2/algorithms/informed/`

Algorithms:

- Greedy Best-First Search
- A* Search

Both use the shared heuristic interface and support Manhattan and Euclidean distance.

### 4.3 Phase 2 - Local Search

Location:

`phase2/algorithms/local/`

Algorithms:

- Hill Climbing
- Simulated Annealing
- Genetic Algorithm

The stochastic algorithms must accept a random seed to support reproducible experiments.

They must use the same shared map as the other standard path-planning algorithms.

### 4.4 Adversarial Search - Minimax

Location:

`phase2/algorithms/game/minimax.py`

Minimax is included as the tenth algorithm in the project.

The search models two alternating players:

- MAX: The robot, which attempts to reach the goal.
- MIN: The adversary, which attempts to capture the robot.

The Minimax interface is:

`minimax_search(grid, robot_start, adversary_start, goal, max_depth)`

The search depth counts individual player actions. For example, depth 6 represents six alternating actions, not six complete MAX-MIN rounds.

The result includes the common result structure and additional information in `details`, including:

- `outcome`
- `utility`
- `max_depth`
- `principal_variation`

The principal variation records the selected actions of MAX and MIN.

Minimax is an adversarial extension and must be evaluated using its game outcome, utility, generated states, expanded states, evaluations, and runtime.

A depth-limited result must not be presented as a completed path to the goal.

Path cost and moves are reported as N/A when no completed robot path is available.

Alpha-Beta pruning is not part of the current implementation.

## 5. Shared Result Structure

Location:

`phase2/common/metrics.py`

Phase 2 algorithms use the common result structure with the following keys:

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

Metrics that do not apply must be represented as `None`, not zero.

Algorithm-specific information belongs in `details`.

For Genetic Algorithm, population-related work is represented using evaluations, iterations, and population size. Its population must not be treated as a traditional search frontier.

For Minimax, game-specific information such as utility, outcome, and principal variation belongs in `details`.

## 6. Path Validity Rules

A successful standard path-planning result must satisfy all of the following:

1. The path starts at the configured Start position.
2. The path ends at the configured Goal position.
3. No path position is an obstacle.
4. Every consecutive pair of positions is adjacent in one of the four allowed directions.
5. The reported path cost matches the actual entry costs.

An unsuccessful search must return:

- `success=False`
- `path=None`
- `path_cost=None`
- `moves=None`

An incomplete candidate must not be reported as a successful path.

## 7. Metric Definitions

- **Success:** True only when the goal is reached for standard path-planning algorithms.
- **Path:** Ordered list of grid positions.
- **Path Cost:** Sum of destination-cell entry costs, excluding the starting cell.
- **Moves:** Number of movements in a completed path.
- **Nodes Generated:** Number of generated states, where applicable.
- **Nodes Expanded:** Number of states whose successors were examined.
- **Maximum Frontier Size:** Maximum pending frontier size, where applicable.
- **Running Time:** Algorithm execution time in seconds.
- **Expansion Order:** Ordered list of processed positions, where applicable.
- **Iterations:** Number of algorithm iterations or generations.
- **Evaluations:** Number of objective or fitness evaluations.
- **Population Size:** Genetic Algorithm population size.
- **Seed:** Random seed used for the run.
- **Details:** Additional algorithm-specific information.

Minimax additionally reports its game outcome and utility. These values must not be confused with path cost or success-rate measurements from ordinary path-planning algorithms.

## 8. Path Cost Validation

For a successful standard path:

`path_cost = sum(grid[row][col] for row, col in path[1:])`

The starting cell is excluded from the calculation.

## 9. Experiment Rules

### Shared Map

Generate the map once:

`grid = create_grid(seed=42)`

Reuse the same map for every standard algorithm and every stochastic run.

The map seed and algorithm random seed are separate values.

### Stochastic Seeds

Use at least ten different algorithm seeds.

The current experiment uses:

`seeds = list(range(42, 52))`

Report:

- Total runs
- Successful runs
- Failed runs
- Success rate
- Best successful result
- Average successful result
- Worst successful result

Average path cost for stochastic algorithms is calculated using successful runs only.

### Runtime

Use `time.perf_counter()` for algorithm runtime measurements.

Do not include grid generation, visualization, plotting, or file export in the algorithm runtime.

## 10. Overall Comparison Structure

The project contains:

- Four Phase 1 algorithms.
- Five standard Phase 2 algorithms.
- One Minimax algorithm.

Greedy Best-First Search and A* are each evaluated with two heuristic configurations.

Therefore, the overall comparison contains twelve configurations:

- Four Phase 1 configurations.
- Four informed-search configurations.
- Three stochastic algorithm configurations.
- One Minimax configuration.

Metrics that are not meaningful for a particular algorithm must remain N/A.

Minimax must be included in the comparison, but its adversarial utility and outcome must be interpreted separately from ordinary path-cost measurements.

## 11. Phase 1 Preservation

The original Phase 1 source files and report must remain unchanged in:

`phase1_archive/`

Phase 2 may import and execute the archived Phase 1 algorithms for comparison, but must not rewrite their original implementations.

## 12. Git Collaboration Rules

- Keep `main` as the stable shared branch.
- Implement and test changes on feature branches.
- Pull the latest main before starting new integration work.
- Use Pull Requests before merging into main.
- Review changes before merging.
- Do not modify archived Phase 1 files.
- Keep generated experiment outputs consistent with the code and configuration used to produce them.
