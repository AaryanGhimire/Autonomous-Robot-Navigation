
from grid import Grid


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

    print("\nAvailable movements from start:")
    print(environment.get_neighbors(environment.start))


if __name__ == "__main__":
    main()
