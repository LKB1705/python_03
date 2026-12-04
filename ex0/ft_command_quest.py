import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    for arg in sys.argv:
        print(f"Arguments {arg}: {sys.argv[arg]}")
    print(f"Total arguments: {len(argv)}")