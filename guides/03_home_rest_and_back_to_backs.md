# Lesson 3. Home, rest, and back-to-backs

## What you will learn

You will measure two things from the scores: how often the home team wins, and how scoring margin changes with days since the previous game. Lesson 2 let you type in a home edge. This lesson shows one way to choose that number from the games.

## How to open this lesson

From the repository root, open the lesson in the editor so the code stays visible:

```bash
marimo edit lessons/03_home_rest_and_back_to_backs.py
```

## Walkthrough

1. **Read the opening.** Days since the previous game is a calendar gap. A gap of 1 means the previous game was yesterday, a back-to-back. A gap of 0 is a second game on the same day. A team's first game of the season has no previous game, so it is left out of the rest chart.

2. **Read the four-league home table.** For each league you see non-neutral games, neutral games left out, the home win rate, the average home margin, and ties. The margin is home score minus away score. Compare the leagues. In a low-scoring league the average margin can sit close to zero even when the home team wins a bit more than half the games, because many games are decided by one run or one goal.

3. **Set the league and the short-rest slider.** The short-rest slider is the longest gap that still counts as short rest. It starts at 1. A setting of 1 counts a second game on the same day and a back-to-back. A setting of 4 also counts gaps of 2, 3, and 4 days.

4. **Read the rest chart.** Each bar is a gap: same day, 1, 2, and so on, up to 6 or more. The height is the average scoring margin for team-games with that gap. The sentence above the chart counts back-to-backs and same-day second games. Under the chart, short rest and longer rest are compared at your slider setting.

5. **Read the four-row table.** This table splits non-neutral games into four groups: both teams on short rest, only the home team, only the away team, and neither. Each game is in one row, and the game counts add up to the non-neutral games. Compare only the home team on short rest with only the away team on short rest. That is the comparison about which side was more tired.

6. **Change leagues.** Baseball teams play on most days, so a one-day gap is ordinary and the rest split is small. Basketball and hockey mix back-to-backs with days off. Football weeks are longer, so move the short-rest slider to 4, its top setting, before any NFL games qualify as short rest.

7. **Finish with What to notice.** These are averages over many opponents. A tired team can also be traveling, or in a hard stretch. The number says what happened on short rest. It does not separate those reasons.

## Check yourself

1. What is the difference between a gap of 0 and a gap of 1?
2. At a short-rest setting of 1, which gaps count as short rest?
3. Why are the four rows of the rest split able to add up to all non-neutral games?

Try these before you open the answers.

<details>
<summary>Answers</summary>

1. A gap of 1 means the previous game was yesterday: a back-to-back. A gap of 0 is a second game on the same day.
2. A setting of 1 counts a gap of 0 and a gap of 1: a second game on the same day, and a back-to-back.
3. Each non-neutral game is in exactly one row: both teams on a short rest, only the home team, only the away team, or neither. Those four counts are a split of the same games, so they add up.

</details>

Next: [Lesson 4. Bayesian updating](04_bayesian_updating.md).
