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

1. **Pick a league and read the two histograms.** One chart is the home margin of every game. The other is the total points. The note under them names a close home win and a blowout home win. A win-loss record treats those two as the same result. The score does not.

2. **Set the three sliders.** Imaginary games at the league average starts at 10. The home bump starts at this league's average home margin. The width of margins starts at the standard deviation of home margins. More imaginary games pull both teams toward the league average, so the predicted margin moves toward the home bump. A smaller width makes the win chance more extreme. A larger width pulls that chance back toward one half, even if the predicted margin stays put.

3. **Pick two teams.** Choose a home team and an away team. The output gives each team's offense and defense, a predicted score, the predicted margin, the predicted total, and the chance that the margin is positive. That chance uses a bell curve whose width is the Width of margins slider.

4. **Check the meetings and the season table.** The meetings list is the games these two teams actually played. The season table lists offense, defense, and margin rating, strongest margin first. These ratings use every game in the season, so they describe the season you already have.

5. **Finish with What to notice.** Two strong offenses can produce a large total and a small margin. A strong team against a weak team can produce a large margin without a strange total. NHL scores in this file include overtime and shootout winners. The lesson does not model the shootout as its own step. Lesson 8 builds this kind of rating from earlier games only, and then checks the chances.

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
