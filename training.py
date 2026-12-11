from game import play_game
import random
total_reward = 0

best_reward = -1000
best_threshhold = 0

for episode in range(50):
    print("Battle: ", episode + 1)
    if episode < 10:
        threshhold = random.randint(1, 100)
    else:
        threshhold = best_threshhold + random.randint(-10, 10)
        threshhold = max(1, min(100, threshhold))
    score = 0
    for battle in range(10):
        score += play_game(threshhold)

    reward = score / 10
    if reward > best_reward:
        best_reward = reward
        best_threshhold = threshhold
    print("Threshhold: ", threshhold)
    total_reward += reward
print("Total Reward: ", total_reward)
print("Best Reward: ", + best_reward)
print("Best Threshhold: ", + best_threshhold)