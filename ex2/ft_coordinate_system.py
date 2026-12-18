import math

Point3D = tuple[float, float, float]


def calculate_distance(p1: Point3D, p2: Point3D) -> float:
    dist = math.sqrt(
        (p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2 + (p2[2] - p1[2]) ** 2
    )
    return round(dist, 4)


def parse_coordinates(raw_input: str) -> Point3D:
    parts = [val.strip() for val in raw_input.split(",")]
    if len(parts) != 3:
        raise ValueError("Expected exactly 3 coordinates")
    return (float(parts[0]), float(parts[1]), float(parts[2]))


def get_player_pos() -> Point3D:
    raw = input("Enter new coordinates as floats in format 'x,y,z': ")
    return parse_coordinates(raw)


def main() -> None:
    center: Point3D = (0.0, 0.0, 0.0)
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")

    while True:
        try:
            pos1 = get_player_pos()
            print("Got a first tuple:", pos1)
            print(f"It includes: X={pos1[0]}, Y={pos1[1]}, Z={pos1[2]}")
            print(f"Distance to center: {calculate_distance(center, pos1)}\n")

            print("Get a second set of coordinates")
            pos2 = get_player_pos()
            print("Got a second tuple:", pos2)
            print(f"It includes: X={pos2[0]}, Y={pos2[1]}, Z={pos2[2]}")
            print(f"Distance between points: {calculate_distance(pos1, pos2)}\n")
            break
        except ValueError:
            print("Invalid syntax")


if __name__ == "__main__":
    main()
