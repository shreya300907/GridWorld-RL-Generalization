import numpy as np
import random

class QLearningAgent:

    def __init__(self, rows, cols, alpha, gamma = 0.9, epsilon = 1.0):

        self.rows = rows
        self.cols = cols
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.nums_actions = 4
        self.q_table = np.zeros((rows*cols*16, self.nums_actions))

    def get_state_idx(self, state):

        row, col, up, down, left, right = state
        return (row*self.cols + col)*16 + 8*up + 4*down + 2*left + right

    def choose_action(self, state):

        state_idx = self.get_state_idx(state)

        if random.random() < self.epsilon:
            return random.randint(0, self.nums_actions - 1)
        else:
            return np.argmax(self.q_table[state_idx])

    def learn(self, state, action, next_state, reward, done):

        state_idx = self.get_state_idx(state)
        next_state_idx = self.get_state_idx(next_state)
        cur_q = self.q_table[state_idx][action]

        if done:
            update = reward
        else :
            update = reward + self.gamma*np.max(self.q_table[next_state_idx])

        self.q_table[state_idx][action] += self.alpha*(update - cur_q)
