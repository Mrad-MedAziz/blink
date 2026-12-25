# BLINK: can an adversary exploit a robot's intermittent sensing?

A robot can save energy by looking around only from time to time. Between two looks it is blind. If someone can guess when the next look will come, they can push the robot while it cannot see, and send it into an obstacle.

I started this project after wondering how a ninja robot could move in the shadows. The question became: **how much does predictable timing cost the robot, and does random timing fix it?**

[![A robot in a server room, with a blue ghost at the place where it thinks it is. Click to watch the video.](figures/video.jpg)](https://mrad-medaziz.github.io/#blink)

*Click the picture to watch the 2-minute film and try pushing the robot yourself. The film explains the idea in a 3D scene; the results below come from the separate 2D simulation.*

This is work in progress, in a 2D simulation only.

There is also a [two-minute film of the idea](https://mrad-medaziz.github.io/projects/blink/simulation.mp4). It is an illustration, not the experiment or its data.

## The setup

The robot crosses a room with 2, 3 or 4 crates. The adversary can push it at most once between two looks. It always knows where the robot and the crates are, and it knows the robot's timing rule. With random timing, it does not know when the next look will come.

I compare three timing rules, tuned so that the robot looks about equally often (0.37 to 0.38 looks per second in the games against the 25% adversary below):

- **Fixed:** the time between looks is always the same, 2.5 seconds.
- **Uniform:** the time is drawn at random between 0.7 and 4.7 seconds.
- **Memoryless:** the chance of looking in the next moment is always the same, however long the robot has been blind. The average is 3 seconds.

Each adversary has a risk limit: the highest chance of being seen that it accepts for each push. 0% never takes a risk, 100% always pushes when it has an opportunity. If a look starts within 0.7 seconds after a push, the adversary is caught and stops pushing for the rest of the game. The collision may already have happened.

A collision is counted each time the robot starts touching a crate, so one push can cause more than one.

## Results so far

Average collisions per game. Each number comes from 90 games (30 rooms, 3 crate counts).

| Timing | 0% risk | 25% risk | 50% risk | 100% risk |
|---|---|---|---|---|
| Fixed | 2.66 | 2.66 | 2.66 | 2.36 |
| Uniform | 0.16 | 2.31 | 2.31 | 2.31 |
| Memoryless | 0.17 | 2.01 | 2.01 | 2.01 |

![Average collisions per game for each timing rule and risk limit](figures/collisions.png)

- **These two random rules completely stop an adversary that refuses any risk.** With fixed timing it can be certain that it will not be seen. With these two rules it never could, so it never pushed. The 0.16 and 0.17 that remain are small contacts that also happen with no adversary at all.
- **Being random is not enough.** I also tried varying the time by only 0.5 seconds around 2.5 seconds: the same adversary still caused 2.63 collisions per game. There must be no moment when a look is impossible.
- **Against the 25% adversary, memoryless timing gives 0.64 fewer collisions per game than fixed timing** (about 24% fewer). The 95% interval is 0.34 to 0.97, obtained by resampling the 30 rooms, because the three games in a room share the same random timing. Memoryless was better in 19 rooms, equal in 8 and worse in 3. This adversary was caught in 42% of the memoryless games and never with fixed timing.

## Limits

- Being caught ends the attack, so part of the memoryless advantage may come from that rule. I have not yet tested an adversary that continues after being caught.
- Fewer collisions did not clearly mean less time stuck against crates: 0.37 seconds less per game against the 25% adversary, with a 95% interval from 0.30 more to 1.01 less. Games also lasted about 1 second longer with memoryless timing.
- With memoryless timing, the risk of being seen is always about 21%, so the 25%, 50% and 100% adversaries behave identically. For uniform timing, the three equal averages are a coincidence: the games are not all the same.
- The 25% result depends on the settings, because 21% is just under the limit. In another run with slightly more frequent looks (every 2.4 seconds on average), the risk passed 25% and this adversary never pushed.
- I also ran a rule that adapts to how close the robot is to the crates. It did about as badly as fixed timing (2.33 to 2.64 collisions per game) and is not in the table.
- Memoryless timing is not clearly better than uniform timing, and its advantage over fixed timing is not clear against the 100% adversary.
- I chose the 25% adversary for the main comparison after seeing the table, which is why all four are shown.
- The 0% result comes partly from how that adversary is defined.
- The adversary is given the timing rule and the times of past looks. It does not learn them yet.

## Related work

The main effect is expected from earlier work on attackers who time their moves. What this project adds is a small simulation where the robot's own sensing is intermittent and the cost is a collision.

- [Lin (2022), *Optimal Patrol of a Perimeter*](https://arxiv.org/abs/1905.03600): fixed intervals between patrols are generally not optimal when the attacker can watch them pass. Memoryless timing prevents the attacker from learning from the past, but it is not always the best choice either.
- [van Dijk, Juels, Oprea and Rivest (2013), *FlipIt: The Game of "Stealthy Takeover"*](https://doi.org/10.1007/s00145-012-9134-5): in this security game, periodic defence is a poor choice against an attacker who learns when the defender last moved, unless the defender moves very fast. Against exponential (memoryless) timing, knowing this gives no advantage.
- [Duan, George and Bullo (2020), *Markov Chains With Maximum Return Time Entropy for Robotic Surveillance*](https://arxiv.org/abs/1803.07705): robot patrols designed to have unpredictable return times. In their simulations with a rational intruder, they did better than several existing patrol strategies.

## Next

Train an adversary that learns the timing from past games, instead of being told the rule.

## Code

- `analysis/compare_robots.py`: the results table
- `analysis/margin.py`: the room-by-room comparison and its 95% interval
- `analysis/plot.py`: the graph (needs matplotlib)

Run them from the root of the repository:

```bash
python3 analysis/compare_robots.py
python3 analysis/margin.py
python3 analysis/plot.py
```
