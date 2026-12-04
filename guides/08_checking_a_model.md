# Lesson 8. Checking a model

## What you will learn

You will check whether the chances match the results. A chance is useful when games you called 70% really happen about 70% of the time, and when the chances score well against the results. This lesson walks the season in order. Before each game, offense and defense use only games already played, shrunk toward the league scoring level.

Calibration groups games by the chance given to the home team and asks how often the home team won. Log loss scores the chances. For each game it takes the negative log of the chance given to the result that happened. A likely result costs a little. A rare result costs a lot. The number shown is the average of those costs. Smaller is better.

## How to open this lesson

From the repository root, open the lesson in the editor so the code stays visible:

```bash
marimo edit lessons/08_checking_a_model.py
```

## Walkthrough

1. **Pick a league and read the starting points.** The note gives the home margin, the margin width, and the home win rate, measured on all non-neutral games in that league. The three sliders are imaginary games, home bump, and width of margins. If you leave the home bump and the width at their starting points, those two still come from the whole season. Move them if you want the check to use a bump you chose.

2. **Read the log-loss line.** You see four scores. This model. Always one half. Always the season home-win rate. And a home-win rate from games already played. Smaller is better. Compare the model with the simpler baselines. Ties are left out, because a tie has no winner. This snapshot has one tie, in the NFL.

3. **Read the calibration chart.** Each dot is a bin of home-win chances. The horizontal axis is the average chance given to the home team. The vertical axis is the share of those games the home team won. The dashed diagonal is where those two are equal. A dot on the line means that bin won as often as the chance said. A dot above means the home team won more often than the chance. A dot below means it won less often. Small dots are thin bins and will jump.

4. **Move the width and the imaginary games.** A smaller margin width pushes favorites toward 0 and 1. That can help the log loss when favorites really do win, and hurt when a bin of sure things loses more often than the chance allows. A larger width keeps chances nearer one half. More imaginary games make early results move the chance less. That is the prior from lesson 4, now inside a check against games the rating had not seen yet.

5. **Finish with What to notice.** The check is about chances built from earlier games only, which is the difference from lesson 7, where the season was replayed with ratings fit to that same season. Lesson 9 keeps this check and sets the model's pregame chance next to the DraftKings closing price on the same games.

## Check yourself

1. What does a dot above the dashed line mean?
2. Is a smaller log loss better or worse?
3. Why does this lesson refuse to use later games when it rates a team before a game?

Try these before you open the answers.

<details>
<summary>Answers</summary>

1. A dot above the dashed line means the home team won more often than the chance given to those games. A dot on the line means that bin won as often as the chance said. A dot below means the home team won less often.
2. Smaller is better. Log loss is the average cost of the chances. A result you called likely costs a little. A result you called rare costs a lot.
3. Before each game, offense and defense use only games already played. The chance is recorded before the ratings are updated with that game. Later games are not part of the rating used for that chance.

</details>

Next: [Lesson 9. Grading against the closing line](09_grading_against_the_closing_line.md).
