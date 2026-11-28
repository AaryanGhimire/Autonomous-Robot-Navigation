
import tkinter as tk
from tkinter import ttk

from astar import AStar


class Visualizer:

    def __init__(self, root, grid, robot):

        self.root = root
        self.grid = grid
        self.robot = robot

        self.path = []
        self.running = False
        self.after_id = None

        self.cell_size = 55

        self.root.title("Autonomous Robot Navigation Simulator")
        self.root.geometry("850x680")
        self.root.resizable(False, False)

        self.create_interface()
        self.draw_grid()

    # --------------------------------------------------
    # INTERFACE
    # --------------------------------------------------

    def create_interface(self):

        main_frame = ttk.Frame(self.root, padding=15)
        main_frame.pack(fill="both", expand=True)

        title = ttk.Label(
            main_frame,
            text="AUTONOMOUS ROBOT NAVIGATION",
            font=("Arial", 17, "bold")
        )
        title.pack(pady=(0, 5))

        subtitle = ttk.Label(
            main_frame,
            text="A* Pathfinding Algorithm | 2D Simulation"
        )
        subtitle.pack(pady=(0, 15))

        content = ttk.Frame(main_frame)
        content.pack()

        self.canvas = tk.Canvas(
            content,
            width=self.grid.cols * self.cell_size,
            height=self.grid.rows * self.cell_size,
            bg="white",
            highlightthickness=1,
            highlightbackground="#94A3B8"
        )

        self.canvas.grid(row=0, column=0, padx=(0, 20))

        self.canvas.bind(
            "<Button-1>",
            self.toggle_obstacle
        )

        controls = ttk.Frame(content)
        controls.grid(row=0, column=1, sticky="n")

        ttk.Label(
            controls,
            text="SIMULATION CONTROLS",
            font=("Arial", 11, "bold")
        ).pack(pady=(0, 15))

        ttk.Button(
            controls,
            text="Start Navigation",
            command=self.start_navigation
        ).pack(fill="x", pady=5)

        ttk.Button(
            controls,
            text="Reset Robot",
            command=self.reset_simulation
        ).pack(fill="x", pady=5)

        ttk.Button(
            controls,
            text="Clear Obstacles",
            command=self.clear_obstacles
        ).pack(fill="x", pady=5)

        ttk.Separator(
            controls,
            orient="horizontal"
        ).pack(fill="x", pady=15)

        ttk.Label(
            controls,
            text="Movement Speed"
        ).pack()

        self.speed = tk.IntVar(value=250)

        ttk.Scale(
            controls,
            from_=50,
            to=1000,
            variable=self.speed,
            orient="horizontal"
        ).pack(fill="x", pady=8)

        self.speed_label = ttk.Label(
            controls,
            text="250 ms per movement"
        )
        self.speed_label.pack()

        self.speed.trace_add(
            "write",
            self.update_speed_label
        )

        ttk.Separator(
            controls,
            orient="horizontal"
        ).pack(fill="x", pady=15)

        ttk.Label(
            controls,
            text="LEGEND",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", pady=(0, 8))

        legend_items = [
            ("Blue", "Robot"),
            ("Green", "Destination"),
            ("Black", "Obstacle"),
            ("Yellow", "Calculated path"),
        ]

        for color, description in legend_items:

            ttk.Label(
                controls,
                text=f"{color}: {description}"
            ).pack(anchor="w", pady=3)

        self.status = ttk.Label(
            main_frame,
            text="Ready. Click empty cells to place obstacles.",
            font=("Arial", 10, "bold")
        )

        self.status.pack(pady=15)

        self.info = ttk.Label(
            main_frame,
            text="Path length: Not calculated",
            font=("Arial", 10)
        )

        self.info.pack()

    # --------------------------------------------------
    # GRID VISUALIZATION
    # --------------------------------------------------

    def draw_grid(self):

        self.canvas.delete("all")

        for row in range(self.grid.rows):

            for col in range(self.grid.cols):

                x1 = col * self.cell_size
                y1 = row * self.cell_size

                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size

                position = (row, col)

                fill = "white"

                if position in self.path:
                    fill = "#FDE68A"

                if position in self.grid.obstacles:
                    fill = "#263238"

                if position == self.grid.start:
                    fill = "#DBEAFE"

                if position == self.grid.goal:
                    fill = "#DCFCE7"

                self.canvas.create_rectangle(
                    x1, y1, x2, y2,
                    fill=fill,
                    outline="#CBD5E1",
                    width=1
                )

                if position == self.grid.start:
                    self.canvas.create_text(
                        (x1 + x2) / 2,
                        (y1 + y2) / 2,
                        text="START",
                        font=("Arial", 8, "bold"),
                        fill="#1D4ED8"
                    )

                elif position == self.grid.goal:
                    self.canvas.create_text(
                        (x1 + x2) / 2,
                        (y1 + y2) / 2,
                        text="GOAL",
                        font=("Arial", 9, "bold"),
                        fill="#166534"
                    )

        # Draw robot on top of the grid.

        robot_row, robot_col = self.robot.get_position()

        center_x = robot_col * self.cell_size + self.cell_size / 2
        center_y = robot_row * self.cell_size + self.cell_size / 2

        radius = 15

        self.canvas.create_oval(
            center_x - radius,
            center_y - radius,
            center_x + radius,
            center_y + radius,
            fill="#2563EB",
            outline="#1E40AF",
            width=2
        )

    # --------------------------------------------------
    # OBSTACLE MANAGEMENT
    # --------------------------------------------------

    def toggle_obstacle(self, event):

        if self.running:
            return

        col = event.x // self.cell_size
        row = event.y // self.cell_size

        position = (row, col)

        if not self.grid.is_valid_cell(row, col):
            return

        if position == self.grid.start:
            return

        if position == self.grid.goal:
            return

        if position in self.grid.obstacles:

            self.grid.remove_obstacle(row, col)

        else:

            self.grid.add_obstacle(row, col)

        self.path = []

        self.robot = type(self.robot)(self.grid.start)

        self.info.config(
            text="Path length: Not calculated"
        )

        self.status.config(
            text="Obstacle map updated."
        )

        self.draw_grid()

    # --------------------------------------------------
    # AUTONOMOUS NAVIGATION
    # --------------------------------------------------

    def start_navigation(self):

        if self.running:
            return

        navigation = AStar(self.grid)

        self.path = navigation.find_path()

        if not self.path:

            self.status.config(
                text="No valid path found! Check obstacles."
            )

            self.info.config(
                text="Path length: Unavailable"
            )

            self.draw_grid()
            return

        self.robot = type(self.robot)(self.grid.start)

        self.robot.set_path(self.path)

        self.info.config(
    text=f"Path length: {len(self.path) - 1} steps"
)

        if not self.robot.is_moving:

            self.status.config(
                text="Robot is already at the destination."
            )
            return

        self.running = True

        self.status.config(
            text="Robot navigating autonomously..."
        )

        self.draw_grid()

        self.animate_robot()

    def animate_robot(self):

        if not self.running:
            return

        if self.robot.is_moving:

            self.robot.move()

            self.draw_grid()

            delay = max(50, self.speed.get())

            self.after_id = self.root.after(
                delay,
                self.animate_robot
            )

        else:

            self.running = False

            self.status.config(
                text="Destination reached! Navigation complete."
            )

    # --------------------------------------------------
    # RESET AND CLEAR
    # --------------------------------------------------

    def reset_simulation(self):

        self.stop_animation()

        self.path = []

        self.robot = type(self.robot)(self.grid.start)

        self.info.config(
            text="Path length: Not calculated"
        )

        self.status.config(
            text="Robot reset. Ready for navigation."
        )

        self.draw_grid()

    def clear_obstacles(self):

        self.stop_animation()

        self.grid.obstacles.clear()

        self.path = []

        self.robot = type(self.robot)(self.grid.start)

        self.info.config(
            text="Path length: Not calculated"
        )

        self.status.config(
            text="All obstacles cleared."
        )

        self.draw_grid()

    def stop_animation(self):

        self.running = False

        if self.after_id is not None:

            self.root.after_cancel(self.after_id)
            self.after_id = None

    # --------------------------------------------------
    # SPEED CONTROL
    # --------------------------------------------------

    def update_speed_label(self, *args):

        self.speed_label.config(
            text=f"{self.speed.get()} ms per movement"
        )
