
import gymnasium as gym
import flappy_bird_gymnasium
import pygame

# Create environment
env = gym.make("FlappyBird-v0", render_mode="human")

state, info = env.reset()

terminated = False
truncated = False
running = True

# Initialize Pygame
pygame.init()

print("Press SPACE to flap. Close the window to exit.")

while running and not (terminated or truncated):

    action = 0  # 0 = No flap, 1 = Flap

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:
                action = 1

            elif event.key == pygame.K_ESCAPE:
                running = False

    if not running:
        break

    # Perform action
    state, reward, terminated, truncated, info = env.step(action)

    env.render()

env.close()
pygame.quit()

print("Game closed.")
