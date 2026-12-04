# Lesson 3. Home, rest, and back-to-backs

## What you will learn

You will measure two things from the scores: how often the home team wins, and how scoring margin changes with days since the previous game. Lesson 2 let you type in a home edge. This lesson shows one way to choose that number from the games.

## How to open this lesson

From the repository root, open the lesson in the editor so the code stays visible:

```bash
marimo edit lessons/03_home_rest_and_back_to_backs.py
```

## Walkthrough

**Setup.** This box imports the libraries and loads the frozen games. It shows nothing. You do not change it.

**Introduction.** This is the text titled "Home advantage, rest, and back-to-backs." Days since the previous game is a calendar gap. A gap of 1 means the previous game was yesterday, a back-to-back. A gap of 0 is a second game on the same day. A team's first game has no previous game, so it stays out of the rest chart.

**Home table.** This box measures all four leagues, with neutral-site games left out. Each row has the non-neutral games, the neutral games left out, the home win rate, the average home margin, and the ties. The margin is home score minus away score. There is no slider. Compare the leagues before you pick one.

**The home bump.** This text sits under the table. In a low-scoring league the average margin can sit close to zero even when the home team wins a bit more than half the games, because many games are decided by one run or one goal. It also says what the next slider means: the longest gap that still counts as a short rest. A setting of 1 counts a same-day game and a back-to-back. A setting of 4 also counts gaps of 2, 3, and 4 days.

**League and short rest.** The league starts at NBA. The short-rest slider starts at 1, and it runs from 1 to 4. A gap of that many days or fewer counts as a short rest in the next two boxes. Changing the league changes the chart and the four-row table. Moving the slider does not redraw the bars. It changes who is called short rest in the comparison under the chart and in the table.

**Rest chart.** This box counts days since each team's previous game. Each bar is a gap: same day, 1, 2, and so on, up to 6 or more. The height is the average scoring margin for team-games with that gap. The first game of a team's season is left out, because it has no gap. The sentence above the chart counts back-to-backs and same-day second games, and says how many team-games had a previous game. Under the chart, short rest and a longer gap are compared at your slider setting: a count and an average margin for each.

**Short-rest split.** This box splits the non-neutral games into four groups: both teams on a short rest, only the home team, only the away team, and neither. The gap is counted on every game, including a neutral-site game, and the table then keeps the non-neutral games. Each game is in one row, and the page checks that the four counts add up. The text under the counts says what each row means. Compare only the home team on a short rest with only the away team on a short rest. Moving the slider moves games between the rows. Football weeks are longer, so the slider has to reach 4 before any NFL games qualify.

**What to notice.** Baseball teams play on most days, so a one-day gap is ordinary and the rest split is small. Basketball and hockey mix back-to-backs with days off. These are averages over many opponents. A tired team can also be traveling, or in a hard stretch. The number says what happened on short rest. It does not separate those reasons. Lesson 2 let you type in a home edge. The table at the top is one way to choose that number from the games.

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
