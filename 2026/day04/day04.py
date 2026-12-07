# Generated on 04-12-2026 07:35
# --- Day 4: Perilous Pier ---

def get_raw_data(file: str) -> list[str]:
    with open(file) as f:
        values = [line.rstrip() for line in f.readlines()]
    return values

def parse_barcode_info(barcode: str) -> dict:
    known = dict()
    for i, char in enumerate(barcode):
        if char != "?":
            known[i] = char

    return{

            "original": barcode,
            "length": len(barcode),
            "known": known,
            "colors": set(known.values())

    }

def parse_barcode(raw_data: str) -> list[dict]:
    return [parse_barcode_info(barcode) for barcode in raw_data]

def min_instructions(barcode: dict) -> int:
    start = max(1, len(barcode["colors"]))
    for p in range(start, barcode["length"] + 1):
        if is_valid(barcode, p):
            return p

def is_valid(barcode: dict, p: int) -> bool:
    instructions = {}
    # print("Checking barcode", barcode["original"], "with p =", p)
    for pos, color in barcode["known"].items():
        instr = pos % p
        #print("  pos", pos, "color", color, "instr", instr)
        if instr in instructions and instructions[instr] != color:
            return False
        instructions[instr] = color
        # print(instructions)
    return True

def part_one(file: str):
    raw_data = get_raw_data(file)
    barcodes = parse_barcode(raw_data)

    total = 0
    for barcode in barcodes:
        n = min_instructions(barcode)
        #print(barcode["original"], n)
        total += n

    print("Total:", total)

def part_two(file: str):
    raw_data = get_raw_data(file)
    big_barcode = ''.join(raw_data)
    print(big_barcode)
    barcode = parse_barcode_info(big_barcode)
    print(barcode)
    total = min_instructions(barcode)
    print("Total:", total)




if __name__ == "__main__":
    print("=== Part 1 Input ==")
    part_one("input.txt")

    print("=== Part 2 Input ==")
    part_two("input.txt")