direction = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def dfs(r, c, visited, obs, rows, cols):
    if r < 0 or c < 0 or r >= rows or c >= cols or (r,c) in obs or visited[r][c] == 1:
        return False
    if r == rows-1 and c == cols-1:
        return True
    visited[r][c] = 1
    for (i, j) in direction:
        temp = dfs(r+i, c+j, visited, obs, rows, cols)
        if temp:
            return True

    return False

def reach(rows, cols, obs):
    visited = [[0 for _ in range(cols)] for _ in range(rows)]
    return dfs(0, 0, visited, set(obs), rows, cols)