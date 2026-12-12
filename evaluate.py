import numpy as np
from environment import GridWorld
from agent import QLearningAgent

env = GridWorld()
agent = QLearningAgent(
    rows = env.rows,
    cols = env.cols,
    alpha = 0.1,
    gamma = 0.9,
    epsilon = 1.0
)

agent.q_table = np.load("q_table.npy")
agent.epsilon = 0

success = 0
avg_reward = 0
avg_steps = 0

for i in range(1000):

    state = env.reset()
    path = [state]
    tot_reward = 0
    steps = 0
    max_steps = 100
    done = False

    while not done and steps < max_steps:
        action = agent.choose_action(state)
        reward, next_state, done = env.step(action)
        tot_reward += reward
        steps += 1
        state = next_state
        path.append(state)
    avg_reward += tot_reward
    if done:
        success += 1
        
        avg_steps += steps

avg_reward = avg_reward/1000
avg_steps =avg_steps/success

print(f"Total successful episodes: {success}")
print(f"Average reward: {avg_reward}")
print(f"Average steps: {avg_steps}")