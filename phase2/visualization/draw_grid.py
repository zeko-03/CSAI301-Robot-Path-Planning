import json
import re
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

from phase2.common.grid import (
    create_grid,
    NORMAL,
    ROUGH,
    OBSTACLE,
    START,
    GOAL
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = PROJECT_ROOT / "phase2" / "results"
FIGURES_DIR = RESULTS_DIR / "visualizations"


def draw_grid(
    grid,
    result,
    title,
    file_name,
    start=START,
    goal=GOAL
):
    """Draw terrain, explored states, and a solution path."""

    rows = len(grid)
    cols = len(grid[0])

    image = []

    for row in grid:

        image_row = []

        for cell in row:

            if cell == NORMAL:
                image_row.append(0)

            elif cell == ROUGH:
                image_row.append(1)

            else:
                image_row.append(2)

        image.append(image_row)

    colors = [
        "#F3F3F3",
        "#D6A34A",
        "#444444"
    ]

    cmap = ListedColormap(colors)

    norm = BoundaryNorm(
        [-0.5, 0.5, 1.5, 2.5],
        cmap.N
    )

    fig, ax = plt.subplots(figsize=(11, 9))

    ax.imshow(
        image,
        cmap=cmap,
        norm=norm,
        origin="upper"
    )

    expanded_states = list(
        dict.fromkeys(result.get("expansion_order") or [])
    )

    if expanded_states:

        expanded_rows = [
            state[0] for state in expanded_states
        ]

        expanded_cols = [
            state[1] for state in expanded_states
        ]

        ax.scatter(
            expanded_cols,
            expanded_rows,
            color="#6495ED",
            marker="s",
            s=28,
            alpha=0.4
        )

    path = result.get("path")

    if path:

        path_rows = [state[0] for state in path]
        path_cols = [state[1] for state in path]

        ax.plot(
            path_cols,
            path_rows,
            color="#168B55",
            linewidth=2.5,
            marker="o",
            markersize=2.5
        )

    ax.scatter(
        start[1],
        start[0],
        color="blue",
        marker="s",
        s=110,
        zorder=5
    )

    ax.scatter(
        goal[1],
        goal[0],
        color="red",
        marker="*",
        s=180,
        zorder=5
    )

    ax.set_xticks(range(0, cols, 5))
    ax.set_yticks(range(0, rows, 5))

    ax.set_xticks(
        [i - 0.5 for i in range(cols + 1)],
        minor=True
    )

    ax.set_yticks(
        [i - 0.5 for i in range(rows + 1)],
        minor=True
    )

    ax.grid(
        which="minor",
        color="gray",
        linewidth=0.3
    )

    ax.tick_params(
        which="minor",
        bottom=False,
        left=False
    )

    ax.set_xlabel("Column")
    ax.set_ylabel("Row")
    ax.set_title(title)

    legend_items = [
        Patch(facecolor="#F3F3F3", label="Normal"),
        Patch(facecolor="#D6A34A", label="Rough Terrain"),
        Patch(facecolor="#444444", label="Obstacle"),
        Patch(facecolor="#6495ED", label="Expanded"),
        Line2D(
            [0], [0],
            color="#168B55",
            linewidth=2.5,
            label="Solution Path"
        ),
        Line2D(
            [0], [0],
            marker="s",
            color="blue",
            linestyle="None",
            label="Start"
        ),
        Line2D(
            [0], [0],
            marker="*",
            color="red",
            linestyle="None",
            markersize=10,
            label="Goal"
        )
    ]

    ax.legend(
        handles=legend_items,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.07),
        ncol=4
    )

    ax.set_aspect("equal")

    plt.tight_layout()

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    output_path = FIGURES_DIR / file_name

    plt.savefig(
        output_path,
        dpi=200,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("Saved:", output_path)

    return output_path


def draw_all_paths():

    paths_file = RESULTS_DIR / "comparison_paths.json"

    if not paths_file.exists():
        raise FileNotFoundError(
            "comparison_paths.json not found. "
            "Run the comparison experiment first."
        )

    with open(paths_file, "r", encoding="utf-8") as file:
        path_records = json.load(file)

    grid = create_grid(seed=42)

    saved_count = 0

    for record in path_records:

        if not record.get("success") or not record.get("path"):
            continue

        algorithm = record["algorithm"]
        variant = record["variant"]

        safe_name = re.sub(
            r"[^a-z0-9]+",
            "_",
            (algorithm + "_" + variant).lower()
        ).strip("_")

        file_name = safe_name + ".png"

        title = (
            f"{algorithm} - {variant}\n"
            f"Path Cost: {record['path_cost']}"
        )

        draw_grid(
            grid,
            record,
            title,
            file_name
        )

        saved_count += 1

    print("\nTotal path visualizations saved:", saved_count)

    return saved_count


if __name__ == "__main__":
    draw_all_paths()
