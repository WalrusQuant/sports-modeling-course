# Lesson 1. Ratings and win chance

## What you will learn

You will learn that a rating is a number for team strength, and that the gap between two ratings is turned into a win chance. You will first do this with ratings you choose. Then you will replace those chosen numbers with a rating taken from the scores: each team's average scoring margin.

## How to open this lesson

From the repository root, open the lesson in the editor so the code stays visible:

```bash
marimo edit lessons/01_ratings_and_win_chance.py
```

## Walkthrough

1. **Skip the setup.** The first cell imports libraries and loads the data. You do not change it. Scroll to the heading What a team rating is.

2. **Read what a rating is.** A higher rating means a stronger team. The rating itself is not a win chance. You still have to compare two teams. The lesson also says the games are one frozen set of completed regular-season results, so later lessons use the same file.

3. **Look at the snapshot tables.** The tables count the stored games by league. There are 5,244 completed regular-season games: MLB 2026, NBA 2026, NFL 2025, and NHL 2026. Postponed games, canceled games, and the postseason are left out. You do not pick anything here. This is the data the course uses.

4. **Read From a gap to a chance.** Subtract the away rating from the home rating, and add a home edge if you want one. Call that gap d. The home team's win chance is `1 / (1 + e^(−d / scale))`. The scale is how many rating points count as a large gap. A bigger scale pulls every chance toward one half. A smaller scale makes the favorite look harder to beat. The sliders under this text are ratings you choose. They are not fit to the games.

5. **Use the four sliders.** They start at home rating 1560, away rating 1460, scale 200, and home edge 30. The rating gap is 1560 − 1460 = 100. Add the home edge of 30, and the gap fed to the curve is 130. The line under the sliders says the home win chance is 65.7%. The orange dot is this setting. The horizontal axis is home rating minus away rating, before the home edge. The vertical axis is the home win chance.

6. **Try three moves.** Set the two ratings equal. The home team still has a chance above one half, because of the home edge. With home edge 30 and scale 200, equal ratings give about 53.7%. Slide the scale up and the curve flattens toward one half. Slide the home rating up and the dot moves right and up the curve.

7. **Switch to a rating taken from the games.** The next heading says one plain rating is a team's average scoring margin: points scored minus points allowed, per game. Positive means the team outscored its opponents. Home and away games are mixed together, so part of the number is where the team played. Pick a league, a home team, and an away team. The scale and the home edge are now in points, because these ratings are in points. The home-edge slider starts at that league's average home margin.

8. **Read the result.** You get each team's average margin, the home win chance at these settings, and the games those two teams played in the snapshot. If they never met, the chance is for a game you are imagining. Compare the chance with the scores in that list. The chance is a model number, not a count of who won those meetings.

9. **Finish with What to notice.** Two teams with the same rating give the home team whatever chance the home edge alone produces. A wide scale means you need a large rating gap before the chance moves far from one half. This margin rating uses the whole season, including games after a matchup you have in mind. Lesson 2 updates a rating one game at a time.

## Check yourself

1. Why isn't a team's rating already a win chance?
2. What does increasing the scale do to the curve?
3. What is the margin rating, and why can home and away games both sit inside it?

Try these before you open the answers.

<details>
<summary>Answers</summary>

1. A rating is a number for how strong a team is. The lesson says that number does not, by itself, say who wins. You still turn the gap between two ratings into a win chance with the curve.
2. A bigger scale pulls every chance toward one half, so the curve flattens. A smaller scale makes the favorite look harder to beat.
3. The margin rating is the team's average scoring margin: points scored minus points allowed, per game. Home games and away games are mixed together in that average, so both sit inside it.

</details>

Next: [Lesson 2. Updating a rating](02_updating_a_rating.md).
