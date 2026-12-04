# Lesson 4. Bayesian updating

## What you will learn

You will learn why a raw win rate after a few games is a shaky estimate, and how a prior pulls that rate toward one half. The prior here is a number of imaginary wins and the same number of imaginary losses.

```text
posterior = (a + w) / (2a + w + l)
```

a is the imaginary wins, and also the imaginary losses. w is real wins. l is real losses. A tie counts as half a win and half a loss.

## How to open this lesson

From the repository root, open the lesson in the editor so the code stays visible:

```bash
marimo edit lessons/04_bayesian_updating.py
```

## Walkthrough

**Setup.** This box imports the libraries and loads the frozen games. It shows nothing. You do not change it.

**Introduction.** This is the text titled "A prior, the games so far, and the posterior." A raw win rate after a handful of games can be 1 or 0. The prior gives the team `a` imaginary wins and `a` imaginary losses before any game. After `w` real wins and `l` real losses, the posterior is `(a + w) / (2a + w + l)`. The pull toward one half is strong when the real games are few next to `2a`, and weak once the team has played many games. A tie counts as half a win and half a loss. This snapshot has one tie, in the NFL.

**League and prior.** The league starts at NBA. The slider is labeled Prior strength: imaginary wins, and the same number of imaginary losses. It starts at 8, so that is 8 imaginary wins and 8 imaginary losses, 16 imaginary games, centered on one half. It runs from 1 to 40. This box only puts the controls on the page. Changing the prior reruns the chart and the scatter below.

**Team.** This menu lists the teams in the league, and it starts at the first team. The next boxes follow that team's games. Changing the league rebuilds the list.

**Games into the season.** This box sorts the chosen team's games by date, then game id, and builds a slider from 1 up to that team's game count. It opens at 10, or at the game count if the team played fewer than 10. The line under the slider says how many games that team played in the snapshot. Moving it changes which point the next box reads. It does not change the prior.

**Raw rate and posterior.** This box walks those games. A win adds 1, a loss adds 0, and a tie adds half to each. The raw rate is wins divided by games played. The posterior uses the formula in the introduction. The page prints both after the game number on the slider, and it prints what share of the posterior is still the imaginary games: `2a` divided by `2a` plus the games so far. Early that share is large, so the blue posterior line stays nearer one half. Later the real games outnumber the prior, and the blue line follows the orange raw-rate line. The chart covers the whole season, not only the games up to the slider. Raise the prior and the blue line is pulled harder toward one half. Lower it toward 1 and the posterior follows the raw rate sooner.

**Same sample size.** This box finds the fewest games any team in the league played. The slider cannot go past that count. Its lowest setting is 5, and it opens at 15, or at that minimum if the minimum is smaller. The note says every team played at least that many games, so they can be lined up together. Moving this slider does not change the one-team chart above. It changes the scatter.

**Every team.** Each dot is a team after that many games. The horizontal axis is the raw win rate. The vertical axis is the posterior. The dashed line is where those two would be equal. Dots sit closer to one half than to that line. Raise the prior and they bunch tighter around one half. Raise the game count and they drift toward the dashed line, because the prior is a smaller share of the total.

**What to notice.** The prior is a choice. A larger `a` says you need more games before a hot or cold start moves your estimate. A smaller `a` lets the first weeks speak louder. The next lesson uses the same idea for points: a team's average is mixed with the league average, and the mix weight is a count of imaginary games.

## Check yourself

1. After 2 wins and 0 losses, with 8 imaginary wins and 8 imaginary losses, is the posterior closer to 1 or to one half?
2. What happens to that pull as the team plays more games?
3. On the scatter, what does a dot near the dashed line mean?

Try these before you open the answers.

<details>
<summary>Answers</summary>

1. Closer to one half. The lesson's posterior is (a + w) / (2a + w + l). With a = 8, w = 2, and l = 0, that is (8 + 2) / (16 + 2 + 0) = 10/18. The raw win rate is 2/2 = 1. 10/18 is closer to one half than to 1.
2. The imaginary games are 2a of the games inside the posterior. As real games are added, that share shrinks, and the posterior moves toward the raw win rate. The pull toward one half gets weaker.
3. The dashed line is where the posterior equals the raw win rate. A dot near that line means the prior is a small share of the total, so the posterior has stayed close to the raw rate.

</details>

Next: [Lesson 5. Margin and total](05_margin_and_total.md).
