# Program 2: BFS - visited nodes and shortest path (Shortest Route in a Campus)
import pandas as pd

df = pd.read_csv("campus_walkways_Q2.csv")        # place1, place2
g = {}
for a, b in zip(df.place1, df.place2):            # graph as adjacency list
    g.setdefault(a, []).append(b)
    g.setdefault(b, []).append(a)

print("Places:", ", ".join(g))
start = input("Classroom/Building: ")
goal = input("Destination: ")
if start not in g or goal not in g:
    raise SystemExit("Invalid place")

q, parent, visited = [start], {start: None}, []
while q:
    node = q.pop(0)                               # queue: first in, first out
    visited.append(node)
    if node == goal:
        break
    for n in g[node]:
        if n not in parent:
            parent[n] = node
            q.append(n)

path, node = [], goal                             # walk back from goal to start
while node:
    path.insert(0, node)
    node = parent[node]
print("Visited nodes:", " -> ".join(visited))
print("Shortest path:", " -> ".join(path))
print("Minimum steps:", len(path) - 1)
