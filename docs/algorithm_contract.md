# Phase 2 - Algorithm Contract

## 1. Shared Grid

The grid is a 2D Python list, not a Grid class.

Location:
phase2/common/grid.py

Environment:
- Grid size: 40 x 40
- Start: (0, 0)
- Goal: (39, 39)
- Movement: Up, Down, Left, Right
- Normal terrain cost: 1
- Rough terrain cost: 3
- Obstacles: -1
- Map generation seed: 42

Use the existing functions:

create_grid(rows=40, cols=40, obstacle_count=200,
            rough_count=160, seed=42)

get_neighbors(grid, state)

get_neighbors returns pairs:
((row, col), step_cost)

Neighbors follow Up, Down, Left, Right order.
The step cost is the cost of entering the destination cell.
Start has no entry cost.

## 2. Shared Heuristics

Location:
phase2/common/heuristics.py

Functions:

manhattan_distance(state, goal)
euclidean_distance(state, goal)

Heuristic-based algorithms receive a function with this interface:

heuristic(state, goal)

## 3. Informed Search - Zeyad

File: phase2/algorithms/informed/greedy_best_first.py

def greedy_best_first_search(grid, start, goal, heuristic):
    pass

File: phase2/algorithms/informed/astar.py

def a_star_search(grid, start, goal, heuristic):
    pass

Both algorithms must support Manhattan and Euclidean heuristics.

## 4. Local Search - Sara

File: phase2/algorithms/local/hill_climbing.py

def hill_climbing(
    grid,
    start,
    goal,
    heuristic=manhattan_distance,
    max_iterations=1000,
    seed=None
):
    pass

File: phase2/algorithms/local/simulated_annealing.py

def simulated_annealing(
    grid,
    start,
    goal,
    heuristic=manhattan_distance,
    initial_temperature=100.0,
    cooling_rate=0.995,
    minimum_temperature=0.01,
    max_iterations=10000,
    seed=None
):
    pass

File: phase2/algorithms/local/genetic_algorithm.py

def genetic_algorithm(
    grid,
    start,
    goal,
    heuristic=manhattan_distance,
    population_size=50,
    generations=200,
    mutation_rate=0.05,
    crossover_rate=0.8,
    max_path_length=160,
    seed=None
):
    pass

## 5. Local Search Rules

1. All algorithms solve the same Robot Path Planning problem.
2. A successful result must contain a valid path from Start to Goal.
3. Paths must not cross obstacles.
4. Consecutive positions must be four-directionally adjacent.
5. Path cost is the sum of destination-cell entry costs.
6. Randomized algorithms must use a local random generator initialized with the supplied seed.
7. Unsuccessful searches return path=None and success=False.
8. Do not report an incomplete candidate as a successful path.

## 6. Shared Result Structure

Location:
phase2/common/metrics.py

Use:

make_result(...)

Every Phase 2 algorithm returns a dictionary with these keys:

- algorithm
- success
- path
- path_cost
- moves
- nodes_generated
- nodes_expanded
- max_frontier_size
- running_time
- expansion_order
- iterations
- evaluations
- population_size
- seed
- details

Metrics that do not apply must be None, not zero.

For Genetic Algorithm, use evaluations, iterations, and population_size.
Do not treat its population as a traditional search frontier.

## 7. Metric Definitions

- success: True only when the Goal is reached.
- path: ordered list of grid positions.
- path_cost: total entry cost excluding Start.
- moves: len(path) - 1.
- nodes_generated: generated states when meaningful.
- nodes_expanded: states whose successors were examined.
- max_frontier_size: maximum pending frontier size when applicable.
- running_time: execution time in seconds.
- expansion_order: ordered processed positions.
- iterations: algorithm iterations or generations.
- evaluations: number of objective or fitness evaluations.
- population_size: Genetic Algorithm population size.
- seed: random seed for the run.
- details: algorithm-specific information.

## 8. Path Cost Validation

For each successful path:

path_cost = sum(
    grid[row][col]
    for row, col in path[1:]
)

## 9. Experiment Seeds

Generate the map only once:

grid = create_grid(seed=42)

Reuse this exact grid for every algorithm and every run.

Map seed and algorithm random seed are different.

Use at least ten different seeds for stochastic experiments, for example:

seeds = list(range(42, 52))

Report:
- Best result
- Average result
- Worst result
- Success rate

## 10. Runtime

Use time.perf_counter().

Do not include grid generation, plotting, or file export in algorithm runtime.

## 11. Phase 1

Keep all original files in phase1_archive unchanged.

Do not rewrite Phase 1 algorithms to use the Phase 2 result helper.

## 12. Minimax Bonus

Minimax is a separate adversarial extension.
It is not counted among the nine core algorithms.

Alpha-Beta is not included.

## 13. Git Collaboration

- Sara: feature/local-search
- Zeyad: feature/informed-search
- Do not modify shared files independently.
- Test changes before pushing.
- Use Pull Requests before merging into main.
- Do not modify phase1_archive.
