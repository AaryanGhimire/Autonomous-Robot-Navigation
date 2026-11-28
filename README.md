# Autonomous Robot Navigation Simulator

A Python-based autonomous robot navigation simulator that uses the **A* (A-Star) pathfinding algorithm** to find the shortest path through a grid environment while avoiding obstacles.

The project demonstrates fundamental robotics and artificial intelligence concepts, including environment representation, heuristic search, path planning, robot movement, and performance evaluation.

## Features

- **Grid Environment:** Represents the robot's world as a 2D grid.
- **A* Pathfinding:** Finds an optimal path using the Manhattan distance heuristic.
- **Obstacle Avoidance:** Allows users to add and remove obstacles interactively.
- **Robot Simulation:** Animates the robot as it follows the calculated path.
- **Unreachable Destination Detection:** Identifies when no valid route exists.
- **Interactive GUI:** Built with Python Tkinter.
- **Performance Evaluation:** Measures execution time, explored nodes, and path length across different scenarios.

## Screenshots

### Main Simulator

![Main Simulator](docs/simulator.png)

### Successful Robot Navigation

![Successful Navigation](docs/navigation.png)

### Obstacle Placement

![Obstacle Placement](docs/obstacles.png)

## Technologies Used

- Python 3.14
- Tkinter
- Heap Queue (`heapq`)
- A* Search Algorithm
- Git and GitHub

No external Python packages are required.

## Project Structure

```text
Autonomous-Robot-Navigation/
│
├── src/
│   ├── main.py
│   ├── grid.py
│   ├── astar.py
│   ├── robot.py
│   ├── visualizer.py
│   └── evaluate.py
│
├── assets/
├── docs/
│   ├── simulator.png
│   ├── navigation.png
│   └── obstacles.png
├── requirements.txt
├── README.md
└── .gitignore
```

## How It Works

The simulator uses the A* search algorithm to calculate a path from the starting position to the destination.

A* evaluates each position using:

**f(n) = g(n) + h(n)**

Where:

- `g(n)` represents the actual movement cost from the starting position.
- `h(n)` estimates the remaining distance to the destination.
- `f(n)` represents the estimated total path cost.

The simulator uses **Manhattan distance** as its heuristic because the robot moves in four directions: up, down, left, and right.

## Getting Started

### 