import csv

robots = {
    "memoryless": ["data/exp4eq_c2/summary.csv", "data/exp4eq_c3/summary.csv","data/exp4eq_c4/summary.csv"],
    "uniform": ["data/exp3eq_c2/summary.csv", "data/exp3eq_c3/summary.csv", "data/exp3eq_c4/summary.csv"],
    "fixed": ["data/exp3_c2_a/summary.csv", "data/exp3_c2_b/summary.csv",
              "data/exp3_c3_a/summary.csv", "data/exp3_c3_b/summary.csv",
              "data/exp3_c4_a/summary.csv", "data/exp3_c4_b/summary.csv"],
}

def calculate_mean_robot (robot):
    total = {"0": 0, "0.25": 0, "0.5" : 0, "1" : 0}
    count = {"0": 0, "0.25": 0, "0.5" : 0, "1" : 0}
    for file in robots[robot]:
        with open(file) as f:
            rows = list(csv.DictReader(f))
            for row in rows:
                if row["pushes"] == "1" and row["schedule"] == robot :
                    c = row["risk"]
                    total[c] += int(row["n_crashes"])
                    count[c] += 1

    for c in total:
        print(robot, c, total[c] / count[c], count[c])

for robot in robots :
    calculate_mean_robot(robot)
                                           