import os
import matplotlib.pyplot as plt

from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Patch
from matplotlib.lines import Line2D

from grid import (
    NORMAL,
    ROUGH,
    OBSTACLE,
    START,
    GOAL,
    create_grid
)

from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.ucs import ucs
from algorithms.ids import ids


def draw_grid(grid, result, title, file_name):
    """Visualize terrain, expanded cells, solution path, start, and goal."""
    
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
        dict.fromkeys(result["expansion_order"])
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

    path = result["path"]

    if path:

        path_rows = [
            state[0] for state in path
        ]

        path_cols = [
            state[1] for state in path
        ]

        ax.plot(
            path_cols,
            path_rows,
            color="#168B55",
            linewidth=2.5,
            marker="o",
            markersize=2.5
        )

    ax.scatter(
        START[1],
        START[0],
        color="blue",
        marker="s",
        s=110
    )

    ax.scatter(
        GOAL[1],
        GOAL[0],
        color="red",
        marker="*",
        s=180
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
        Patch(facecolor="#6495ED", label="Expanded (unique cells)"),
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

    os.makedirs("results", exist_ok=True)

    output_path = os.path.join(
        "results",
        file_name
    )

    plt.savefig(
        output_path,
        dpi=200,
        bbox_inches="tight"
    )

    print("Saved:", output_path)

    plt.show()

    plt.close(fig)


def main():

    grid = create_grid()

    algorithms = [
        ("BFS", bfs, "bfs_result.png"),
        ("DFS", dfs, "dfs_result.png"),
        ("UCS", ucs, "ucs_result.png"),
        ("IDS", ids, "ids_result.png")
    ]

    for name, algorithm, file_name in algorithms:

        print("\nRunning:", name)

        result = algorithm(grid)

        print("Path found:", result["path"] is not None)
        print("Path cost:", result["path_cost"])
        print("Nodes generated:", result["nodes_generated"])
        print("Nodes expanded:", result["nodes_expanded"])
        print("Maximum frontier size:",
              result["max_frontier_size"])

        draw_grid(
            grid,
            result,
            name + " - Robot Path Planning",
            file_name
        )


if __name__ == "__main__":
    main()