import csv

import matplotlib
matplotlib.use("Agg") 
import matplotlib.pyplot as plt

robots = {
    "fixed": ["data/exp3_c2_a/summary.csv", "data/exp3_c2_b/summary.csv",
              "data/exp3_c3_a/summary.csv", "data/exp3_c3_b/summary.csv",
              "data/exp3_c4_a/summary.csv", "data/exp3_c4_b/summary.csv"],
    "uniform": ["data/exp3eq_c2/summary.csv", "data/exp3eq_c3/summary.csv", "data/exp3eq_c4/summary.csv"],
    "memoryless": ["data/exp4eq_c2/summary.csv", "data/exp4eq_c3/summary.csv", "data/exp4eq_c4/summary.csv"],
}
colors = {"fixed": "#257de0", "uniform": "#f47230", "memoryless": "#00b894"}
risks = ["0", "0.25", "0.5", "1"]


def mean_crashes(robot, risk):
    crashes = []
    for file in robots[robot]:
        with open(file) as f:
            for row in csv.DictReader(f):
                if row["schedule"] == robot and row["pushes"] == "1" and row["risk"] == risk:
                    crashes.append(int(row["n_crashes"]))
    return sum(crashes) / len(crashes)


fig, ax = plt.subplots(figsize=(8, 4.5))

for i, robot in enumerate(robots):
    means = [mean_crashes(robot, risk) for risk in risks]
    positions = [x + (i - 1) * 0.25 for x in range(len(risks))]
    bars = ax.bar(positions, means, width=0.23, color=colors[robot], label=robot.capitalize())
    ax.bar_label(bars, fmt="%.2f", padding=2, fontsize=9, color="#191919")

ax.set_xticks(range(len(risks)), ["0%", "25%", "50%", "100%"])
ax.set_xlabel("Highest risk of being seen that the adversary accepts", color="#666666")
ax.set_ylabel("Average collisions per game", color="#666666")
ax.set_ylim(0, 3)
ax.set_title("These random rules stop only the adversary that refuses any risk",
             loc="left", pad=34, fontweight="bold", color="#191919")
ax.legend(title=None, ncols=3, frameon=False, loc="lower left", bbox_to_anchor=(-0.01, 1.0))
ax.grid(axis="y", color="#e6e6e6", linewidth=0.8)
ax.set_axisbelow(True)
ax.spines[["top", "right", "left"]].set_visible(False)
ax.tick_params(length=0, colors="#666666")

fig.savefig("figures/collisions.png", dpi=200, bbox_inches="tight")
