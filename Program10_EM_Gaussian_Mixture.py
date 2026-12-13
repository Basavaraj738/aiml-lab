# Program 10: EM algorithm with Gaussian Mixture Model (Student Group Identification)
import numpy as np
import pandas as pd

x = pd.read_csv("student_marks_Q10.csv").average_marks.values         # unlabelled marks
K = int(input("Number of groups: ") or 3)

mean = np.linspace(x.min(), x.max(), K)            # starting guess
var = np.full(K, x.var())
w = np.full(K, 1 / K)

for _ in range(100):
    # E-step: probability of each student belonging to each group
    p = w * np.exp(-(x[:, None] - mean) ** 2 / (2 * var)) / np.sqrt(2 * np.pi * var)
    resp = p / p.sum(axis=1, keepdims=True)
    # M-step: update weight, mean and variance of each group
    n = resp.sum(axis=0)
    w = n / len(x)
    mean = (resp * x[:, None]).sum(axis=0) / n
    var = (resp * (x[:, None] - mean) ** 2).sum(axis=0) / n

order = np.argsort(mean)                         # lowest marks first
print("Learned groups (low -> high):")
for rank, k in enumerate(order, 1):
    print(f" Group {rank}: weight = {w[k]:.2f}, mean = {mean[k]:.1f}, std = {var[k] ** 0.5:.1f}, "
          f"students = {(resp.argmax(axis=1) == k).sum()}")
print("\nProbabilities of the first 5 students (Group 1, 2, 3 ...):")
for i in range(5):
    print(f" marks = {x[i]:5.1f} ->", resp[i][order].round(3))
