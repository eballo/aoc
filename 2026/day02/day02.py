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
    program = raw_data[0]

    r = raw_data[0].count('r')
    o = raw_data[0].count('o')
    y = raw_data[0].count('y')
    g = raw_data[0].count('g')
    b = raw_data[0].count('b')
    v = raw_data[0].count('v')
    print(r, o, y, g, b,v)

    # roygbv
    # Instruction	Distance	lost respect 6 (r
    # r	            6       	0
    # r	            6       	0
    # b (r→b)	    4	        2
    # b	            6	        0
    # y (b→y)	    4	        2
    # y	            6	        0

    total = 6 * len(program) # max value if all were r's
    # I will subtract the difference for each color that is not r, since they are all 6 - i short of a full lap
    # o=1, y=2, g=3, b=4, v=5
    for i, c in enumerate(WAYPOINT_PATTERN[1:], start=1):
        print(c, program.count(c))
        if program.count(c) > 0:
            total -= 6 - i
            print(c, 6 - i)
            break
    print(total)


if __name__ == "__main__":
    print("=== Part 1 Input ==")
    part_one("input.txt")

    print("=== Part 2 Input ==")
    part_two("input.txt")