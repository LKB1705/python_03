import sys


def parse_args(args: list[str]) -> dict[str, int]:
    """Parse les arguments 'nom:quantite' et renvoie un dictionnaire."""
    inventory = {}
    for arg in args:
        parts = arg.split(":")
        if len(parts) != 2 or parts[0] == "" or parts[1] == "":
            print(f"Error - invalid parameter '{arg}'")
            continue
        name = parts[0]
        if name in inventory.keys():
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            quantity = int(parts[1])
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")
            continue
        inventory[name] = quantity
    return inventory


def main() -> None:
    print("=== Inventory System Analysis ===")
    inventory = parse_args(sys.argv[1:])
    print(f"Got inventory: {inventory}")

    items = list(inventory.keys())
    print(f"Item list: {items}")

    total = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total}")
    if len(items) == 0:
        print("No items provided. Please put valid input.")
        return

    for name in items:
        percent = round(inventory[name] / total * 100, 1)
        print(f"Item {name} represents {percent}%")

    most = items[0]
    least = items[0]
    for name in items:
        if inventory[name] > inventory[most]:
            most = name
        if inventory[name] < inventory[least]:
            least = name
    print(f"Item most abundant: {most} with quantity {inventory[most]}")
    print(f"Item least abundant: {least} with quantity {inventory[least]}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()