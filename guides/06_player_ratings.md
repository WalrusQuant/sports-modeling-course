# Lesson 6. Player ratings

## What you will learn

This lesson is NBA only. It uses the player game log: one row per player per game, with minutes, points, plus/minus, and whether the player did not play. Plus/minus is how the score moved while that player was on the court. A team rating hides who was on the floor.

```text
shrunk rating = games / (games + imaginary games) × average plus/minus
```

The imaginary games are games of plus/minus zero. A short run of good or bad on-court minutes gets pulled toward zero, for the same reason a short win streak was pulled toward one half in lesson 4.

## How to open this lesson

```bash
marimo run lessons/06_player_ratings.py
```

## Walkthrough

1. **Set the three filters.** Minimum games played starts at 20. Minimum minutes per game played starts at 15. Imaginary games of plus/minus zero starts at 10. The first two decide who is in the table. The third decides how far the shrunk column is pulled toward zero.

2. **Read the player table.** Each row is a player on a team. A player who changed teams has one row per team. Compare plus/minus with shrunk plus/minus. Raise the imaginary-game count and the shrunk column moves toward zero. Players with fewer games move more.

3. **Switch to games missed.** Pick a team. A game out is a did-not-play row. By default, a coach's decision is left out of that count. Turn on Count a coach's decision as a game out to include those. Minimum games out starts at 5. Then pick a player from the list, which shows how many games that player played and how many they were out.

4. **Compare played and out.** You get the team's average scoring margin in games the player played, and in games the player was out, plus the difference. The list of games out shows the date, the opponent, the reason, and the team margin. Opponents and the rest of the roster change between these games. A handful of absences can swing the gap.

5. **Finish with What to notice.** Plus/minus follows the minutes a player was in the game. The played-versus-out margin follows games the player missed entirely. They answer different questions. A player can have a strong plus/minus and still be on a team whose results barely change when they sit, or the other way around.

## Check yourself

1. What does the shrunk plus/minus do to a player with only a few games?
2. Why might a coach's decision be left out of games out?
3. Why can plus/minus and the played-versus-out margin disagree?
