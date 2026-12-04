import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="1. What a rating is")


@app.cell
def _(mo):
    mo.md("""
    **Setup.** This box imports the libraries and loads the frozen games and the snapshot record. It shows nothing. You do not change it.
    """)
    return


@app.cell
def _():
    import sys

    import altair as alt
    import marimo as mo
    import numpy as np
    import polars as pl

    _root = mo.notebook_dir()
    if _root is None:
        raise RuntimeError("This lesson needs its folder to find the data files.")
    _repo = _root.parent
    if str(_repo) not in sys.path:
        sys.path.insert(0, str(_repo))

    from course.data import LEAGUES, league_games, load_games, load_snapshot, team_options
    from course.ratings import logistic_win_chance, season_environment

    games = load_games()
    snapshot = load_snapshot()
    return (
        LEAGUES,
        alt,
        games,
        league_games,
        load_snapshot,
        logistic_win_chance,
        mo,
        np,
        pl,
        season_environment,
        snapshot,
        team_options,
    )


@app.cell
def _(mo):
    mo.md("""
    # What a team rating is

    Companion guide: [guides/01_ratings_and_win_chance.md](https://github.com/WalrusQuant/sports-modeling-course/blob/main/guides/01_ratings_and_win_chance.md).

    A **rating** is a number that stands for how strong a team is. A higher
    number means a stronger team. The number does not, by itself, say who
    wins a game. You still have to turn the gap between two ratings into a
    **win chance**.

    This lesson uses one frozen set of regular-season results. Every later
    lesson uses the same file, so the figures stay put.
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    **Snapshot.** This box counts the stored games by league and season, and lists the source rows from `data/snapshot.json`. It puts those tables on the page. There is no league menu or slider here.
    """)
    return


