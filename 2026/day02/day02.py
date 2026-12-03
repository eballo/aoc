# Generated on 02-12-2026 20:14
# --- Day 2: Fulminating Farmland ---

WAYPOINT_PATTERN = 'roygbv'
CYCLE = len(WAYPOINT_PATTERN)


def get_raw_data(file: str) -> str:
    with open(file) as f:
        return f.read().strip()


def part_one(program: str) -> int:
    position = 0
    for char in program:
        current = position % CYCLE
        target = WAYPOINT_PATTERN.index(char)
        distance = (target - current) % CYCLE or CYCLE  # 0 means same color: full lap
        position += distance
    return position


def part_two(program: str) -> int:
    # The robot visits colors backwards (r → v → b → g → y → o), using up
    # every instruction of one color before jumping to the next available one.
    # The losses of each jump add up to 6 - index of the smallest non-red
    # color present, so we only need to find that color.

    # roygbv
    # Instruction   Distance   lost respect 6 (r
    # r             6          0
    # r             6          0
    # b (r→b)       4          2
    # b             6          0
    # y (b→y)       4          2
    # y             6          0

    total = CYCLE * len(program)  # maximum possible: every instruction travels 6
    for i, color in enumerate(WAYPOINT_PATTERN[1:], start=1):
        if color in program:
            total -= CYCLE - i
            break # we break because we only add the first change
    return total


if __name__ == "__main__":
    program = get_raw_data("input.txt")

    print("=== Part 1 ===")
    print(part_one(program))

    print("=== Part 2 ===")
    print(part_two(program))