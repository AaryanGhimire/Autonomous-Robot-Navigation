
class Grid:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols

        self.obstacles = set()

        self.start = (0, 0)
        self.goal = (rows - 1, cols - 1)

    def add_obstacle(self, row, col):
        if self.is_valid_cell(row, col):
            self.obstacles.add((row, col))

    def remove_obstacle(self, row, col):
        self.obstacles.discard((row, col))

    def is_valid_cell(self, row, col):
        return (
            0 <= row < self.rows
            and 0 <= col < self.cols
        )

    def is_walkable(self, row, col):
        return (
            self.is_valid_cell(row, col)
            and (row, col) not in self.obstacles
        )

    def get_neighbors(self, position):
        row, col = position

        directions = [
            (-1, 0),  # Up
            (1, 0),   # Down
            (0, -1),  # Left
            (0, 1)    # Right
        ]

        neighbors = []

        for dr, dc in directions:
            new_row = row + dr
            new_col = col + dc

            if self.is_walkable(new_row, new_col):
                neighbors.append((new_row, new_col))

        return neighbors
