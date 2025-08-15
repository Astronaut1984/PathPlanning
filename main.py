import heapq as hq
import graphHandling as gh

# The Manhattan heuristic is used because movement is resiricted to 4 directions only (up, down, left, right)
def calc_heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])  # Manhattan heuristic

# Uses the A* Algorithm to find the path, the A* Algorithm is used as it is the fastest path
# finding algorithm, and because the graph has no negative edges.
# The bidirectional A* could be used for a faster time, but since the grid size is only 50 * 50 here,
# unidirectional A* is sufficient
def find_path(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    open_set = []
    hq.heappush(open_set, (0, start))  # (f_score, position)

    came_from = {}  # parent nodes
    g_score = {start: 0}

    while open_set:
        ignore, current = hq.heappop(open_set) 

        if current == goal:
            return make_path(came_from, current)

        for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:  # 4-directional
            neighbor = (current[0] + dx, current[1] + dy)

            if 0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols:
                if grid[neighbor[0]][neighbor[1]] == 1: # Neighbor is an obstacle
                    continue 

                next_neighbor_g_score = g_score[current] + 1

                if neighbor not in g_score or next_neighbor_g_score < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = next_neighbor_g_score
                    f_score = next_neighbor_g_score + calc_heuristic(neighbor, goal)
                    hq.heappush(open_set, (f_score, neighbor))

    return []  # unreachable goal

# makes the path by tracing from goal to start, then reversing the path
def make_path(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    return path[::-1]  # Reverse path

########################################################################################################
#   Keep in mind that only one screen can be active at a time. Thank you
########################################################################################################


gh.pg.init()

screen = gh.pg.display.set_mode((600, 600))
gh.pg.display.set_caption("Grid with no obstacles")

grid1 = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
]

start1 = (0, 0)
goal1 = (4, 4)
path = find_path(grid1, start1, goal1)

print("No obstacles: ", path)

gv = gh.grid_visualizer(grid1, screen)
gv.draw_path(path)

gh.pg.display.flip()

running = True

while running:
    for event in gh.pg.event.get():
            if event.type == gh.pg.QUIT:
                running = False

gh.pg.quit()


grid2 = [
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0]
]

screen = gh.pg.display.set_mode((600, 600))
gh.pg.display.set_caption("Grid with obstacles")

start = (0, 0)
end = (4, 4)
path = find_path(grid2, start, end)

print("No path test", path)

gv = gh.grid_visualizer(grid2, screen)
gv.draw_path(path)

gh.pg.display.flip()

running = True

while running:
    for event in gh.pg.event.get():
            if event.type == gh.pg.QUIT:
                running = False

gh.pg.quit()

grid3 = [
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 1, 0, 0]
]

screen = gh.pg.display.set_mode((600, 600))
gh.pg.display.set_caption("No path test")

start = (0, 0)
end = (4, 4)
path = find_path(grid3, start, end)

print("No path test", path)

gv = gh.grid_visualizer(grid3, screen)
gv.draw_path(path)

gh.pg.display.flip()

running = True

while running:
    for event in gh.pg.event.get():
            if event.type == gh.pg.QUIT:
                running = False

gh.pg.quit()


screen = gh.pg.display.set_mode((600, 600))
gh.pg.display.set_caption("7 * 7 map test")

grid4 = [
    [1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1]
]

start = (1, 1)
end = (3, 3)
path = find_path(grid4, start, end)

print("7 * 7 Grid test: ", path)

gv = gh.grid_visualizer(grid4, screen)
gv.draw_path(path)

gh.pg.display.flip()

running = True

while running:
    for event in gh.pg.event.get():
            if event.type == gh.pg.QUIT:
                running = False

gh.pg.quit()

screen = gh.pg.display.set_mode((600, 600))
gh.pg.display.set_caption("Large Grid test")

grid5 = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

start = (1, 1)
end = (13, 13)
path = find_path(grid5, start, end)

print("Grid test: ", path)

gv = gh.grid_visualizer(grid5, screen)
gv.draw_path(path)

gh.pg.display.flip()

running = True

while running:
    for event in gh.pg.event.get():
            if event.type == gh.pg.QUIT:
                running = False

gh.pg.quit()