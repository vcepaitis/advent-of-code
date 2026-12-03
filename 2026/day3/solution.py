import numpy as np
import sys
sys.path.append("../..")
from utils import read_grid


pattern = read_grid("input")


n_squares = 0

array = np.asarray(pattern)
n_rows, n_cols = array.shape

for i in range(n_rows):
    for j in range(n_cols):
        element = array[i, j]
        # trigger search
        if element == "#":
            # Search space

            # Part 1 : same row
            for l in range(1, n_cols-j-1):
                if array[i, j + l] == "#":

                    # We have two sides so we got a candidate square
                    # Based on side length, check other two coordinates
                    # First edge is i, j
                    # Second edge is i, j + l
                    # Third edge HAS TO BE i + l, j
                    # Fourth edge HAS TO BE i + l, j + l
                    # part 1 -- check 
                    # Check for boundaries
                    try:
                        if array[i + l, j] == "#" and array[i + l, j + l] == "#":
                            n_squares += 1
                    except IndexError:
                        continue
                    # print("Found square!")

print(f"Part 1: {n_squares}")

# Part 2 
n_squares = 0

squares_dict = []

for i in range(n_rows):
    for j in range(n_cols):
        element = array[i, j]
        # trigger search
        if element == "#":
            # Search space

            # Part 2 : sub-rectangle 
            for m in range(n_rows-i):
                for l in range(n_cols-j):
                    if m == l == 0:
                        continue
                    if array[i + m, j + l] == "#":

                        # We have two sides so we got a candidate square
                        # Based on side length, check other two coordinates
                        # First edge is i, j
                        # Second edge is i + m, j + l
                        # Two options for the other two edges
                        # Either 
                        # 0, 1
                        # 1, 4
                        # 3, 0
                        # 4, 3
                        edge_2 = (l + i, -m + j)
                        edge_3 = (m + l + i, l - m + j)

                        # Check for boundaries
                        if l + m + i >= n_rows:
                            continue

                        if j - m < 0:
                            continue
                        if l - m + j < 0:
                            continue

                        if array[edge_2[0], edge_2[1]] == "#" \
                        and array[edge_3[0], edge_3[1]] == "#":
                            edges = [(i, j), (i + m, j + l), edge_2, edge_3]
                            edges = sorted(edges, key = lambda edge: (edge[0], edge[1]))
                            if edges not in squares_dict:
                                squares_dict.append(edges)
                                n_squares += 1


print(f"Part 2: {n_squares}")
# print(squares_dict)