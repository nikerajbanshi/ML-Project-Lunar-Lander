import gym
from stable_baselines3 import PPO

# Create environment with rendering enabled
env = gym.make("LunarLander-v2", render_mode="human")

# Load trained model
model = PPO.load("lunar_lander_model.zip")

# Reset environment
obs, _ = env.reset()

done = False
while not done:
    action, _ = model.predict(obs)
    obs, reward, terminated, truncated, info = env.step(action)
    done = terminated or truncated
    env.render()

env.close()
