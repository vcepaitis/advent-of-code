import sys

sys.path.append("../..")
from utils import read_line_by_line
from math import ceil

from collections import defaultdict
barcodes = read_line_by_line("input")


def is_valid(instruction, barcode):
    repeat = len(barcode) // len(instruction) + 1
    instruction = instruction * repeat
    for i, letter in enumerate(barcode):
        if letter == "?":
            continue
        if letter != instruction[i]:
            return False
    return True


def get_answer(barcode):
    # Try length 1 patterns, then length 2, then length 3...
    # Split barcode
    max_len = len(barcode)

    for group_length in range(1, max_len+1):
        # Fixed group lenght, e.g. groups of 1 (all elements)
        # or groups of 2 (two groups of ~half elements)
        # or groups of 3 (three groups of ~three elemeents)
        groups = defaultdict(list)
        for i in range(group_length):
            group = []
            max_elements_in_group = ceil(max_len/group_length)
            for j in range(max_elements_in_group):
                try:
                    group.append(barcode[i + j * group_length])
                except IndexError:
                    pass
            groups[i] = set(group)
        valid = True
        for group in groups.values():
            if "?" in group:
                group.remove("?")
            if len(group) > 1:
                valid = False
                break

        if valid:
            return group_length

        
answer = 0
for barcode in barcodes:
    answer += get_answer(barcode)


print(f"Part 1: {answer}")

single_barcode = ""
for barcode in barcodes:
    single_barcode += barcode

part_2 = get_answer(single_barcode)
print(f"Part 2: {part_2}")