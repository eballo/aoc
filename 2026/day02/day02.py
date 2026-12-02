# Generated on 02-12-2026 20:14
# --- Day 2: Fulminating Farmland ---

WAYPOINT_PATTERN = 'roygbv'

def get_raw_data(file: str) -> list[str]:
    with open(file) as f:
        values = [line.rstrip() for line in f.readlines()]
    return values

def part_one(file: str):
    raw_data = get_raw_data(file)

    size = len(raw_data[0])

    waypoints = WAYPOINT_PATTERN * size
    print(waypoints)
    position = 0
    for value in raw_data:
        for char in value:
            waypoint_temp = waypoints[position:]
            if char == waypoint_temp[0]:
                position += 6
                print(char, 6, waypoint_temp )
            else:
                travel = waypoint_temp.find(char)
                position += travel
                print(char, travel, waypoint_temp )

    print(position)

def part_two(file: str):
    raw_data = get_raw_data(file)

    for value in raw_data:
        print(value)


if __name__ == "__main__":
    print("=== Part 1 Input ==")
    part_one("input.txt")

    # print("=== Part 2 Input ==")
    # part_two("input.txt")