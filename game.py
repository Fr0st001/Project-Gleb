import random


def attack(health, enemy_health):
    damage = (20)
    enemy_health = enemy_health - damage
    if enemy_health <= 0:
        print("You defeated the enemy!")
    return enemy_health

def take_damage(health, damage):
    health = health - damage
    if health <= 0:
        return 0

    if health > 100:
        print("Max Health!")
        return 100

    return health

def play_game(threshhold):
    health = 100
    enemy_health = 100
    reward = 0

    turns = 0
    while health > 0 and enemy_health > 0:
        if health < threshhold:
            action = "defend"
        else:
            action = "fight"
        # print("Agent chose: " + action)
        if action == "fight":
            damage = random.randint(10, 30)
            enemy_health = attack(health, enemy_health)
        elif action == "defend":
            health += random.randint(5, 15)
            damage = 0
        health = take_damage(health, damage)
        turns += 1
        # print("Current health: " + str(health))
        # print("Damage taken: " + str(damage))
        # print("Turns survived: " + str(turns))
        # print("Enemy health: " + str(enemy_health))
    print("GAME OVER")

    if health > 0 and enemy_health <= 0:
        print("Agent won!")
        reward += 100
    else:
        print("Agent Lost!")
        reward -= 100
    reward -= turns
    print("Final Reward: " + str(reward))
    return reward