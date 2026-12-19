import csv
import json
from pathlib import Path
from statistics import mean

from phase2.common.grid import (
    create_grid, START, GOAL, OBSTACLE
)

from phase2.algorithms.local.hill_climbing import hill_climbing
from phase2.algorithms.local.simulated_annealing import simulated_annealing
from phase2.algorithms.local.genetic_algorithm import genetic_algorithm


OUTPUT_DIR = Path(__file__).resolve().parents[1] / "results"

MAP_SEED = 42
ALGORITHM_SEEDS = list(range(42, 52))


ALGORITHMS = [
    ("Hill Climbing", hill_climbing),
    ("Simulated Annealing", simulated_annealing),
    ("Genetic Algorithm", genetic_algorithm)
]


def validate_result(grid, result):

    required_keys = [
        "algorithm",
        "success",
        "path",
        "path_cost",
        "moves",
        "nodes_generated",
        "nodes_expanded",
        "max_frontier_size",
        "running_time",
        "expansion_order",
        "iterations",
        "evaluations",
        "population_size",
        "seed",
        "details"
    ]

    for key in required_keys:
        assert key in result, f"Missing key: {key}"

    if not result["success"]:

        assert result["path"] is None
        assert result["path_cost"] is None
        assert result["moves"] is None

        return

    path = result["path"]

    assert path[0] == START
    assert path[-1] == GOAL

    for row, col in path:

        assert 0 <= row < len(grid)
        assert 0 <= col < len(grid[0])
        assert grid[row][col] != OBSTACLE

    for i in range(len(path) - 1):

        r1, c1 = path[i]
        r2, c2 = path[i + 1]

        assert abs(r1 - r2) + abs(c1 - c2) == 1

    actual_cost = sum(
        grid[row][col]
        for row, col in path[1:]
    )

    assert actual_cost == result["path_cost"]
    assert result["moves"] == len(path) - 1


def average_value(results, key):

    values = [
        result[key]
        for result in results
        if result[key] is not None
    ]

    if not values:
        return None

    return round(mean(values), 6)


def run_stochastic_experiments():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Generate the map once and reuse it for every run.
    grid = create_grid(seed=MAP_SEED)

    original_grid = tuple(
        tuple(row) for row in grid
    )

    all_run_rows = []
    summary_rows = []

    print("Map Seed:", MAP_SEED)
    print("Algorithm Seeds:", ALGORITHM_SEEDS)
    print("Grid:", len(grid), "x", len(grid[0]))

    for name, algorithm in ALGORITHMS:

        print("\n" + "=" * 65)
        print("Algorithm:", name)
        print("=" * 65)

        results = []

        for seed in ALGORITHM_SEEDS:

            result = algorithm(
                grid,
                START,
                GOAL,
                seed=seed
            )

            validate_result(grid, result)

            assert tuple(tuple(row) for row in grid) == original_grid

            results.append(result)

            path_text = (
                json.dumps(result["path"])
                if result["success"] else ""
            )

            partial_path = result["details"].get(
                "best_partial_path"
            )

            all_run_rows.append({
                "Algorithm": name,
                "Map Seed": MAP_SEED,
                "Algorithm Seed": seed,
                "Success": result["success"],
                "Path Cost": result["path_cost"],
                "Moves": result["moves"],
                "Nodes Generated": result["nodes_generated"],
                "Nodes Expanded": result["nodes_expanded"],
                "Max Frontier": result["max_frontier_size"],
                "Iterations": result["iterations"],
                "Evaluations": result["evaluations"],
                "Population Size": result["population_size"],
                "Runtime": result["running_time"],
                "Stop Reason": result["details"].get("stop_reason"),
                "Solution Path": path_text,
                "Best Partial Path": (
                    json.dumps(partial_path)
                    if partial_path is not None else ""
                )
            })

            print(
                "Seed:", seed,
                "| Success:", result["success"],
                "| Cost:", result["path_cost"],
                "| Runtime:", round(result["running_time"], 6)
            )

        successful = [
            result for result in results
            if result["success"]
        ]

        costs = [
            result["path_cost"]
            for result in successful
        ]

        moves = [
            result["moves"]
            for result in successful
        ]

        total_runs = len(results)
        success_count = len(successful)

        success_rate = (
            success_count / total_runs * 100
        )

        best_cost = min(costs) if costs else None
        average_cost = round(mean(costs), 2) if costs else None
        worst_cost = max(costs) if costs else None

        average_moves = round(mean(moves), 2) if moves else None

        summary = {
            "Algorithm": name,
            "Map Seed": MAP_SEED,
            "Total Runs": total_runs,
            "Successful Runs": success_count,
            "Failed Runs": total_runs - success_count,
            "Success Rate (%)": round(success_rate, 2),
            "Best Cost": best_cost,
            "Average Cost": average_cost,
            "Worst Cost": worst_cost,
            "Average Moves": average_moves,
            "Average Runtime": average_value(results, "running_time"),
            "Average Iterations": average_value(results, "iterations"),
            "Average Evaluations": average_value(results, "evaluations")
        }

        summary_rows.append(summary)

        print("\nSummary:")
        for key, value in summary.items():
            print(f"{key}: {value}")

    # Save individual runs.
    runs_file = OUTPUT_DIR / "stochastic_runs.csv"

    run_columns = list(all_run_rows[0].keys())

    with open(
        runs_file,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=run_columns
        )

        writer.writeheader()
        writer.writerows(all_run_rows)

    # Save summary.
    summary_file = OUTPUT_DIR / "stochastic_summary.csv"

    summary_columns = list(summary_rows[0].keys())

    with open(
        summary_file,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=summary_columns
        )

        writer.writeheader()
        writer.writerows(summary_rows)

    print("\n" + "=" * 65)
    print("ALL STOCHASTIC EXPERIMENTS COMPLETED")
    print("=" * 65)

    print("Detailed Results:", runs_file)
    print("Summary Results:", summary_file)

    print("\nAll paths and map consistency validated.")

    return summary_rows


if __name__ == "__main__":
    run_stochastic_experiments()
