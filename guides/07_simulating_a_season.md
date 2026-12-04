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

**Setup.** This box imports the libraries and loads the frozen games. It shows nothing. You do not change it. It does not replay the schedule.

**Introduction.** This is the text titled "Simulating a season." For each game, draw a random number and give the home team the win when the draw is below that team's chance. Repeat the schedule. The chances come from the points model in lesson 5. Offense and defense are fit to the whole season, then every game on that same schedule is replayed. The spread of simulated wins is the luck around those strengths. It is not a forecast made before the season. Lesson 8 checks chances that use only earlier games. Each simulated game has a winner. The one tied NFL game counts as half a win for each team in the actual column.

**League.** This box only puts the league menu on the page. It starts at NBA. Changing the league changes where the model sliders start and which teams are in the menu below.

**Model and simulation sliders.** Imaginary games, the home bump, and the width of margins are the same three controls as lesson 5, with the same starting rules. Imaginary games starts at 10. The home bump starts at that league's average home margin. The width starts at the standard deviation of home margins. Simulated seasons starts at 80, and it runs from 20 to 200 in steps of 10. Random seed starts at 1, and it runs from 0 to 50. The three model sliders change the chances that get replayed. The season count and the seed change the draws, not those chances. The same seed repeats the same replays. A different seed draws a new set.

**Team.** This menu lists the teams in the league, and it starts at the first team. The histogram follows that team. Changing the league rebuilds the list.

**Replays.** This box fits offense and defense to the whole season, gives every game a home-win chance, and replays the schedule. The text gives the team's actual wins, the mean simulated wins, and the range that holds 80% of the replays, from the 10th percentile to the 90th. The bars are how many simulated seasons ended at each win total. The orange line is the actual win total. A wide chart means the schedule still had room for luck at these chances. A narrow chart means the chances were already extreme, so most replays land in the same place. Change the margin width or the imaginary-game count and that width can move. The table lists every team: actual wins, mean simulated wins, and those two percentiles, sorted by actual wins. The mean is a replay of this schedule, not a forecast made before the season. The actual total can sit away from it, including outside the 10th-to-90th range.

**What to notice.** The simulated mean is a typical win total for these ratings on this schedule. Some actual totals sit near it. Some sit outside the 10th-to-90th range. That range is how many wins this strength might have produced on another roll. Change the seed. The percentiles should stay in the same neighborhood. If they jump around, raise the number of simulated seasons.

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
