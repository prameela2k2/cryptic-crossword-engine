ROWS = 17
COLS = 17
grid = [['Y' for _ in range(COLS)] for _ in range(ROWS)]

def print_grid(grid):
    for row in grid:
        print(' '.join(row))
    print()
    
black_cells = [
    # Row 0
    (0, 3), (0, 7), (0, 9), (0, 13),

    # Row 1
    (1, 5), (1, 11),

    # Row 2
    (2, 0), (2, 8), (2, 16),

    # Row 3
    (3, 3), (3, 13),

    # Row 4
    (4, 6), (4, 10),

    # Row 5
    (5, 1), (5, 15),

    # Row 6
    (6, 4), (6, 12),

    # Row 7
    (7, 7), (7, 9),

    # Row 8 (center row)
    (8, 8),

    # Row 9
    (9, 7), (9, 9),

    # Row 10
    (10, 4), (10, 12),

    # Row 11
    (11, 1), (11, 15),

    # Row 12
    (12, 6), (12, 10),

    # Row 13
    (13, 3), (13, 13),

    # Row 14
    (14, 0), (14, 8), (14, 16),

    # Row 15
    (15, 5), (15, 11),

    # Row 16
    (16, 3), (16, 7), (16, 9), (16, 13)
]


for r, c in black_cells:
    grid[r][c] = 'X'

print_grid(grid)

def is_across_start_2d(grid, r, c):
    if grid[r][c] != 'Y':
        return False

    if (c == 0 or grid[r][c - 1] == 'X'):
        if c + 1 < COLS and grid[r][c + 1] == 'Y':
            return True

    return False


def is_down_start_2d(grid, r, c):
    if grid[r][c] != 'Y':
        return False

    if (r == 0 or grid[r - 1][c] == 'X'):
        if r + 1 < ROWS and grid[r + 1][c] == 'Y':
            return True

    return False
def is_across_start_2d(grid, r, c):
    if grid[r][c] != 'Y':
        return False

    if (c == 0 or grid[r][c - 1] == 'X'):
        if c + 1 < COLS and grid[r][c + 1] == 'Y':
            return True

    return False


def is_down_start_2d(grid, r, c):
    if grid[r][c] != 'Y':
        return False

    if (r == 0 or grid[r - 1][c] == 'X'):
        if r + 1 < ROWS and grid[r + 1][c] == 'Y':
            return True

    return False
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

unique_starts.sort(key=lambda x: (x[0], x[1]))
numbering = {}
num = 1

for coord in unique_starts:
    numbering[coord] = num
    num += 1
numbers2d = [[0]*COLS for _ in range(ROWS)]

for (r, c), n in numbering.items():
    numbers2d[r][c] = n

def print_numbered_grid(grid, numbers):
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c] == 'X':
                print('XX', end=' ')
            else:
                print(f"{numbers[r][c]:02}", end=' ')
        print()
    print()

print_numbered_grid(grid, numbers2d)

