# Lesson 5. Margin and total

## What you will learn

You will predict a score, not just a winner. Margin is home score minus away score. Total is home score plus away score. Each team gets an offense, points scored per game, and a defense, points allowed per game.

Offense and defense are each a points-per-game level, near the league scoring level. Add the home team's offense to the points the away team allows, then subtract the league level once, so that average is not counted twice:

```text
home points = home offense + away defense − league points per team + home bump / 2
away points = away offense + home defense − league points per team − home bump / 2
```

Averaging those two levels instead would cut the gap between a strong team and a weak team about in half. The home bump is removed from the season averages first, then put back for a home game, so it is not counted twice. Neutral sites get a bump of zero. The team averages are pulled toward the league scoring level by imaginary games, the same idea as the prior in lesson 4.

## How to open this lesson

From the repository root, open the lesson in the editor so the code stays visible:

```bash
marimo edit lessons/05_margin_and_total.py
```

## Walkthrough

**Setup.** This box imports the libraries and loads the frozen games. It shows nothing. You do not change it. It does not fit offense and defense yet.

**Introduction.** This is the text titled "Margin and total." A win and a loss throw the score away. Margin is home score minus away score. Total is home score plus away score. Each team gets an offense, points scored per game, and a defense, points allowed per game. A prediction adds the home offense to the points the away team allows, then subtracts the league level once:

`home points = home offense + away defense − league points per team + home bump / 2`

`away points = away offense + home defense − league points per team − home bump / 2`

Averaging those two levels instead would cut the gap between a strong team and a weak team about in half. The home bump is removed from the season averages first, then put back for a home game. A neutral site gets a bump of zero. The averages are pulled toward the league scoring level by imaginary games, the same idea as the prior in lesson 4.

**League.** This box only puts the league menu on the page. It starts at NBA. Changing the league changes the charts, the slider starting points, and the team menus.

**Margin and total charts.** This box histograms the home margin and the total points of every game in the league. The margin chart is blue. The total chart is orange. The note under them names the closest home win and the largest home-win margin, with the date and the score. A win-loss record treats those two as the same result. Change the league and both charts, and that pair of games, change.

**Three sliders.** Imaginary games at the league average starts at 10. It runs from 1 to 40. The home bump starts at this league's average home margin, rounded to a tenth of a point and kept between 0 and 8. The width of margins starts at the standard deviation of home margins, rounded to the nearest half point, and at least 0.5. The note above the sliders prints the unrounded measured margin and width, and says both are measured on the whole snapshot. Team offense and defense below also use the whole season, then get shrunk. More imaginary games pull both teams toward the league average, so the predicted margin moves toward the home bump. A smaller width makes the win chance more extreme. A larger width pulls that chance back toward one half, even when the predicted margin stays put.

**Home team.** This menu lists the teams in the league, and it starts at the first team. Changing the league rebuilds it.

**Away team.** This menu is every other team. The home team is left off. It starts at the first team that remains. Changing the home team or the league rebuilds the list.

**Predicted score.** This box fits offense and defense with your imaginary games, after the home bump is removed from the scores. It prints the league scoring level that remains. Then it prints each picked team's offense and defense, a predicted score, the margin, the total, and the chance the margin is positive. That chance is the chance a bell curve, centered on the predicted margin and as wide as the width slider, lands above zero. Under that is the list of games these two teams played, or a line that they did not play. The season table lists offense, defense, and margin rating, strongest margin first. These ratings use every game in the season, so they describe the season you already have.

**What to notice.** Two strong offenses can produce a large total and a small margin. A strong team against a weak team can produce a large margin without a strange total. NHL scores in this file include overtime and shootout winners. The margin is the final score in the file. The lesson does not model the shootout as its own step. Lesson 8 builds this kind of rating from earlier games only, and then checks the chances.

## Check yourself

1. What is the difference between margin and total?
2. What happens to the predicted margin when you add more imaginary games?
3. What happens to the win chance when you widen the margin width and leave the predicted margin alone?

Try these before you open the answers.

<details>
<summary>Answers</summary>

1. Margin is home score minus away score. Total is home score plus away score.
2. More imaginary games pull both teams toward the league average, so the predicted margin moves toward the home bump.
3. A larger width pulls the win chance back toward one half, even when the predicted margin stays put. A smaller width makes that chance more extreme.

</details>

Next: [Lesson 6. Player ratings](06_player_ratings.md).
