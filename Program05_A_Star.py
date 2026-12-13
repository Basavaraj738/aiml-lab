# Program 5: A* search f(n) = g(n) + h(n), compared with BFS and Best First (GPS Navigation)
import heapq
import pandas as pd

df = pd.read_csv("city_roads_Q5.csv")            # place1, place2, km, lat1, lon1, lat2, lon2
pos, g = {}, {}
for r in df.itertuples():
    pos[r.place1], pos[r.place2] = (r.lat1, r.lon1), (r.lat2, r.lon2)
    g.setdefault(r.place1, {})[r.place2] = r.km
    g.setdefault(r.place2, {})[r.place1] = r.km

print("Locations:", ", ".join(pos))
start = input("Start: ").strip()
goal = input("Destination: ").strip()
if start not in pos or goal not in pos:
    raise SystemExit("Invalid location")

def h(n):                                        # estimated remaining distance (km)
    return (((pos[n][0] - pos[goal][0]) * 111) ** 2 +
            ((pos[n][1] - pos[goal][1]) * 108) ** 2) ** 0.5

def search(kind):
    pq, closed = [(0, 0, [start])], []           # (priority, cost so far, path)
    while pq:
        p, cost, path = heapq.heappop(pq)
        node = path[-1]
        if node in closed:
            continue
        closed.append(node)
        if node == goal:
            return path, cost, len(closed)
        for n, d in g[node].items():
            if n not in closed:
                new = cost + d                   # g(n) = real cost so far
                f = {"A*": new + h(n),           # A*: g + h
                     "Best First": h(n),         # Best First: h only
                     "BFS": len(path)}[kind]     # BFS: number of steps
                heapq.heappush(pq, (f, new, path + [n]))
    return None

for kind in ["A*", "Best First", "BFS"]:
    result = search(kind)
    if result is None:
        print(kind, ": No route found")
    else:
        path, cost, count = result
        print(f"{kind:10}:", " -> ".join(path), f"| {cost:.1f} km | nodes expanded = {count}")
