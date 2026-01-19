from collections import deque

def bfs(maze, start, goal, rows, cols):
    queue = deque([start])
    visited = set([tuple(start)])
    parent = {}

    directions = [(1,0), (-1,0), (0,1), (0,-1)]

    while queue:
        current = queue.popleft()
        if current == goal:
            break

        for dx, dy in directions:
            nx, ny = current[0]+dx, current[1]+dy
            if 0 <= nx < rows and 0 <= ny < cols and maze[nx][ny]==0 and (nx, ny) not in visited:
                visited.add((nx, ny))
                parent[(nx, ny)] = tuple(current)
                queue.append([nx, ny])

    path = reconstruct_path(parent, start, goal)
    return list(visited), path

def reconstruct_path(parent, start, goal):
    path = []
    cur = tuple(goal)
    while cur != tuple(start):
        path.append(list(cur))
        cur = parent.get(cur)
        if cur is None:
            return []
    path.append(start)
    path.reverse()
    return path
