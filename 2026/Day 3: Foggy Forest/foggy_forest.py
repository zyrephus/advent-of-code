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

# Part 1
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

# Part 2
def get_squares_rotated(trees):
    squares = 0
    for p1 in trees:
        for p2 in trees:
            dy, dx = p2[0] - p1[0], p2[1] - p1[1]
            if dx > 0 and dy >= 0: # Include axis-aligned squares as well
                bottom_left = (p1[0] + dx, p1[1] - dy)
                bottom_right = (p2[0] + dx, p2[1] - dy)
                if bottom_left in trees and bottom_right in trees:
                    squares += 1

    return squares

trees, rows, cols = get_tree_info("input.txt")
squares = get_squares(trees, max(rows, cols))
squares_rotated = get_squares_rotated(trees)

print(squares)
print(squares_rotated)