@app.cell
def _(games, mo, pl, snapshot):
    _counts = (
        games.group_by("league", "season")
        .len()
        .rename({"len": "stored_games"})
        .sort("league")
    )
    _sources = pl.DataFrame(snapshot["games"]).select(
        "league", "season", "source_rows", "stored_rows", "source_url"
    )
    mo.vstack(
        [
            mo.md(
                "The table is the snapshot this course ships with. "
                f"It holds **{snapshot['games_stored_rows']:,}** completed "
                "regular-season games. Postponed games, canceled games, and "
                "the postseason are left out. Source files and checksums are "
                "in `data/snapshot.json`."
            ),
            _sources,
            mo.md("Games in the file, by league:"),
            _counts,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    ## From a gap to a chance

    Take the home rating, subtract the away rating, and add a home bump if
    you want one. Call that gap `d`. The home team's win chance is

    `1 / (1 + e^(-d / scale))`

    `scale` is how many rating points count as a large gap. A bigger scale
    pulls every chance toward one half. A smaller scale makes the favorite
    look harder to beat.

    The sliders below are ratings you choose. They are not fit to the games yet.
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    **Four sliders.** This box builds ratings you choose. They are not fit to the games. Home rating starts at 1560. Away rating starts at 1460. Scale, in rating points, starts at 200. Home edge, in rating points, starts at 30. Running it only puts the sliders on the page.
    """)
    return


@app.cell
def _(mo):
    home_rating = mo.ui.slider(
        start=1200,
        stop=1800,
        step=10,
        value=1560,
        label="Home rating",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    away_rating = mo.ui.slider(
        start=1200,
        stop=1800,
        step=10,
        value=1460,
        label="Away rating",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    rating_scale = mo.ui.slider(
        start=50,
        stop=400,
        step=10,
        value=200,
        label="Scale, in rating points",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    rating_edge = mo.ui.slider(
        start=0,
        stop=120,
        step=5,
        value=30,
        label="Home edge, in rating points",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    mo.vstack([home_rating, away_rating, rating_scale, rating_edge])
    return away_rating, home_rating, rating_edge, rating_scale


@app.cell
def _(mo):
    mo.md("""
    **The curve.** This box adds the home edge to the rating gap and turns that into a home win chance. It draws the curve and marks your setting with a dot. Move a rating and the dot moves along the curve. Move the scale and the curve flattens or steepens.
    """)
    return


@app.cell
def _(alt, away_rating, home_rating, logistic_win_chance, mo, np, pl, rating_edge, rating_scale):
    _gap = home_rating.value - away_rating.value
    _chance = logistic_win_chance(_gap + rating_edge.value, rating_scale.value)
    _grid = np.linspace(-400, 400, 161)
    _curve = pl.DataFrame(
        {
            "rating_gap": _grid,
            "win_chance": [
                logistic_win_chance(float(g) + rating_edge.value, rating_scale.value)
                for g in _grid
            ],
        }
    ).to_pandas()
    _here = pl.DataFrame({"rating_gap": [_gap], "win_chance": [_chance]}).to_pandas()
    _line = (
        alt.Chart(_curve)
        .mark_line(color="#1f4e79")
        .encode(
            x=alt.X("rating_gap:Q", title="Home rating minus away rating"),
            y=alt.Y("win_chance:Q", title="Home win chance", scale=alt.Scale(domain=[0, 1])),
        )
    )
    _point = (
        alt.Chart(_here)
        .mark_point(size=140, color="#e07a3d", filled=True)
        .encode(x="rating_gap:Q", y="win_chance:Q")
    )
    mo.vstack(
        [
            mo.md(
                f"Home win chance: **{_chance:.1%}**. "
                f"The rating gap is **{_gap:+.0f}**, and the home edge adds "
                f"**{rating_edge.value:.0f}**."
            ),
            (_line + _point).properties(width=560, height=300),
            mo.md(
                "The dot is the slider setting. Slide the scale and watch the "
                "curve flatten. Slide either rating and the dot moves along the curve."
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    ## A rating taken from the games

    One plain rating is a team's **average scoring margin**: points scored
    minus points allowed, per game. Positive means the team outscored its
    opponents. Home games and away games are mixed together in this average,
    so part of a team's number is where it played.

    Pick a league and two teams. The same curve as above turns their margin
    ratings into a home win chance. The scale is in points now, because the
    ratings are in points.
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    **League.** This box builds the league menu. It starts at NBA. Changing the league changes the teams and the point sliders in the next box.
    """)
    return


@app.cell
def _(LEAGUES, mo):
    league = mo.ui.dropdown(
        options=LEAGUES,
        value="NBA",
        label="League",
        allow_select_none=False,
    )
    league
    return (league,)


@app.cell
def _(mo):
    mo.md("""
    **Home team and point sliders.** This box builds the home-team menu and two sliders in points. The scale starts at 4 in MLB, 12 in the NBA, 10 in the NFL, and 2 in the NHL. The home edge starts at that league's average home margin. The note above the controls prints the home win rate and that average margin.
    """)
    return


@app.cell
def _(games, league, league_games, mo, season_environment, team_options):
    _df = league_games(games, league.value)
    _env = season_environment(_df)
    _opts = team_options(_df)
    _scale_default = {"MLB": 4.0, "NBA": 12.0, "NFL": 10.0, "NHL": 2.0}[league.value]
    home_team = mo.ui.dropdown(
        options=_opts,
        value=next(iter(_opts)),
        label="Home team",
        searchable=True,
        allow_select_none=False,
    )
    point_scale = mo.ui.slider(
        start=0.5,
        stop=30.0,
        step=0.5,
        value=_scale_default,
        label="Scale, in points",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    _edge = min(8.0, max(0.0, round(_env["home_edge"], 1)))
    point_edge = mo.ui.slider(
        start=0.0,
        stop=8.0,
        step=0.1,
        value=_edge,
        label="Home edge, in points",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    mo.vstack(
        [
            mo.md(
                f"In these {league.value} games, the home team won "
                f"**{_env['home_win_rate']:.1%}** of non-neutral games and "
                f"outscored the away team by **{_env['home_edge']:.2f}** points "
                "on average. The home-edge slider starts at that average."
            ),
            home_team,
            point_scale,
            point_edge,
        ]
    )
    return home_team, point_edge, point_scale


@app.cell
def _(mo):
    mo.md("""
    **Away team.** This box builds the away-team menu for the league you picked and leaves the home team off the list. Changing the home team or the league rebuilds the menu.
    """)
    return


@app.cell
def _(games, home_team, league, league_games, mo, team_options):
    _df = league_games(games, league.value)
    _opts = {k: v for k, v in team_options(_df).items() if v != home_team.value}
    away_team = mo.ui.dropdown(
        options=_opts,
        value=next(iter(_opts)),
        label="Away team",
        searchable=True,
        allow_select_none=False,
    )
    away_team
    return (away_team,)


@app.cell
def _(mo):
    mo.md("""
    **Margin ratings.** This box gives every team an average scoring margin, with home games and away games mixed. It turns the gap between the two teams you picked, plus the home edge, into a home win chance on the same curve, now in points. It also lists the games those two teams played.
    """)
    return


@app.cell
def _(
    away_team,
    games,
    home_team,
    league,
    league_games,
    logistic_win_chance,
    mo,
    pl,
    point_edge,
    point_scale,
):
    _df = league_games(games, league.value)
    _home_rows = _df.select(
        pl.col("home_team_abbr").alias("abbr"),
        (pl.col("home_score") - pl.col("away_score")).alias("margin"),
    )
    _away_rows = _df.select(
        pl.col("away_team_abbr").alias("abbr"),
        (pl.col("away_score") - pl.col("home_score")).alias("margin"),
    )
    _ratings = (
        pl.concat([_home_rows, _away_rows])
        .group_by("abbr")
        .agg(pl.col("margin").mean().alias("margin_rating"), pl.len().alias("games"))
    )
    _by = {row["abbr"]: row for row in _ratings.iter_rows(named=True)}
    _home = _by[home_team.value]
    _away = _by[away_team.value]
    _gap = _home["margin_rating"] - _away["margin_rating"]
    _chance = logistic_win_chance(_gap + point_edge.value, point_scale.value)
    _meetings = _df.filter(
        (
            (pl.col("home_team_abbr") == home_team.value)
            & (pl.col("away_team_abbr") == away_team.value)
        )
        | (
            (pl.col("home_team_abbr") == away_team.value)
            & (pl.col("away_team_abbr") == home_team.value)
        )
    ).select(
        "game_date",
        "away_team_abbr",
        "away_score",
        "home_team_abbr",
        "home_score",
    )
    _picked_wins = _meetings.filter(pl.col("home_team_abbr") == home_team.value).filter(
        pl.col("home_score") > pl.col("away_score")
    ).height + _meetings.filter(pl.col("away_team_abbr") == home_team.value).filter(
        pl.col("away_score") > pl.col("home_score")
    ).height
    _played = _meetings.height
    if _played:
        _record = (
            f"They played **{_played}** time{'s' if _played != 1 else ''} in this "
            f"snapshot. {home_team.value} won **{_picked_wins}** of those games."
        )
    else:
        _record = "They did not play each other in this snapshot. The chance is for a game you are imagining."
    mo.vstack(
        [
            mo.md(
                f"**{home_team.value}** average margin: **{_home['margin_rating']:+.2f}** "
                f"over {_home['games']} games. "
                f"**{away_team.value}**: **{_away['margin_rating']:+.2f}** "
                f"over {_away['games']} games."
            ),
            mo.md(
                f"Home win chance at these settings: **{_chance:.1%}**. "
                f"Margin gap {_gap:+.2f}, plus a home edge of {point_edge.value:.1f} points, "
                f"divided by a scale of {point_scale.value:.1f}."
            ),
            mo.md(_record),
            _meetings,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    ## What to notice

    Two teams with the same rating give the home team whatever chance the
    home edge alone produces. A wide scale means you need a large rating gap
    before the chance moves far from one half.

    The margin rating uses the whole season, including games that come after
    the matchup you have in mind. The next lesson updates a rating one game
    at a time, so the number can change as the season goes along.

    Next: `02_updating_a_rating.py`.
    """)
    return


if __name__ == "__main__":
    app.run()
