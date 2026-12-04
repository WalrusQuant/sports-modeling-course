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

**Setup.** This box imports the libraries and loads the frozen games. It shows nothing. You do not change it. It does not move any rating.

**Introduction.** This is the text titled "Updating a rating after a game." Every team starts at 1500. Before a game, the win chance comes from the lesson 1 curve. After the game, the rating takes a step: `new = old + K × (result − chance)`. A win is result 1, a loss is result 0, and a tie is result 0.5. K is the step size. A result the model already expected moves the rating a little. A surprise moves it more. The other team moves the opposite way by the same amount. Games are applied in date order, and two games on the same date go in game-id order. A neutral site does not get the home edge.

**League and step size.** The league starts at NBA. Step size K starts at 20. Scale, in rating points, starts at 200. Home edge, in rating points, starts at 30. These are the same kind of rating points as the chosen ratings in lesson 1, not the points on the scoreboard. This box only puts the controls on the page. Changing any of them reruns the path and the table below.

**Team to follow.** This menu lists the teams in the league you picked, and it starts at the first team. The chart follows that team. Changing the league rebuilds the list.

**Rating path.** This box walks the season and updates every rating. The sentence is the team's first game: where it was played, the opponent, the date, the win chance before the game, the result, and the score. The surprise is result minus chance. The rating moves by K times that surprise. Check the arithmetic once: multiply K by the surprise, and see that it matches the move from the rating before to the rating after. Blue on the chart is the step size on your slider. Orange is a slow step of K = 5, with the same scale and home edge. Raise K and the blue line swings more after upsets. Set K to 5 and the two lines lie on top of each other.

**Final ratings.** This box runs the same update and lists each team: games, wins, win rate, and the rating after its last game, sorted by rating. A tie counts as half a win in the update. The page says how many ties this league has. This snapshot has one tie, in the NFL, so the other leagues report none. Compare the rating column with the win rate. They will usually agree on who was strong, but they are not the same number. The rating also depends on who the team played and on the order of the games.

**What to notice.** K is the same for every game, so the same surprise moves the rating as much late in the season as early. Lesson 4 is different: imaginary games make each new game a smaller share of the total. The home edge is added only inside that game's win chance. It is not stored in the team rating, so a team is not marked stronger just for playing at home.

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
