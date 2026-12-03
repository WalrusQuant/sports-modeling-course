# Lesson 2. Updating a rating

## What you will learn

You will learn how a rating changes after each game. Every team starts at 1500. Before the game, the win chance comes from the lesson 1 curve. After the game, the rating takes a step.

```text
new rating = old rating + K × (result − chance)
```

A win is result 1, a loss is result 0, and a tie is result 0.5. K is the step size. A win the model already expected moves the rating a little. An upset moves it a lot. The other team moves the opposite way by the same amount.

## How to open this lesson

From the repository root, open the lesson in the editor so the code stays visible:

```bash
marimo edit lessons/02_updating_a_rating.py
```

## Walkthrough

1. **Set the league and the three sliders.** League starts at NBA. Step size K starts at 20. Scale starts at 200 rating points. Home edge starts at 30 rating points. These are the same kind of rating points as the chosen ratings in lesson 1, not the points on the scoreboard.

2. **Pick a team to follow.** The next dropdown chooses one team. The chart will draw that team's rating through the season.

3. **Read the opening-game sentence.** It names the team's first game, where it was played, its win chance before the game, the score, and the surprise. The surprise is result minus chance. The rating moves by K times that surprise. Check the arithmetic once: multiply K by the surprise, and see that it matches the move from the rating before to the rating after.

4. **Read the chart.** Blue is the step size on your slider. Orange is a slow step of K = 5, with the same scale and home edge. Raise K and the blue line swings more after upsets. Set K to 5 and the two lines lie on top of each other.

5. **Read the final-rating table.** Each team has games, wins, win rate, and the rating after its last game, for your K. A tie counts as half a win in the update. Compare the rating column with the win rate. They will usually agree on who was strong, but they are not the same number. The rating also depends on who the team played and on the order of the games.

6. **Finish with What to notice.** K is the same for every game, so the same surprise moves the rating as much late in the season as early. Lesson 4 is different: imaginary games make each new game a smaller share of the total. The home edge is added only inside that game's win chance. It is not stored in the team rating, so a team is not marked stronger just for playing at home.

## Check yourself

1. If a team wins a game it was already a heavy favorite to win, does the rating move a little or a lot?
2. What happens to the blue line when you set K to 5?
3. Why is the home edge kept out of the stored team rating?

Try these before you open the answers.

<details>
<summary>Answers</summary>

1. A little. The step is K times (result − chance). A win the model already expected has a chance near 1, so result − chance is small.
2. The blue line is the step size on the slider. Orange is a fixed step of K = 5. Set the slider to 5 and the two lines lie on top of each other.
3. The home edge is added only when that game's win chance is computed. It is not stored in the team rating, so a team is not marked stronger just for playing at home.

</details>

Next: [Lesson 3. Home, rest, and back-to-backs](03_home_rest_and_back_to_backs.md).
