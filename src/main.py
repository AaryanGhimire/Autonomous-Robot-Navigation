
import tkinter as tk

from grid import Grid
from robot import Robot
from visualizer import Visualizer


def main():

    # Create the environment.

    environment = Grid(10, 10)

    # Add sample obstacles.

    environment.add_obstacle(2, 2)
    environment.add_obstacle(2, 3)
    environment.add_obstacle(3, 3)

    # Initialize robot.

    robot = Robot(environment.start)

    # Launch graphical simulator.

    root = tk.Tk()

    app = Visualizer(
        root,
        environment,
        robot
    )

    root.mainloop()


if __name__ == "__main__":
    main()
