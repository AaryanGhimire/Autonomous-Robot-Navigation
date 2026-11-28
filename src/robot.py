
class Robot:
    def __init__(self, start_position):
        self.position = start_position
        self.path = []
        self.path_index = 0
        self.is_moving = False
        self.reached_goal = False

    def set_path(self, path):
        self.path = path
        self.path_index = 0
        self.is_moving = len(path) > 1
        self.reached_goal = False

    def move(self):
        if not self.is_moving:
            return

        self.path_index += 1

        self.position = self.path[self.path_index]

        if self.path_index == len(self.path) - 1:
            self.is_moving = False
            self.reached_goal = True

    def get_position(self):
        return self.position
