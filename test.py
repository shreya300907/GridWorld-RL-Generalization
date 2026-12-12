from environment import GridWorld


env = GridWorld()

for i in range(5):
    print("Episode:", i+1)
    env.reset()
    env.display()
    print("Obstacles:", env.obstacles)
    print()