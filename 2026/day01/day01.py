# Generated on 01-12-2026 08:13
# --- Day 1: Dusty Shed ---
from typing import Any


def get_raw_data(file: str) -> list[str]:
    with open(file) as f:
        values = [line.rstrip() for line in f.readlines()]
    return values


def get_unique_dict_sorted(raw_data: list[str], reversed: bool) -> list[tuple[Any, Any]]:
    unique_counts = {}

    for value in raw_data:
        unique_counts[value] = unique_counts[value] + 1 if value in unique_counts else 1

    #print("=== Part 1 Unique Counts ===")
    #print(unique_counts)

    unique_counts_sorted = sorted(unique_counts.items(), key=lambda x: x[1], reverse=reversed)
    return unique_counts_sorted


def do_the_maths(unique_counts_sorted: list[tuple[Any, Any]])-> int:
    result = 1
    for value in unique_counts_sorted[:3]:
        result *= int(value[0])

    return result

def part_one(file: str):
    raw_data = get_raw_data(file)

    unique_counts_sorted = get_unique_dict_sorted(raw_data, reversed=True)
    # print("=== Part 1 Unique Counts Sorted ===")
    # print(unique_counts_sorted[:3])

    result = do_the_maths(unique_counts_sorted)
    print(result)



def part_two(file: str):
    raw_data = get_raw_data(file)

    unique_counts_sorted = get_unique_dict_sorted(raw_data, reversed=False)
    #print("=== Part 2 Unique Counts Sorted ===")
    # print(unique_counts_sorted[:3])

    result = do_the_maths(unique_counts_sorted)
    print(result)


if __name__ == "__main__":
    print("=== Part 1 Input ==")
    part_one("input.txt")

    print("=== Part 2 Input ==")
    part_two("input.txt")