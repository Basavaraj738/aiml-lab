# Program 7: Candidate Elimination (Student Eligibility Classification)
import pandas as pd

df = pd.read_csv("student_eligibility_Q7.csv")   # attributes..., Eligible (first row is a positive example)
attrs = list(df.columns[:-1])
values = [sorted(df[a].unique()) for a in attrs]

def covers(h, x):                                # does hypothesis h match example x ?
    return all(a == "?" or a == b for a, b in zip(h, x))

S = None                                           # Specific boundary
G = [["?"] * len(attrs)]                           # General boundary
for k, row in enumerate(df.itertuples(index=False), 1):
    x, label = list(row[:-1]), row[-1]
    if label == "Yes":                             # positive: generalise S, trim G
        G = [g for g in G if covers(g, x)]
        S = x if S is None else [s if s == v else "?" for s, v in zip(S, x)]
    else:                                          # negative: specialise G
        new = []
        for g in G:
            if not covers(g, x):
                 new.append(g)
                 continue
            for i in range(len(g)):
                 if g[i] == "?":
                     for v in values[i]:
                          h = g[:i] + [v] + g[i + 1:]
                          if v != x[i] and covers(h, S):
                              new.append(h)
        G = []
        for g in new:                              # keep only the most general, no duplicates
            if g not in G and not any(h != g and covers(h, g) for h in new):
                 G.append(g)
    print(f"Example {k}: {x} -> {label}")
    print("   S =", S)
    print("   G =", G)
