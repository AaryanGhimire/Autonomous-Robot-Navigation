import heapq
import time


class AStar:
    def __init__(self, grid):
        self.grid = grid
        self.nodes_explored = 0
        self.execution_time = 0

    def heuristic(self, position, goal):
        row1, col1 = position
        row2, col2 = goal

        return abs(row1 - row2) + abs(col1 - col2)

    def find_path(self):
        start_time = time.perf_counter()

        self.nodes_explored = 0
        self.execution_time = 0

        start = self.grid.start
        goal = self.grid.goal

        open_list = []
        heapq.heappush(open_list, (0, start))

        came_from = {}

        g_score = {
            start: 0
        }

        visited = set()

        while open_list:
            current_priority, current = heapq.heappop(open_list)

            if current in visited:
                continue

            visited.add(current)
            self.nodes_explored += 1

            if current == goal:
                self.execution_time = (
                    time.perf_counter() - start_time
                )

                return self.reconstruct_path(came_from, current)

            for neighbor in self.grid.get_neighbors(current):

                tentative_g_score = g_score[current] + 1

                if tentative_g_score < g_score.get(
                    neighbor, float("inf")
                ):

                    came_from[neighbor] = current

                    g_score[neighbor] = tentative_g_score

                    f_score = (
                        tentative_g_score
                        + self.heuristic(neighbor, goal)
                    )

                    heapq.heappush(
                        open_list,
                        (f_score, neighbor)
                    )

        self.execution_time = (
            time.perf_counter() - start_time
        )

        return []

    def reconstruct_path(self, came_from, current):

        path = [current]

        while current in came_from:
            current = came_from[current]
            path.append(current)

        path.reverse()

        return path