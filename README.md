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

### 1. Clone the repository

```bash
git clone git@github.com:AaryanGhimire/Autonomous-Robot-Navigation.git
```

### 2. Navigate to the project

```bash
cd Autonomous-Robot-Navigation
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Run the simulator

```bash
python src/main.py
```

### 6. Run performance evaluation

```bash
python src/evaluate.py
```

## Performance Evaluation

The A* algorithm was tested using a 20 × 20 grid across three scenarios.

| Scenario | Path Found | Path Length | Nodes Explored |
|---|---|---|---|
| No Obstacles | Yes | 38 steps | 400 |
| Moderate Obstacles | Yes | 38 steps | 390 |
| Blocked Destination | No | No valid route | 397 |

Execution time was approximately 1–1.5 milliseconds in the recorded tests. Results may vary depending on hardware and execution conditions.

## Controls

- Click an empty grid cell to add an obstacle.
- Click an existing obstacle to remove it.
- Use **Start Navigation** to calculate and execute a path.
- Use **Reset Robot** to return the robot to its starting position.
- Use **Clear Obstacles** to remove all obstacles.
- Adjust the speed slider to control robot movement.

## Limitations

- The environment is a simulated grid rather than a physical robot environment.
- Obstacles are placed manually by the user.
- The simulator does not currently use physical sensors or real-time obstacle detection.
- Robot movement is restricted to four directions.

## Future Improvements

- Implement dynamic obstacle detection.
- Compare A* with other pathfinding algorithms such as Dijkstra's algorithm and BFS.
- Integrate the navigation system with a Raspberry Pi-based robot.
- Explore real-time sensor-based navigation.

## Author

**Aaryan Ghimire**

GitHub: [AaryanGhimire](https://github.com/AaryanGhimire)

---

*Built as a practical project to explore artificial intelligence, pathfinding, and robotics concepts.*