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

**Setup.** This box imports the libraries and loads the frozen games. It shows nothing. You do not change it. It does not load the DraftKings closes. Those are read later, from `data/draftkings_closes.parquet`.

**Introduction.** This is the text titled "Grading against the closing line." The lesson keeps the lesson 8 check and also puts the DraftKings closing price next to the model's chance. A null moneyline, including a close stored as the text OFF, is not a price. The close comparison uses only games with a numeric close and a winner.

**League dropdown.** This box only puts the League menu on the page. It starts at NBA, and the choices are MLB, NBA, NFL, and NHL. Changing the league changes which games the later boxes score.

**The three sliders.** These sliders change the model. Imaginary games at the league average starts at 10. Home bump starts at that league's average home margin. Width of margins starts at the standard deviation of home margins. The note above the sliders prints those starting points. None of these sliders change the DraftKings close.

**Turn the two closing moneylines into a home price.** Positive American odds become `100 / (odds + 100)`. Negative American odds become `(-odds) / ((-odds) + 100)`. The home price is the home raw probability divided by the sum of the two raw probabilities. That removes the book's margin. The page works one game as an example: both moneylines, both raw probabilities, their sum, and the home price. The sum is more than 1 because of the book's margin. It then checks that price against the stored column `draftkings_close_home_prob` and reports the largest absolute difference.

**Score the model and the close.** There are two scores. The first is the lesson 8 check, on every game with a winner: this model, always one half, always the season home-win rate, and a home-win rate from games already played. The second is only the games that also have a numeric DraftKings close. On those games, compare the model's log loss with the close's log loss. The model's number in that second line can differ from the lesson 8 line, because games with no numeric close are left out. On the chart, blue is the model and orange is the close. A dot on the dashed line means that bin won as often as the chance or the price said. The table lists those games with both moneylines, the close price, the model chance, and the result.

**What to notice.** Moving a slider can change the model's log loss. The close stays where it was, because it is the price from before the game. A smaller margin width pushes the model's favorites toward 0 and 1. A smaller log loss means that set of numbers was closer to these results. It does not make the DraftKings price the true chance. Thin bins jump, and the NFL comparison is a short list of games.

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
