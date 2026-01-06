ROWS = 17
COLS = 17
TOTAL = ROWS * COLS

# Y = white, X = black
black_cells = [
    (0, 3), (0, 7), (0, 9), (0, 13),
    (1, 5), (1, 11),
    (2, 0), (2, 8), (2, 16),
    (3, 3), (3, 13),
    (4, 6), (4, 10),
    (5, 1), (5, 15),
    (6, 4), (6, 12),
    (7, 7), (7, 9),
    (8, 8),
    (9, 7), (9, 9),
    (10, 4), (10, 12),
    (11, 1), (11, 15),
    (12, 6), (12, 10),
    (13, 3), (13, 13),
    (14, 0), (14, 8), (14, 16),
    (15, 5), (15, 11),
    (16, 3), (16, 7), (16, 9), (16, 13)
]
grid2d = [['Y' for _ in range(COLS)] for _ in range(ROWS)]

for r, c in black_cells:
    grid2d[r][c] = 'X'
grid1d = []

for r in range(ROWS):
    for c in range(COLS):
        grid1d.append(grid2d[r][c])
def to_index(r, c):
    return r * COLS + c

def to_row_col(i):
    return i // COLS, i % COLS
def is_across_start_1d(grid, i):
    if grid[i] != 'Y':
        return False

    # left edge or black
    if i % COLS == 0 or grid[i - 1] == 'X':
        # right exists and is white
        if i + 1 < TOTAL and grid[i + 1] == 'Y':
            return True

    return False
def is_down_start_1d(grid, i):
    if grid[i] != 'Y':
        return False

    # top row or black above
    if i < COLS or grid[i - COLS] == 'X':
        # below exists and is white
        if i + COLS < TOTAL and grid[i + COLS] == 'Y':
            return True

    return False
across_starts = []
down_starts = []

for i in range(TOTAL):
    r, c = to_row_col(i)

    if is_across_start_1d(grid1d, i):
        across_starts.append((r, c))

    if is_down_start_1d(grid1d, i):
        down_starts.append((r, c))
all_starts = across_starts + down_starts

unique_starts = list(set(all_starts))

unique_starts.sort(key=lambda x: (x[0], x[1]))
numbering = {}
num = 1

for coord in unique_starts:
    numbering[coord] = num
    num += 1
numbers1d = [0] * TOTAL

for (r, c), n in numbering.items():
    i = to_index(r, c)
    numbers1d[i] = n
for r in range(ROWS):
    for c in range(COLS):
        i = to_index(r, c)
        if grid2d[r][c] == 'X':
            print('XX', end=' ')
        else:
            print(f"{numbers1d[i]:02}", end=' ')
    print()
