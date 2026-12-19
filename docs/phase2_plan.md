# Phase 2 - Development and Experiment Plan

## 1. Phase Objective

Phase 2 extends the original Robot Path Planning project with additional search strategies and a structured experimental comparison.

The phase includes:

- Informed Search
- Local Search
- Adversarial Search
- Shared experiment integration
- Performance analysis
- Result visualization
- Documentation and final reporting

The same baseline grid is used for all standard path-planning algorithms.

## 2. Algorithm Scope

### 2.1 Informed Search

- Greedy Best-First Search
- A*

Heuristics:

- Manhattan Distance
- Euclidean Distance

### 2.2 Local Search

- Hill Climbing
- Simulated Annealing
- Genetic Algorithm

### 2.3 Adversarial Search

- Minimax

Minimax is included as the tenth algorithm in the overall project.

Alpha-Beta pruning is not included.

## 3. Shared Environment

| Property | Value |
|---|---|
| Grid Size | 40 × 40 |
| Start | (0, 0) |
| Goal | (39, 39) |
| Normal Terrain Cost | 1 |
| Rough Terrain Cost | 3 |
| Obstacle Value | -1 |
| Map Seed | 42 |

The map is generated once and reused for all standard path-planning experiments.

Stochastic algorithms use algorithm seeds from 42 to 51.

## 4. Implementation Structure

### Common Components

- `phase2/common/grid.py`
- `phase2/common/heuristics.py`
- `phase2/common/metrics.py`

### Algorithms

- `phase2/algorithms/informed/`
- `phase2/algorithms/local/`
- `phase2/algorithms/game/`

### Experiments

- `phase2/experiments/run_stochastic.py`
- `phase2/experiments/run_comparison.py`
- `phase2/experiments/run_minimax.py`

### Visualization

- `phase2/visualization/draw_grid.py`
- `phase2/visualization/draw_minimax.py`
- `phase2/visualization/plot_results.py`

## 5. Experimental Plan

### Standard Algorithm Comparison

Compare the four Phase 1 algorithms with the five standard Phase 2 algorithms.

Evaluate Greedy Best-First Search and A* using both Manhattan and Euclidean heuristics.

### Stochastic Experiments

Run ten experiments for each of:

- Hill Climbing
- Simulated Annealing
- Genetic Algorithm

Use algorithm seeds 42 through 51 on the same map.

Report success rate, best cost, average cost, worst cost, average moves, runtime, and applicable algorithm-specific metrics.

### Minimax Experiment

Run Minimax using a robot and an adversary on the shared map.

Record:

- Robot start
- Adversary start
- Goal
- Maximum search depth
- Outcome
- Utility
- Nodes generated
- Nodes expanded
- Evaluations
- Runtime
- Principal variation

Minimax results are included in the overall comparison while keeping adversarial metrics distinct from ordinary path-planning metrics.

## 6. Validation

Before finalizing the project:

1. Compile the Phase 2 source files.
2. Run the available unit tests.
3. Validate successful paths.
4. Confirm that every standard algorithm uses the same map.
5. Confirm stochastic experiment outputs.
6. Verify Minimax result and principal variation.
7. Regenerate comparison tables and visualizations.
8. Review generated files and Git changes.

## 7. Development Collaboration Record

The initial implementation plan assigned:

- **Sara:** Hill Climbing, Simulated Annealing, Genetic Algorithm, and testing/documentation of the assigned local-search algorithms.
- **Zeyad:** Greedy Best-First Search, A*, Manhattan and Euclidean heuristics, Minimax, shared experiment integration, and final comparison integration.

Both contributors were expected to review and test the integrated implementation.

This section records the initial technical implementation allocation. It is not a complete final team contribution statement.

The final report will include a separate, agreed responsibility plan for the report and presentation, with balanced responsibilities across the project team. It will distinguish planned report/presentation responsibilities from historical implementation work.

## 8. Git Workflow

- `main`: Stable shared version.
- Feature branches: Isolated algorithm or integration work.
- Pull Requests: Required before merging changes into main.

Development rules:

1. Preserve the original Phase 1 archive.
2. Keep the shared grid configuration consistent.
3. Use reproducible random seeds.
4. Test changes before merging.
5. Review generated results after code changes.
6. Avoid committing temporary files and backups.

## 9. Current Project Status

The current Phase 2 implementation includes:

- Informed search algorithms.
- Local search algorithms.
- Minimax adversarial search.
- Stochastic experiment runner.
- Standard comparison runner.
- Minimax experiment runner.
- Unified main execution workflow.
- Individual path visualizations.
- Minimax principal variation visualization.
- Comparison charts.

The complete workflow is executed using:

`python -m phase2.main`

The available unit tests are executed using:

`python -m unittest discover -s tests -v`

The current recorded test suite contains four Minimax unit tests.

The final README, report, team responsibility page, and integration review are part of the remaining project documentation and delivery work.

## 10. Final Deliverables

The Phase 2 delivery is expected to include:

1. Implemented algorithms and shared components.
2. Reproducible experiment scripts.
3. Comparison CSV and JSON results.
4. Generated visualization images.
5. Updated root README.
6. Updated Phase 2 README.
7. Updated algorithm contract and development plan.
8. Final project report.
9. Team responsibility and contribution page.
10. Tested and reviewed GitHub integration.
