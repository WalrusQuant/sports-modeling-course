# Lesson 9. Grading against the closing line

## What you will learn

You will keep the check from lesson 8, then set the model's pregame home-win chance next to the DraftKings closing price on the same games. Log loss is the score. Smaller is closer to the results under that score.

The close is the last DraftKings moneyline before the game. The lesson code turns the home moneyline and the away moneyline into a raw implied probability each, then divides the home number by the sum. Positive American odds use `100 / (odds + 100)`. Negative American odds use `(-odds) / ((-odds) + 100)`. The division removes the book's margin. The result is a market price. It is not the true chance the home team wins.

The closes are already in `data/draftkings_closes.parquet`. The lesson reads that file from disk. It does not download odds.

## How to open this lesson

From the repository root, open the lesson in the editor so the code stays visible:

```bash
marimo edit lessons/09_grading_against_the_closing_line.py
```

## Walkthrough

1. **Cell 1. Setup.** This is the first cell, above the introduction. It imports the libraries and loads the games. It shows nothing. You do not change it.

2. **Cell 2. Introduction.** This is the text titled "Grading against the closing line." It says the lesson keeps the lesson 8 check and also puts the DraftKings closing price next to the model's chance. It does not calculate anything. The next box is code.

3. **Cell 3. League dropdown.** This code box builds the League menu. It starts at NBA, and the choices are MLB, NBA, NFL, and NHL. Running it only puts that menu on the page. It does not score anything.

4. **Cell 4. The three sliders.** This code box builds the three model sliders. Imaginary games at the league average starts at 10. Home bump, in points, starts at that league's average home margin. Width of margins, in points, starts at the standard deviation of home margins. Above the sliders it prints those starting points for the league you picked. These sliders change the model. They do not change the DraftKings close.

5. **Cell 5. Turn the two closing moneylines into a home price.** This code box reads the DraftKings closes from disk and joins them to the model's walk-forward chances. It turns each American closing moneyline into a raw implied probability, then divides the home raw probability by the sum of the two. That removes the book's margin. It shows the formula, works one game as an example, and checks the result against the stored column `draftkings_close_home_prob`.

6. **Cell 6. Score the model and the close.** This code box does two scores. First it repeats the lesson 8 check on every game with a winner: this model, always one half, always the season home-win rate, and a home-win rate from games already played. Then, on the games that also have a numeric DraftKings close, it compares the model's log loss with the close's log loss. It draws the chart, blue for the model and orange for the close, and lists those games with both moneylines, the close price, the model chance, and the result.

7. **Cell 7. What to notice.** This is the closing text. The lesson 8 check still uses every game with a winner. The close comparison leaves out games with no numeric DraftKings close. Moving the sliders changes the model and leaves the close where it was.

## Check yourself

1. How does the lesson turn two American closing moneylines into one home price?
2. Which games are left out of the close comparison?
3. Does a smaller log loss for the close mean the close is the true chance?

Try these before you open the answers.

<details>
<summary>Answers</summary>

1. Positive American odds become `100 / (odds + 100)`. Negative American odds become `(-odds) / ((-odds) + 100)`. Those are the raw implied probabilities. The home price is the home raw probability divided by the sum of the home and away raw probabilities. That removes the book's margin. The stored column is a check on this calculation, not a replacement for it.
2. The comparison keeps games that have a numeric DraftKings close and a winner. A null moneyline is not a close. That includes a close stored as the text OFF. A tie has no 0/1 winner, same as lesson 8. The lesson states how many games that leaves for the league you picked. Games without a numeric close still sit in the lesson 8 score when they have a winner.
3. No. The close is the DraftKings price from before the game, with the margin removed. Log loss scores that price against the results. A smaller number means it was closer to those results under this score. It does not make the price the true chance.

</details>

This is the last lesson. The lesson list is in the [README](../README.md#lessons).
