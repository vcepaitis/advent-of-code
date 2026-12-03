import sys
sys.path.append("../..")
import numpy as np
from utils import read_line_by_line

array = read_line_by_line("input")

ids, counts = np.unique_counts(array)

# Get indices that would sort counts
sorted_idxs = np.argsort(counts)

# apply them to ids 
ids_sorted_by_counts = ids[sorted_idxs]

top3_ids = ids_sorted_by_counts[:-4:-1]
bottom_3_ids = ids_sorted_by_counts[0:3]
print(top3_ids)
print(bottom_3_ids)

ans = 1
for top in top3_ids:
    ans *= int(top)

print(f"Part 1: {ans}")

ans = 1
for bot in bottom_3_ids:
    ans *= int(bot)

print(f"Part 2: {ans}")
