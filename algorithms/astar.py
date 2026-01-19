import heapq

def astar(maze, start, goal, rows, cols):
    heap = []
    heapq.heappush(heap, (0 + heuristic(start, goal), 0, start))
    visited = set()
    parent = {}
    cost_so_far = {tuple(start): 0}

    directions = [(1,0), (-1,0), (0,1), (0,-1)]

    while heap:
        _, cost, current = heapq.heappop(heap)
        current = list(current)
        if tuple(current) in visited:
            continue
        visited.add(tuple(current))

        if current == goal:
            break

        for dx, dy in directions:
            nx, ny = current[0]+dx, current[1]+dy
            if 0 <= nx < rows and 0 <= ny < cols and maze[nx][ny]==0:
                new_cost = cost_so_far[tuple(current)] + 1
                if (nx, ny) not in cost_so_far or new_cost < cost_so_far[(nx, ny)]:
                    cost_so_far[(nx, ny)] = new_cost
                    priority = new_cost + heuristic([nx, ny], goal)
                    heapq.heappush(heap, (priority, new_cost, [nx, ny]))
                    parent[(nx, ny)] = tuple(current)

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

def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])
