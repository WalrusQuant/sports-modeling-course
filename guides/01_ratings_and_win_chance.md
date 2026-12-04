# Lesson 1. Ratings and win chance

## What you will learn

You will learn that a rating is a number for team strength, and that the gap between two ratings is turned into a win chance. You will first do this with ratings you choose. Then you will replace those chosen numbers with a rating taken from the scores: each team's average scoring margin.

## How to open this lesson

From the repository root, open the lesson in the editor so the code stays visible:

```bash
marimo edit lessons/01_ratings_and_win_chance.py
```

## Walkthrough

**Setup.** This box imports the libraries and loads the frozen games and the snapshot record. It shows nothing. You do not change it. The later boxes read those games.

**Introduction.** This is the text titled "What a team rating is." A rating is a number for how strong a team is. A higher number means a stronger team. The number is not itself a win chance. You still turn the gap between two ratings into a chance. The lesson uses one frozen set of regular-season results, and later lessons use the same file.

**Snapshot.** This box counts the stored games by league and season, and lists the source rows from `data/snapshot.json`. The page prints the stored-game total. Postponed games, canceled games, and the postseason are left out. There is no menu or slider. Read the two tables before you move on. They are the data the rest of the course uses.

**From a gap to a chance.** This is the heading under the tables. Subtract the away rating from the home rating, and add a home edge if you want one. Call that gap d. The home win chance is `1 / (1 + e^(-d / scale))`. The scale is how many rating points count as a large gap. A bigger scale pulls every chance toward one half. A smaller scale makes the favorite look harder to beat. The sliders under this text are ratings you choose. They are not fit to the games.

**Four sliders.** Home rating starts at 1560. Away rating starts at 1460. Scale, in rating points, starts at 200. Home edge, in rating points, starts at 30. Each one can be typed as well as dragged. This box only puts the sliders on the page. The chance is computed in the next box. At these starting values the rating gap is 100, and the home edge adds 30, so the curve is fed 130.

**The curve.** This box adds the home edge to the rating gap and turns that into a home win chance. At the starting sliders the page says 65.7%. The horizontal axis is home rating minus away rating, before the home edge. The vertical axis is the home win chance. The orange dot is the current gap. Slide either rating and the dot moves along the curve. Slide the scale up and the curve flattens toward one half. Set the two ratings equal and the home team is still above one half, because of the home edge. With home edge 30 and scale 200, equal ratings give about 53.7%.

**A rating taken from the games.** This is the next heading. One plain rating is a team's average scoring margin: points scored minus points allowed, per game. Positive means the team outscored its opponents. Home games and away games are mixed together, so part of the number is where the team played. The scale and the home edge below are in points, because these ratings are in points.

**League.** This box only puts the league menu on the page. It starts at NBA. The choices are MLB, NBA, NFL, and NHL. Changing the league changes the teams in the next menus and the starting points of the point sliders.

**Home team and point sliders.** The home-team menu starts at the first team in the list. The scale starts at 4 points in MLB, 12 in the NBA, 10 in the NFL, and 2 in the NHL. The home edge starts at that league's average home margin, rounded to a tenth of a point and kept between 0 and 8. The note above the controls prints the home win rate on non-neutral games and the unrounded average margin. Change the league and those starting points move. Change the home team and the away menu drops that team.

**Away team.** The menu is every other team in the league. It starts at the first team that is left. The home team is not on the list. Changing the home team or the league rebuilds it.

**Margin ratings.** Each team gets one average margin from all of its games, home and away mixed. The home win chance uses the same curve as the sliders above: the margin gap, plus the home edge, divided by the scale in points. The page prints both margins, the chance, and how many times the two teams played. If they never met, the chance is for a game you are imagining. The list under that is the scores. Compare the chance with those scores. The chance is a model number, not a count of who won the meetings.

**What to notice.** Two teams with the same rating give the home team whatever chance the home edge alone produces. A wide scale means you need a large rating gap before the chance moves far from one half. This margin rating uses the whole season, including games after a matchup you have in mind. Lesson 2 updates a rating one game at a time.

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
