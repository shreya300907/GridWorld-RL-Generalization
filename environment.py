import numpy as np
import random
from utility import reach

class GridWorld:

    def generate_obs(self):
        low, high = 0, 5
        self.obstacles = []

        while len(self.obstacles) == 0 or not reach(self.rows, self.cols, self.obstacles):
            self.obstacles = []
            while len(self.obstacles) != self.num_obs:
                r = random.randint(low, high)
                c = random.randint(low, high)
                if (r,c) not in self.obstacles and (r,c) != self.goal and (r,c) != self.start:
                    self.obstacles.append((r,c))

    def get_state(self):
        row, col = self.agent_pos
        direction = [(row-1, col), (row+1, col), (row, col-1), (row, col+1)]
        obs_flag = [0, 0, 0, 0]
        for idx, (i, j) in enumerate(direction):
            if (i, j) in self.obstacles:
                obs_flag[idx] = 1
            if i < 0 or j < 0 or i >= self.rows or j >= self.cols:
                obs_flag[idx] = 1
        
        return (row, col, *obs_flag)
    
    def __init__(self):

        self.rows = 6
        self.cols = 6

        self.goal = (5,5)
        self.start = (0,0)

        self.obstacles = []
        self.num_obs = 5
        self.generate_obs()

        self.agent_pos = self.start

        self.actions = {
            0 : (-1,0),
            1 : (1,0),
            2 : (0,-1),
            3 : (0,1)
        }

    def reset(self):

        self.agent_pos = self.start
        self.generate_obs()
        return self.get_state()

    def step(self, action):

        dr, dc = self.actions[action]

        r, c = self.agent_pos
        new_r = r + dr
        new_c = c + dc

        if (new_r < 0 or new_r >= self.rows or new_c < 0 or new_c >= self.cols):
            return -5, self.get_state(), False

        if (new_r, new_c) in self.obstacles:
            return -5, self.get_state(), False

        self.agent_pos = (new_r, new_c)

        if (self.agent_pos == self.goal):
            return 100, self.get_state(), True

        return -1, self.get_state(), False

    def display(self):

        grid = np.full((self.rows,self.cols),".")

        for (r,c) in self.obstacles:
            grid[r][c] = "#"

        sr, sc = self.start
        gr, gc = self.goal
        ar, ac = self.agent_pos

        grid[sr][sc] = "S"
        grid[gr][gc] = "G"
        grid[ar][ac] = "A"

        print(grid)