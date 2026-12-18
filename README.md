# CSAI301 - Robot Path Planning

**Team:** Maze Runners

A grid-based Robot Path Planning project for the CSAI301 Artificial Intelligence course.

## Problem Description

The robot navigates a weighted grid from Start (0, 0) to Goal (39, 39).

The shared environment uses:
- Grid size: 40 x 40
- Movement: Up, Down, Left, Right
- Normal terrain entry cost: 1
- Rough terrain entry cost: 3
- Obstacles: blocked cells
- Random seed: 42

Phase 1 and Phase 2 use the same baseline environment for fair comparison.

## Phase 1 - Uninformed Search

The original Phase 1 submission is preserved in `phase1_archive/`.

Algorithms:
1. Breadth-First Search (BFS)
2. Depth-First Search (DFS)
3. Uniform-Cost Search (UCS)
4. Iterative Deepening Search (IDS)

## Phase 2 - Advanced Search

### Informed Search
- Greedy Best-First Search
- A*

Both algorithms will be evaluated using:
- Manhattan Distance
- Euclidean Distance

### Local Search
- Hill Climbing
- Simulated Annealing
- Genetic Algorithm

Stochastic algorithms will be evaluated over at least 10 runs using different seeds. Best, average, and worst results will be reported.

## Minimax Bonus

Minimax will be implemented as a separate adversarial extension of the Robot Path Planning problem.

The robot acts as MAX, while an adversary acts as MIN.

Minimax is a bonus extension and is not counted among the nine core algorithms.

## Final Comparison

The final comparison includes all nine core algorithms:
- Four Phase 1 algorithms
- Five Phase 2 algorithms

The comparison will report appropriate metrics, such as:
- Path cost
- Number of moves
- Generated and expanded states, where applicable
- Runtime
- Success rate
- Best, average, and worst results for stochastic algorithms

Metrics that do not apply to an algorithm will be reported as N/A rather than zero.

## Project Structure

- `phase1_archive/`: Original Phase 1 submission.
- `phase2/`: Phase 2 algorithms and experiments.
- `docs/`: Project planning and documentation.
- `tests/`: Project tests.

## Installation

Install the dependencies using:

`pip install -r requirements.txt`

## Running Phase 1

From the repository root:

`python phase1_archive/main.py`

## Running Phase 2

From the repository root:

`python -m phase2.main`

Phase 2 is currently under development.

## Project Status

Phase 1: Archived.

Phase 2: In development.
