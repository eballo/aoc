# Generated on 01-12-2026 08:13
# --- Day 1: Dusty Shed ---

# Possible millora: la biblioteca estàndard ja fa el recompte i el producte.
#   from collections import Counter
#   from math import prod
#
#   counts = Counter(raw_data)
#   prod(id_value for id_value, _ in counts.most_common(3))        # part 1
#   prod(id_value for id_value, _ in counts.most_common()[-3:])    # part 2


def get_raw_data(file: str) -> list[int]:
    with open(file) as f:
        values = [int(line.strip()) for line in f if line.strip()]
    return values


def count_ids(raw_data: list[int]) -> dict[int, int]:
    counts = {}
    for value in raw_data:
        counts[value] = counts.get(value, 0) + 1
    return counts


def sort_counts(counts: dict[int, int], descending: bool) -> list[tuple[int, int]]:
    return sorted(counts.items(), key=lambda x: x[1], reverse=descending)


def multiply_top_ids(sorted_counts: list[tuple[int, int]], top: int = 3) -> int:
    result = 1
    for id_value, _count in sorted_counts[:top]:
        result *= id_value
    return result


def part_one(counts: dict[int, int]) -> int:
    sorted_counts = sort_counts(counts, descending=True)
    return multiply_top_ids(sorted_counts)


def part_two(counts: dict[int, int]) -> int:
    sorted_counts = sort_counts(counts, descending=False)
    return multiply_top_ids(sorted_counts)


if __name__ == "__main__":
    counts = count_ids(get_raw_data("input.txt"))

    print("=== Part 1 ===")
    print(part_one(counts))

    print("=== Part 2 ===")
    print(part_two(counts))