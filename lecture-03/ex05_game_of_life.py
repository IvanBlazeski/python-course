import time

SIZE = 20
GENERATIONS = 40
DELAY = 0.2


def empty_grid():
    return [[0] * SIZE for _ in range(SIZE)]


def place_glider(grid):
    for row, col in [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)]:
        grid[row][col] = 1


def count_neighbours(grid, row, col):
    total = 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue                  # skip the cell itself
            r = (row + dr) % SIZE         # wrap around the edges
            c = (col + dc) % SIZE
            total += grid[r][c]
    return total


def next_generation(grid):
    new = empty_grid()
    for row in range(SIZE):
        for col in range(SIZE):
            n = count_neighbours(grid, row, col)
            alive = grid[row][col] == 1
            if alive and n in (2, 3):
                new[row][col] = 1         # survives
            elif not alive and n == 3:
                new[row][col] = 1         # is born
    return new


def show(grid, generation):
    print("\033[H\033[J", end="")         # clear the terminal
    print(f"Generation {generation}")
    for row in grid:
        print("".join("#" if cell else "." for cell in row))


grid = empty_grid()
place_glider(grid)

for generation in range(GENERATIONS):
    show(grid, generation)
    grid = next_generation(grid)
    time.sleep(DELAY)