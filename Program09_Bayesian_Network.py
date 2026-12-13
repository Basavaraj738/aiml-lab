# Program 9: Bayesian network - Student Performance Prediction (Pass/Fail)
from itertools import product
import pandas as pd

df = pd.read_csv("student_performance_Q9.csv")
parents = ["Attendance", "StudyHours", "PrevPerformance", "Assignment"]
print("Network: " + ", ".join(parents) + " ---> Result")

p = {c: df[c].value_counts(normalize=True) for c in parents}                 # P(parent)
cpt = df.groupby(parents).Result.apply(lambda r: (r == "Pass").mean())       # P(Pass | parents)
for c in parents:
    print(f"P({c}) =", p[c].round(2).to_dict())
print("\nCPT P(Pass | Attendance, StudyHours, PrevPerformance, Assignment):")
print(cpt.round(2).head(6))

evidence = {}                                    # observed values typed by the user
for c in parents:
    v = input(f"{c} {sorted(p[c].index)} (Enter = unknown): ")
    if v:
        evidence[c] = v

num = den = 0
for combo in product(*[p[c].index for c in parents]):         # all parent combinations
    state = dict(zip(parents, combo))
    if any(state[c] != v for c, v in evidence.items()):       # must match the evidence
        continue
    w = 1
    for c in parents:
        w *= p[c][state[c]]                       # P(this combination)
    num += w * cpt[combo]
    den += w
print(f"\nEvidence: {evidence}")
print(f"P(Pass) = {num / den:.3f}     P(Fail) = {1 - num / den:.3f}")
