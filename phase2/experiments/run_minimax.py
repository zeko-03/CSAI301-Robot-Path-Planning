"""Run Minimax on the shared map and add it to the comparison results."""

import csv
import json
from pathlib import Path

from phase2.algorithms.game.minimax import minimax_search
from phase2.common.grid import create_grid, START, GOAL


MAP_SEED = 42
ROBOT_START = START
ADVERSARY_START = (39, 0)
MAX_DEPTH = 6

RESULTS_DIR = Path(__file__).resolve().parents[1] / "results"
SUMMARY_FILE = RESULTS_DIR / "comparison_summary.csv"
RESULT_FILE = RESULTS_DIR / "minimax_result.json"


def add_minimax_to_summary(result):
    """Add or update the Minimax row without removing other algorithms."""

    if not SUMMARY_FILE.exists():
        raise FileNotFoundError(
            "comparison_summary.csv was not found. "
            "Run run_comparison.py before running Minimax."
        )

    with SUMMARY_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or "Algorithm" not in reader.fieldnames:
            raise ValueError(
                "comparison_summary.csv must contain an 'Algorithm' column."
            )

        fieldnames = list(reader.fieldnames)
        rows = list(reader)

    # Additional information specific to Minimax.
    extra_columns = [
        "Outcome",
        "Utility",
        "Max Depth",
        "Robot Start",
        "Adversary Start",
        "Goal",
        "Map Seed",
        "Notes",
    ]

    for column in extra_columns:
        if column not in fieldnames:
            fieldnames.append(column)

    # Remove an older Minimax row to avoid duplicates.
    rows = [
        row for row in rows
        if row.get("Algorithm", "").strip().lower() != "minimax"
    ]

    details = result.get("details", {})
    path_cost = result.get("path_cost")
    moves = result.get("moves")

    minimax_row = {column: "" for column in fieldnames}

    minimax_row.update({
        "Algorithm": "Minimax",
        "Variant": f"Adversarial Search (Depth={MAX_DEPTH})",
        "Source Runs": 1,
        "Success Rate (%)": 100.0 if result.get("success") else 0.0,
        "Best Cost": path_cost if path_cost is not None else "",
        "Average Cost": path_cost if path_cost is not None else "",
        "Worst Cost": path_cost if path_cost is not None else "",
        "Average Moves": moves if moves is not None else "",
        "Average Nodes Generated": result.get("nodes_generated", ""),
        "Average Nodes Expanded": result.get("nodes_expanded", ""),
        "Average Max Frontier": "",
        "Average Evaluations": result.get("evaluations", ""),
        "Average Iterations": (
            result.get("iterations")
            if result.get("iterations") is not None else ""
        ),
        "Average Population Size": "",
        "Average Runtime (s)": result.get("running_time", ""),
        "Outcome": details.get("outcome", ""),
        "Utility": details.get("utility", ""),
        "Max Depth": MAX_DEPTH,
        "Robot Start": str(ROBOT_START),
        "Adversary Start": str(ADVERSARY_START),
        "Goal": str(GOAL),
        "Map Seed": MAP_SEED,
        "Notes": "Path cost and moves are N/A unless the robot reaches the goal.",
    })

    rows.append(minimax_row)

    with SUMMARY_FILE.open("w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def run_minimax_experiment():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    grid = create_grid(seed=MAP_SEED)

    result = minimax_search(
        grid=grid,
        robot_start=ROBOT_START,
        adversary_start=ADVERSARY_START,
        goal=GOAL,
        max_depth=MAX_DEPTH,
    )

    record = {
        "experiment": {
            "map_seed": MAP_SEED,
            "robot_start": ROBOT_START,
            "adversary_start": ADVERSARY_START,
            "goal": GOAL,
            "max_depth": MAX_DEPTH,
        },
        "result": result,
    }

    with RESULT_FILE.open("w", encoding="utf-8") as file:
        json.dump(record, file, indent=4)

    add_minimax_to_summary(result)

    details = result.get("details", {})

    print("\nMinimax experiment completed.")
    print("-----------------------------")
    print("Algorithm:", result["algorithm"])
    print("Outcome:", details.get("outcome"))
    print("Success:", result["success"])
    print("Utility:", details.get("utility"))
    print("Path cost:", result.get("path_cost"))
    print("Moves:", result.get("moves"))
    print("Nodes generated:", result["nodes_generated"])
    print("Nodes expanded:", result["nodes_expanded"])
    print("Evaluations:", result["evaluations"])
    print("Running time:", round(result["running_time"], 6), "seconds")
    print(
        "Principal variation actions:",
        len(details.get("principal_variation", []))
    )
    print("\nUpdated:", SUMMARY_FILE)
    print("Saved:", RESULT_FILE)

    return result


if __name__ == "__main__":
    run_minimax_experiment()
