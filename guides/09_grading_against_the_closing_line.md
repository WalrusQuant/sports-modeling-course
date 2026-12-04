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

1. **Pick a league and the same sliders as lesson 8.** The dropdown lists MLB, NBA, NFL, and NHL. Imaginary games, home bump, and width of margins change the model. They do not change the close.

2. **Read the conversion.** The code turns the two American closing moneylines into a vig-removed home price. The page works one game as an example: the two raw probabilities, their sum, and the home price. The sum is more than 1 because of the book's margin. The stored column `draftkings_close_home_prob` is a check on that calculation. The page reports the largest absolute difference.

3. **Read the lesson 8 line.** You see the same four scores, on every game with a winner. This model. Always one half. Always the season home-win rate. And a home-win rate from games already played. Smaller is better. Ties are left out.

4. **Read the close count and the two log losses.** The count is how many games in this league have a numeric DraftKings close, out of every game in the league. The comparison uses only those games, and only when there is a winner. A null moneyline is left out. A close stored as the text OFF is null in the file, so it is left out too. On the games that remain, compare the model's log loss with the close's log loss. The model number in this line can differ from the lesson 8 line, because this line drops games that have no numeric close.

5. **Read the chart and the table.** Blue dots are the model. Orange dots are the DraftKings close. Both use the games in the comparison. The dashed line is where the bin's home-win rate matches the average chance or price. The table puts the two moneylines, the close price, and the model chance on the same row as the result.

6. **Move a slider.** The model's log loss can change. The close's log loss stays put, because the close is the price from before the game, not a rating you are fitting. A smaller margin width pushes the model's favorites toward 0 and 1. The close does not follow that slider.

7. **Finish with What to notice.** This is the last lesson. A smaller log loss on this season means that set of numbers was closer to these results. It does not turn the DraftKings price into the true chance.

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
