# Lesson 7. Simulating a season

## What you will learn

You will turn game chances into season records. For each game, draw a random number and give the home team the win when the draw is below the home team's chance. Repeat the whole schedule many times.

The chances come from the points model in lesson 5. Offense and defense are fit to the whole season, then every game on that same schedule is replayed. The spread of simulated wins is the luck around those strengths. It is not a forecast made before the season. Lesson 8 checks chances that use only earlier games.

## How to open this lesson

From the repository root, open the lesson in the editor so the code stays visible:

```bash
marimo edit lessons/07_simulating_a_season.py
```

## Walkthrough

1. **Pick a league and the model sliders.** Imaginary games, home bump, and width of margins are the same three controls as lesson 5. They change the game chances that get replayed.

2. **Set how many seasons, and the seed.** Simulated seasons starts at 80. Random seed starts at 1. The seed picks the random draws. The same seed repeats the same replays. A different seed draws a new set.

3. **Pick a team and read the histogram.** The bars are how many simulated seasons ended at each win total for that team. The orange line is the team's actual wins in the snapshot. The text gives the mean simulated wins and the range that holds 80% of the replays, from the 10th percentile to the 90th.

4. **Read the league table.** Each team has actual wins, mean simulated wins, and those two percentiles. The mean is a typical total for these ratings on this schedule. It is a replay, not a forecast made before the season, and the actual total can sit away from it, including outside the 10th-to-90th range. That range is how many wins this strength might have produced on another roll of the same schedule.

5. **Change the seed, then add seasons.** Change the seed. The percentiles should stay in the same neighborhood. If they jump around, raise the number of simulated seasons.

6. **Finish with What to notice.** A wide histogram means the schedule still had room for luck at these chances. A narrow one means the chances were already extreme, so most replays land in the same place.

## Check yourself

1. The ratings were fit to this same season. What is the simulated mean, and what can the actual win total still do?
2. What does the gap between the 10th and 90th percentile describe?
3. What does the random seed change?

Try these before you open the answers.

<details>
<summary>Answers</summary>

1. The simulated mean is a typical win total for these ratings on this schedule. It is a replay of the season, not a forecast made before the games. The actual total can still sit away from that mean, including outside the 10th-to-90th range.
2. It is the spread of win totals around that strength: how many wins this strength might have produced on another roll of the same schedule. The lesson calls that spread the luck around those strengths.
3. The seed picks the random draws. The same seed repeats the same replays. A different seed draws a new set.

</details>

Next: [Lesson 8. Checking a model](08_checking_a_model.md).
