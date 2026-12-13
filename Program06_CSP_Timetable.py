# Program 6: CSP with backtracking (College Examination Timetable)
import pandas as pd
from itertools import combinations

enrol = pd.read_csv("exam_enrolments_Q6.csv")     # student, subject
SLOTS = int(input("Number of time slots: ") or 6)
rooms = input("Rooms as name:capacity,... : ") or "Hall A:100,Hall B:60,Hall C:55"
cap = {r.split(":")[0]: int(r.split(":")[1]) for r in rooms.split(",")}

subjects = sorted(enrol.subject.unique())        # VARIABLES : the subjects
size = enrol.groupby("subject").size()           # students in each subject
clash = {s: set() for s in subjects}             # subjects having a common student
for _, subs in enrol.groupby("student").subject:
    for a, b in combinations(subs, 2):
        clash[a].add(b)
        clash[b].add(a)

print("Variables :", len(subjects), "subjects")
print("Domain     : (slot 1-%d, room) -> %d choices each" % (SLOTS, SLOTS * len(cap)))
print("Constraints: 1) common student -> different slots")
print("             2) one exam per room per slot 3) students <= room capacity")

plan = {}
def ok(sub, slot, room):
    if size[sub] > cap[room]:                    # room capacity
        return False
    for other, (s, r) in plan.items():
        if s == slot and (r == room or other in clash[sub]):
            return False
    return True

def solve(i):                                         # backtracking
    if i == len(subjects):
        return True
    sub = subjects[i]
    for slot in range(1, SLOTS + 1):
        for room in cap:
            if ok(sub, slot, room):
                 plan[sub] = (slot, room)
                 if solve(i + 1):
                     return True
                 del plan[sub]                        # undo and try next
    return False

if solve(0):
    for sub, (slot, room) in sorted(plan.items(), key=lambda x: x[1]):
        print(f"Slot {slot} | {room} | {sub} ({size[sub]} students)")
else:
    print("No valid timetable")
