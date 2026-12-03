# Generated on 03-12-2026 12:24
# --- Day 3: Foggy Forest ---
import itertools


def get_raw_data(file: str) -> list[str]:
    with open(file) as f:
        values = [line.rstrip() for line in f.readlines()]
    return values

def part_one(file: str):
    raw_data = get_raw_data(file)

    height = len(raw_data[0])
    length = len(raw_data)
    total_trees = sum([line.count('#') for line in raw_data])

    # print(f"Height: {height}, Length: {length}")
    # print(total_trees)
    trees_set = set() # to validate that the tree coordinates exist
    trees_dict = {} # to store the tree coordinates in a dictionary by file

    squares_list = []

    for x in range(length):
        trees_dict[x] = []
        for y in range(height):
            if raw_data[x][y] == '#':
                # print(f"Tree at {x}, {y}")
                trees_set.add((x, y))
                trees_dict[x].append(y)

    # print(f"Total trees: {len(trees_set)}")
    # print(f"Total trees dict: {trees_dict}")

    for files in trees_dict:
        # print(f"File {files}: {trees_dict[files]}")
        for combo in itertools.combinations(trees_dict[files], 2):
            c1 = combo[0]
            c2 = combo[1]
            distance = abs(c2 - c1)
            if (files + distance, c1) in trees_set and (files + distance, c2) in trees_set:
                # print(f"Found a square at {files}, {c1} and {files}, {c2} with distance {distance}")
                squares_list.append(((files, c1), (files, c2), (files + distance, c1), (files + distance, c2)))

    print(f"Total squares found: {len(squares_list)}")

def part_two(file: str):
    raw_data = get_raw_data(file)

    height = len(raw_data[0])
    length = len(raw_data)
    total_trees = sum([line.count('#') for line in raw_data])

    print(f"Height: {height}, Length: {length}")
    print(total_trees)
    trees_set = set() # to validate that the tree coordinates exist
    squares_set = set()

    for x in range(length):
        for y in range(height):
            if raw_data[x][y] == '#':
                trees_set.add((x, y))

    print(f"Total trees: {len(trees_set)}")

    for (cx1, cy1), (cx2, cy2) in itertools.combinations(trees_set, 2):
        dx = cx2 - cx1
        dy = cy2 - cy1

        # both directions (dx, dy)
        for px, py in ((dy, -dx), (-dy, dx)):
            c3 = (cx1 + px, cy1 + py)
            c4 = (cx2 + px, cy2 + py)
            if c3 in trees_set and c4 in trees_set:
                squares_set.add(frozenset([(cx1, cy1), (cx2, cy2), c3, c4]))

    print(f"Total squares found: {len(squares_set)}")

if __name__ == "__main__":
    print("=== Part 1 Input ==")
    part_one("input.txt")

    print("=== Part 2 Input ==")
    part_two("input.txt")