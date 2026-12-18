# Maze shortest path: level-by-level BFS on a wall-padded bytearray.
# Tricks that keep the inner loop tiny: the grid is copied into a frame of
# '#' cells, so neighbours are just pos-1/pos+1/pos-W/pos+W with no edge or
# wrap-around checks (the frame also stops row-end wrap); visited cells are
# overwritten with '#' in the copy, so one byte test rejects walls and
# visited alike; the queue is a plain list walked by index, one BFS level
# at a time, so distance is just the level number.
import os

WALL = 35  # '#'


def solve(rows):
    r_count = len(rows)
    c_count = len(rows[0])
    w = c_count + 2
    grid = bytearray(b"#" * (w * (r_count + 2)))
    start = goal = -1
    for r, row in enumerate(rows):
        base = (r + 1) * w + 1
        grid[base:base + c_count] = row
        s = row.find(83)  # 'S'
        if s >= 0:
            start = base + s
        e = row.find(69)  # 'E'
        if e >= 0:
            goal = base + e
    grid[start] = WALL
    queue = [start]
    head = 0
    dist = 0
    while head < len(queue):
        dist += 1
        level_end = len(queue)
        while head < level_end:
            pos = queue[head]
            head += 1
            for nb in (pos - 1, pos + 1, pos - w, pos + w):
                if nb == goal:
                    return dist
                if grid[nb] != WALL:
                    grid[nb] = WALL
                    queue.append(nb)
    return -1


def main():
    name = [f for f in os.listdir("/input") if f.endswith(".in")][0]
    data = open("/input/" + name, "rb").read()
    answers = []
    for block in data.strip(b"\n").split(b"\n\n"):
        if block:
            answers.append(str(solve(block.split(b"\n"))))
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write("\n".join(answers) + ("\n" if answers else ""))


main()
