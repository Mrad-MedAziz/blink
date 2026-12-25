import csv
import random

robots = {
    "memoryless": ["data/exp4eq_c2/summary.csv", "data/exp4eq_c3/summary.csv","data/exp4eq_c4/summary.csv"],
    "uniform": ["data/exp3eq_c2/summary.csv", "data/exp3eq_c3/summary.csv", "data/exp3eq_c4/summary.csv"],
    "fixed": ["data/exp3_c2_a/summary.csv", "data/exp3_c2_b/summary.csv",
              "data/exp3_c3_a/summary.csv", "data/exp3_c3_b/summary.csv",
              "data/exp3_c4_a/summary.csv", "data/exp3_c4_b/summary.csv"],
}

difference = []

def mean_crashes_room(robot, room):
    total = 0
    count = 0
    for file in robots[robot]:
        with open(file) as f:
            for row in csv.DictReader(f):
                if (row["schedule"] == robot and row["seed"] == str(room)
                        and row["pushes"] == "1" and row["risk"] == "0.25"):
                    total += int(row["n_crashes"])
                    count += 1
    return total / count, count

for i in range (1, 31):
    difference.append((mean_crashes_room("fixed", i) [0] - mean_crashes_room("memoryless", i)[0]))

for i in range (30):
    print ("Room's number : ",i + 1)
    print (difference[i])

better = sum(d > 0 for d in difference)
equal = sum(d == 0 for d in difference)
worse = sum(d < 0 for d in difference)
print("mean difference", sum(difference) / len(difference))
print("better", better, "equal", equal, "worse", worse)

random.seed(0)
averages = []
for i in range(10000):
    sample = random.choices(difference, k=len(difference))
    averages.append(sum(sample) / len(sample))
averages.sort()
print("95% range", averages[250], averages[9749])
