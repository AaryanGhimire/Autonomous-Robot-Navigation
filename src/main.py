
from grid import Grid
from astar import AStar


def main():

    environment = Grid(10, 10)

    environment.add_obstacle(2, 2)
    environment.add_obstacle(2, 3)
    environment.add_obstacle(3, 3)

    print("AUTONOMOUS ROBOT NAVIGATION")
    print("---------------------------")

    print("Grid size:", environment.rows, "x", environment.cols)

    print("Start:", environment.start)
    print("Goal:", environment.goal)

    print("\nObstacles:", environment.obstacles)

    navigation = AStar(environment)

    path = navigation.find_path()

    print("\nCALCULATED PATH")
    print("---------------------------")

    if path:
        print("Path found!")
        print("Path:", path)
        print("Total steps:", len(path) - 1)
    else:
        print("No valid path found!")


if __name__ == "__main__":
    main()
