# # import gym
# # from stable_baselines3 import PPO

# # # Load the Lunar Lander environment
# # env = gym.make("LunarLander-v2")

# # # Create the AI model using PPO (Proximal Policy Optimization)
# # model = PPO("MlpPolicy", env, verbose=1)

# # # Train the AI for 100,000 steps (increase for better results)
# # model.learn(total_timesteps=100000)

# # # Save the trained model
# # model.save("lunar_lander_model")
# # print("✅ Training complete! Model saved as 'lunar_lander_model'.")



# import gym
# from stable_baselines3 import PPO

# # Increase gravity and remove wind for now
# env = gym.make("LunarLander-v2",render_mode="human", gravity=-10, wind_power=0, turbulence_power=0)

# # Load or create the model
# model = PPO("MlpPolicy", env, verbose=1)

# # Train the model
# import time

# start_time = time.time()  # Get the current time

# while time.time() - start_time < 60:  # Run for 60 seconds (1 minute)
#     model.learn(total_timesteps=1000, reset_num_timesteps=False)


# # Save the trained model
# model.save("lunar_lander_trained.zip")

# # Close environment
# env.close()



print("Hello world")
