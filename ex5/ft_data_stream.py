import random
import typing

def gen_event() -> tuple[str]:
    actions = ["sleep", "eat", "move", "run", "play", "garb", "swim", "fight with bigass sword"]
    name = ["Agnes", "Alaric", "Avelina", "Bartholomew", "Beatrix", "Clement", "Eleanor", "Geoffrey", "Matilda", " Godfrey"]
    for i in range(0, 1000):
        i_name = random.randint(0, 9)
        i_actions = random.randint(0, 7)
        pair = (actions[i_actions], name[i_name])
        yield pair


def main() -> None:
    print("=== Game Data Stream Processor ===")
    i = 0
    for pair in gen_event():
        print(f"Event {i}: Player {pair[1]} did action {pair[0]}")
        i += 1


if __name__ == "__main__":
    main()