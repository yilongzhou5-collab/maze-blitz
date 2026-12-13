import sys
from collections import deque

def solve_one(grid, R, C):
    start = end = None
    for r in range(R):
        row = grid[r]
        if 'S' in row: start = (r, row.index('S'))
        if 'E' in row: end = (r, row.index('E'))
    if start is None or end is None: return -1
    dist = [[-1]*C for _ in range(R)]
    dq = deque([start])
    dist[start[0]][start[1]] = 0
    while dq:
        r, c = dq.popleft()
        d = dist[r][c] + 1
        for nr, nc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
            if 0 <= nr < R and 0 <= nc < C and dist[nr][nc] < 0 and grid[nr][nc] != '#':
                if (nr, nc) == end: return d
                dist[nr][nc] = d
                dq.append((nr, nc))
    return -1

def main():
    data = sys.stdin.read().splitlines()
    if not data: return
    it = iter(data)
    T = int(next(it).strip())
    out = []
    for _ in range(T):
        R, C = map(int, next(it).split())
        grid = [next(it).rstrip('\n') for _ in range(R)]
        out.append(str(solve_one(grid, R, C)))
    sys.stdout.write('\n'.join(out))

if __name__ == '__main__':
    main()
