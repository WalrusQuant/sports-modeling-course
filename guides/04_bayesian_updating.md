# Lesson 4. Bayesian updating

## What you will learn

You will learn why a raw win rate after a few games is a shaky estimate, and how a prior pulls that rate toward one half. The prior here is a number of imaginary wins and the same number of imaginary losses.

```text
posterior = (a + w) / (2a + w + l)
```

a is the imaginary wins, and also the imaginary losses. w is real wins. l is real losses. A tie counts as half a win and half a loss.

## How to open this lesson

```bash
marimo run lessons/04_bayesian_updating.py
```

## Walkthrough

1. **Read the prior.** The slider is labeled Prior strength: imaginary wins, and the same number of imaginary losses. It starts at 8. That means 8 imaginary wins and 8 imaginary losses, 16 imaginary games, before any real game. Those imaginary games are centered on one half.

2. **Pick a team and a point in its season.** Choose a team. The next slider says how many games into the season to look at. It starts at 10, or at the team's game count if the team played fewer.

3. **Compare the two rates.** The text gives the team's wins and losses so far, the raw win rate, and the posterior. The raw rate is wins divided by games played. The posterior uses the formula above, so it sits between the raw rate and one half.

4. **Read the share sentence.** It says what fraction of the games in the posterior are imaginary. Early in the season that share is large, so the blue posterior line stays nearer one half. Later the real games outnumber the prior, and the blue line follows the orange raw-rate line.

5. **Move the prior.** Raise the prior strength. The blue line is pulled harder toward one half. Lower it toward 1 and the posterior follows the raw rate sooner.

6. **Compare every team at the same game count.** The next slider lines every team up after the same number of games. Each dot is a team. The horizontal axis is the raw win rate. The vertical axis is the posterior. The dashed line is where those two would be equal. Dots sit closer to one half than to that line. Raise the prior and they bunch tighter. Raise the game count and they drift toward the dashed line.

7. **Finish with What to notice.** The prior is a choice. A larger a says you need more games before a hot or cold start moves your estimate. The next lesson uses the same idea for points: a team's average is mixed with the league average, and the mix weight is a count of imaginary games.

## Check yourself

1. After 2 wins and 0 losses, with 8 imaginary wins and 8 imaginary losses, is the posterior closer to 1 or to one half?
2. What happens to that pull as the team plays more games?
3. On the scatter, what does a dot near the dashed line mean?
