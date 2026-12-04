# Lesson 6. Player ratings

## What you will learn

This lesson is NBA only. It uses the player game log: one row per player per game, with minutes, points, plus/minus, and whether the player did not play. Plus/minus is how the score moved while that player was on the court. A team rating hides who was on the floor.

```text
shrunk rating = games / (games + imaginary games) × average plus/minus
```

The imaginary games are games of plus/minus zero. A short run of good or bad on-court minutes gets pulled toward zero, for the same reason a short win streak was pulled toward one half in lesson 4.

## How to open this lesson

From the repository root, open the lesson in the editor so the code stays visible:

```bash
marimo edit lessons/06_player_ratings.py
```

## Walkthrough

**Setup.** This box imports the libraries, keeps the NBA games, and loads the NBA player log. It shows nothing. You do not change it.

**Introduction.** This is the text titled "Player ratings, and games missed." It fills in the row count from the player file. Plus/minus is how the score moved while that player was on the court. The shrunk rating is `games / (games + imaginary games) × average plus/minus`, and the imaginary games are plus/minus zero. The second part of the lesson compares the team's scoring margin in games the player played with games the player was out. MLB, NFL, and NHL logs are split by role, so this lesson stays with the NBA file. Every number below is computed from those rows.

**Three filters.** Minimum games played starts at 20, and it runs from 5 to 60. Minimum minutes per game played starts at 15, and it runs from 0 to 36. Imaginary games of plus/minus zero starts at 10, and it runs from 0 to 40. The first two decide who is in the player table. The third decides how far the shrunk column is pulled toward zero. These filters do not change the games-missed controls further down. Those have their own box.

**Player table.** This box keeps games the player played that have a plus/minus. Each row is a player on a team. A player who changed teams has one row per team. The page says how many rows clear the filters. Compare plus/minus with shrunk plus/minus. Raise the imaginary-game count and the shrunk column moves toward zero. Players with fewer games move more. The table is sorted by the shrunk column, strongest first.

**Games missed.** Pick a team. A game out is a did-not-play row. The box labeled Count a coach's decision as a game out starts off, so a reason stored as a coach's decision is left out. Turn it on to include those. Minimum games out starts at 1, and it runs from 1 to 20. The note on the page says the default comparison is about absences the log lists for another reason.

**Player.** The menu lists players on that team who played at least 10 games and were out at least as often as the minimum. Each label shows games played and games out. If nobody qualifies, the page says to lower the minimum or count a coach's decision, and it does not offer a player. Changing the team, the checkbox, or the minimum rebuilds the list.

**Played and out.** For the player you picked, the page gives games played, average plus/minus when that column is present, average points, and the team's average scoring margin in the games played. It then gives games out under the current rule, the team's average margin in those games, and played minus out. The list of games out shows the date, the opponent, the reason, and the team margin. Opponents and the rest of the roster change between these games. A handful of absences can swing the gap. The page says to treat that the way lesson 4 treats a handful of wins.

**What to notice.** Plus/minus follows the minutes a player was in the game. The played-versus-out margin follows games the player missed entirely. They answer different questions. A player can have a strong plus/minus and still be on a team whose results barely change when they sit, or the other way around.

## Check yourself

1. What does the shrunk plus/minus do to a player with only a few games?
2. Why might a coach's decision be left out of games out?
3. Why can plus/minus and the played-versus-out margin disagree?

Try these before you open the answers.

<details>
<summary>Answers</summary>

1. The shrunk rating is games / (games + imaginary games) times average plus/minus, and the imaginary games count as plus/minus zero. The slider starts at 10 imaginary games. A player with few games keeps a smaller share of their average, so the rating is pulled harder toward zero.
2. The lesson leaves a coach's decision out of games out unless you turn on "Count a coach's decision as a game out." The default comparison is about absences the log lists for another reason.
3. Plus/minus follows the minutes a player was on the court. The played-versus-out margin follows games the player missed entirely. They describe different sets of minutes and games, so they can disagree.

</details>

Next: [Lesson 7. Simulating a season](07_simulating_a_season.md).
