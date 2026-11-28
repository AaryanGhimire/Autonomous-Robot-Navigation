
from grid import Grid
from astar import AStar
from robot import Robot


def main():

    environment = Grid(10, 10)

    environment.add_obstacle(2, 2)
    environment.add_obstacle(2, 3)
    environment.add_obstacle(3, 3)

    navigation = AStar(environment)

    path = navigation.find_path()

    print("AUTONOMOUS ROBOT NAVIGATION")
    print("---------------------------")

    if not path:
        print("No valid path found!")
        return

    robot = Robot(environment.start)
    robot.set_path(path)

    print("Starting robot navigation...\n")

    print("Initial position:", robot.get_position())

    while robot.is_moving:

        robot.move()

        print("Robot moved to:", robot.get_position())

    print("\nNavigation completed!")
    print("Final position:", robot.get_position())
    print("Destination reached:", robot.reached_goal)


if __name__ == "__main__":
    main()
