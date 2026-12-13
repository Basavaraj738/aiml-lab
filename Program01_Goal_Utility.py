# Program 1: Goal-based vs Utility-based agent (Smart Campus Navigation)
import pandas as pd

df = pd.read_csv("campus_edges_Q1.csv")               # place1, place2, distance_m, time_min, congestion
g = {}
for r in df.itertuples():                             # graph: g[a][b] = road details
    g.setdefault(r.place1, {})[r.place2] = r
    g.setdefault(r.place2, {})[r.place1] = r

print("Places:", ", ".join(g))
start = input("Start: ")
goal = input("Destination: ")
pref = int(input("Prefer 1-Distance 2-Time 3-Less crowd 4-Balanced: ") or 4)
if start not in g or goal not in g:
    raise SystemExit("Invalid place")
w = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)][pref - 1]       # weights

def utility(path):                               # utility = - total cost
    cost = 0
    for a, b in zip(path, path[1:]):
        e = g[a][b]
        cost += w[0] * e.distance_m / 100 + w[1] * e.time_min + w[2] * e.congestion
    return -cost

def goal_agent():                                     # goal-based: BFS, just reach the goal
    q, seen = [[start]], [start]
    while q:
        path = q.pop(0)
        if path[-1] == goal:
            return path
        for n in g[path[-1]]:
            if n not in seen:
                seen.append(n)
                q.append(path + [n])

def all_paths(path):                                  # every possible path to the goal
    if path[-1] == goal:
        return [path]
    found = []
    for n in g[path[-1]]:
        if n not in path:
            found += all_paths(path + [n])
    return found

gp = goal_agent()
up = max(all_paths([start]), key=utility)        # utility-based: best utility value
print("Goal-based   :", " -> ".join(gp), "| utility =", round(utility(gp), 1))
print("Utility-based:", " -> ".join(up), "| utility =", round(utility(up), 1))
