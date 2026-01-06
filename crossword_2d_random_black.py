import random

# ==============================
# CONFIGURATION
# ==============================
ROWS = 17
COLS = 17

BLACK_DENSITY = 0.18     # ~18% black cells (typical crossword)
USE_FIXED_SEED = False   # True → same grid every run (for debugging)
RANDOM_SEED = 42


# ==============================
# RANDOM SEED (OPTIONAL)
# ==============================
if USE_FIXED_SEED:
    random.seed(RANDOM_SEED)
else:
    random.seed()


# ==============================
# GRID INITIALIZATION
# ==============================
grid = [['Y' for _ in range(COLS)] for _ in range(ROWS)]


def generate_random_black_cells(grid, density):
    for r in range(ROWS):
        for c in range(COLS):
            # Keep center cell white (common crossword convention)
            if (r, c) == (ROWS // 2, COLS // 2):
                continue

            if random.random() < density:
                grid[r][c] = 'X'


generate_random_black_cells(grid, BLACK_DENSITY)


# ==============================
# PRINT HELPERS
# ==============================
def print_grid(grid):
    for row in grid:
        print(' '.join(row))
    print()


def print_numbered_grid(grid, numbers):
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] == 'X':
                print('XX', end=' ')
            else:
                print(f"{numbers[r][c]:02}", end=' ')
        print()
    print()


# ==============================
# START DETECTION (2D)
# ==============================
def is_across_start_2d(grid, r, c):
    if grid[r][c] != 'Y':
        return False

    if c == 0 or grid[r][c - 1] == 'X':
        if c + 1 < COLS and grid[r][c + 1] == 'Y':
            return True

    return False


def is_down_start_2d(grid, r, c):
    if grid[r][c] != 'Y':
        return False

    if r == 0 or grid[r - 1][c] == 'X':
        if r + 1 < ROWS and grid[r + 1][c] == 'Y':
            return True

    return False


# ==============================
# FIND ALL START CELLS
# ==============================
across_starts = []
down_starts = []

for r in range(ROWS):
    for c in range(COLS):
        if is_across_start_2d(grid, r, c):
            across_starts.append((r, c))
        if is_down_start_2d(grid, r, c):
            down_starts.append((r, c))

all_starts = across_starts + down_starts
unique_starts = list(set(all_starts))


# ==============================
# STANDARD NUMBERING (FIXED ORDER)
# ==============================
unique_starts.sort(key=lambda x: (x[0], x[1]))

numbering = {}
num = 1
for coord in unique_starts:
    numbering[coord] = num
    num += 1


# ==============================
# BUILD NUMBER GRID
# ==============================
numbers2d = [[0] * COLS for _ in range(ROWS)]

for (r, c), n in numbering.items():
    numbers2d[r][c] = n


# ==============================
# OUTPUT
# ==============================
print("\n--- RANDOM BLACK CELLS | STANDARD NUMBERING ---\n")

print("GRID:")
print_grid(grid)

print("NUMBERED GRID:")
print_numbered_grid(grid, numbers2d)
