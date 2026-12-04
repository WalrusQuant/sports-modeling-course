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

**Setup.** This box imports the libraries and loads the frozen games. It shows nothing. You do not change it.

**Introduction.** This is the text titled "Checking a model." The lesson walks the season in order. Before each game, offense and defense use only games already played, shrunk toward the league scoring level. The home bump, the width of margins, and that league scoring level stay fixed for the pass. You set the first two. The scoring level is the season average. Calibration groups games by the chance given to the home team and asks how often the home team won. Log loss is the average cost of the chances: the negative log of the chance given to the result that happened. A likely result costs a little. A rare result costs a lot. Smaller is better. Ties have no winner, so they are left out. This snapshot has one tie, in the NFL. Inside the log loss, chances are capped between 0.1% and 99.9%, so one extreme chance cannot make the average infinite.

**League.** This box only puts the league menu on the page. It starts at NBA. Changing the league changes which games are scored and where the sliders start.

**Three sliders.** Imaginary games at the league average starts at 10. The home bump starts at that league's average home margin. The width of margins starts at the standard deviation of home margins. The note above the sliders prints the home margin, the margin width, and the home win rate, measured on all non-neutral games. If you leave the home bump and the width at their starting points, those two still come from the whole season. Move them if you want the check to use a bump you chose. More imaginary games make early results move the chance less. That is the prior from lesson 4, now inside a check against games the rating had not seen yet.

**Calibration and log loss.** This box walks the season and scores every game that has a winner. The page says how many scored games that is, out of the games in the league. You see four log losses. This model. Always one half. Always the season home-win rate. And a home-win rate from games already played. Smaller is better. Compare the model with those simpler baselines. On the chart, each dot is a bin of home-win chances. The horizontal axis is the average chance given to the home team. The vertical axis is the share of those games the home team won. The dashed line is where those two are equal. A dot on the line means that bin won as often as the chance said. A dot above means the home team won more often. A dot below means it won less often. The dot's size is the number of games. Small dots are thin bins and will jump. A smaller margin width pushes favorites toward 0 and 1. That can help the log loss when favorites really do win, and it can hurt when a bin of sure things loses more often than the chance allows. A larger width keeps chances nearer one half, and the log loss sits closer to the coin-flip score.

**What to notice.** The check is about chances built from earlier games only, which is the difference from lesson 7, where the season was replayed with ratings fit to that same season. Lesson 9 keeps this check and sets the model's pregame chance next to the DraftKings closing price on the same games.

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
