# Program 4: Best First Search with priority queue (Emergency Hospital Selection)
import heapq
import pandas as pd

df = pd.read_csv("emergency_map_Q4.csv")         # location, type, beds, heuristic_km, neighbours
h = dict(zip(df.location, df.heuristic_km))      # heuristic = estimated distance to a hospital
g = {r.location: r.neighbours.split("|") for r in df.itertuples()}
hospitals = [r.location for r in df.itertuples()
             if r.type == "Hospital" and r.beds > 0]          # only hospitals with free beds

print("Locations:", ", ".join(g))
start = input("Patient location: ")
if start not in g:
    raise SystemExit("Invalid location")

pq, seen = [(h[start], start, [start])], []      # priority queue ordered by h
while pq:
    hv, node, path = heapq.heappop(pq)           # smallest h first
    if node in seen:
        continue
    seen.append(node)
    print("Selected:", node, "h =", hv)
    if node in hospitals:
        print("Hospital:", node)
        print("Path:", " -> ".join(path))
        break
    for n in g[node]:
        if n not in seen:
            heapq.heappush(pq, (h[n], n, path + [n]))
else:
    print("No available hospital reachable")
