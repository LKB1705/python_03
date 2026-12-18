import random


def get_player_achievements(achievements: list[str]) -> set[str]:
    nbr_ach = random.randint(0, len(achievements))
    return set(random.sample(achievements, nbr_ach))


if __name__ == "__main__":
    achievements = [
        'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner',
        'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable',
        'First Steps', 'Collector Supreme',
        'Untouchable', 'Sharp Mind', 'Boss Slayer'
    ]
    print("=== Achievement Tracker System ===\n")

    Alice = get_player_achievements(achievements)
    Bob = get_player_achievements(achievements)
    Charlie = get_player_achievements(achievements)
    Dylan = get_player_achievements(achievements)

    common = Alice.intersection(Bob, Charlie, Dylan)
    A_O = Alice.difference(Bob, Charlie, Dylan)
    B_O = Bob.difference(Alice, Charlie, Dylan)
    C_O = Charlie.difference(Alice, Bob, Dylan)
    D_O = Dylan.difference(Alice, Bob, Charlie)

    A_M = set(achievements).difference(Alice)
    B_M = set(achievements).difference(Bob)
    C_M = set(achievements).difference(Charlie)
    D_M = set(achievements).difference(Dylan)

    print(f"Player Alice: {Alice}")
    print(f"Player Bob: {Bob}")
    print(f"Player Charlie: {Charlie}")
    print(f"Player Dylan: {Dylan}\n")
    print(f"All distinct achievements: {set(achievements)}")
    print(f"Common achievements: {common}")
    print(f"Alice's unique achievements: {A_O}")
    print(f"Bob's unique achievements: {B_O}")
    print(f"Charlie's unique achievements: {C_O}")
    print(f"Dylan's unique achievements: {D_O}\n")
    print(f"Alice's missing achievements: {A_M}")
    print(f"Bob's missing achievements: {B_M}")
    print(f"Charlie's missing achievements: {C_M}")
    print(f"Dylan's missing achievements: {D_M}")
