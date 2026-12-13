# Program 3: DFS traversal order (Computer Network Exploration)
import pandas as pd

df = pd.read_csv("network_Q3.csv")               # computer1, computer2
g = {}
for a, b in zip(df.computer1, df.computer2):
    g.setdefault(a, []).append(b)
    g.setdefault(b, []).append(a)

print("Computers:", ", ".join(g))
start = input("Start computer: ")
if start not in g:
    raise SystemExit("Invalid computer")

def dfs(node):                                   # recursive DFS
    order.append(node)
    for n in g[node]:
        if n not in order:
            dfs(n)

order = []
dfs(start)
print("Recursive DFS :", " -> ".join(order))

stack, order2 = [start], []                      # stack-based DFS
while stack:
    node = stack.pop()                           # stack: last in, first out
    if node not in order2:
        order2.append(node)
        stack += list(reversed(g[node]))
print("Stack DFS     :", " -> ".join(order2))
print("Not reachable :", [c for c in g if c not in order])
