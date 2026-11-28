from grid import Grid
from astar import AStar


def evaluate_scenario(name, obstacles):

    environment = Grid(20, 20)

    for row, col in obstacles:
        environment.add_obstacle(row, col)

    navigation = AStar(environment)

    path = navigation.find_path()

    print("\nSCENARIO:", name)
    print("-" * 40)

    print("Path found:", bool(path))

    if path:
        print("Path length:", len(path) - 1, "steps")
    else:
        print("Path length: No valid route")

    print("Nodes explored:", navigation.nodes_explored)

    print(
        "Execution time:",
        round(navigation.execution_time * 1000, 4),
        "ms"
    )


def main():

    evaluate_scenario(
        "No obstacles",
        []
    )

    evaluate_scenario(
        "Moderate obstacles",
        [
            (row, 10)
            for row in range(5, 15)
        ]
    )

    evaluate_scenario(
        "Blocked destination",
        [
            (18, 19),
            (19, 18)
        ]
    )


if __name__ == "__main__":
    main()