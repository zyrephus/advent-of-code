# Part 1
def get_tree_info(input_path: str):
    trees = set()
    rows = cols = 0

    with open(input_path) as file:
        grid  = file.read().splitlines()

    rows = len(grid)
    cols = len(grid[0])
    for i, line in enumerate(grid):
        for j, land in enumerate(line):
            if land == '#':
                trees.add((i, j))

    return (trees, rows, cols)

def get_squares(trees: set, max_length):
    squares = 0
    for i, j in trees:
        for length in range(1, max_length):
            top_right = (i + length, j)
            bottom_left = (i, j + length)
            bottom_right = (i + length, j + length)
            if top_right in trees and bottom_left in trees and bottom_right in trees:
                squares += 1

    return squares

trees, rows, cols = get_tree_info("input.txt")
squares = get_squares(trees, max(rows, cols))

print(squares)