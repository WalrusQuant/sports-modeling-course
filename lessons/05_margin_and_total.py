import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="5. Margin and total")


@app.cell
def _(mo):
    mo.md("""
    **Setup.** This box imports the libraries and loads the frozen games. It shows nothing. You do not change it. It does not fit the offense and defense ratings yet.
    """)
    return


@app.cell
def _():
    import sys

    import altair as alt
    import marimo as mo
    import polars as pl

    _root = mo.notebook_dir()
    if _root is None:
        raise RuntimeError("This lesson needs its folder to find the data files.")
    _repo = _root.parent
    if str(_repo) not in sys.path:
        sys.path.insert(0, str(_repo))

    from course.data import LEAGUES, league_games, load_games, team_options
    from course.ratings import (
        fit_team_points,
        normal_win_chance,
        predict_points,
        season_environment,
    )

    games = load_games()
    return (
        LEAGUES,
        alt,
        fit_team_points,
        games,
        league_games,
        mo,
        normal_win_chance,
        pl,
        predict_points,
        season_environment,
        team_options,
    )


@app.cell
def _(mo):
    mo.md("""
    # Margin and total

    Companion guide: [guides/05_margin_and_total.md](https://github.com/WalrusQuant/sports-modeling-course/blob/main/guides/05_margin_and_total.md).

    A win and a loss throw the score away. A one-point win and a twenty-point
    win become the same result. The score has two extra pieces:

    - **Margin**: home score minus away score. Who won, and by how many.
    - **Total**: home score plus away score. How many points the game produced.

    This lesson gives each team an offense (points scored per game) and a
    defense (points allowed per game). Both are levels near the league
    scoring level. A prediction adds the home team's offense to the points
    the away team allows, then subtracts the league level once, so that
    average is not counted twice:

    `home points = home offense + away defense − league points per team + home bump / 2`

    `away points = away offense + home defense − league points per team − home bump / 2`

    Averaging those two levels instead would cut the gap between a strong
    team and a weak team about in half. Margin is the difference. Total is
    the sum. The home bump is taken out of the season averages first, then
    put back for a home game, so it is not counted twice. Neutral sites get
    a bump of zero.

    The averages are pulled toward the league scoring level by a number of
    imaginary games, the same idea as the prior in lesson 4.
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    **League.** This box builds the league menu. It starts at NBA. Changing the league changes the charts, the sliders, and the teams below.
    """)
    return


@app.cell
def _(LEAGUES, mo):
    league = mo.ui.dropdown(
        options=LEAGUES, value="NBA", label="League", allow_select_none=False
    )
    league
    return (league,)


@app.cell
def _(mo):
    mo.md("""
    **Margin and total charts.** This box histograms the home margin and the total points for every game in the league. It also names the closest home win and the largest home-win margin, which a win-loss record would treat as the same result.
    """)
    return


@app.cell
def _(alt, games, league, league_games, mo, pl):
    _df = league_games(games, league.value)
    _scores = _df.select(
        (pl.col("home_score") - pl.col("away_score")).alias("margin"),
        (pl.col("home_score") + pl.col("away_score")).alias("total"),
    )
    _margin_chart = (
        alt.Chart(_scores.to_pandas())
        .mark_bar(color="#1f4e79")
        .encode(
            x=alt.X("margin:Q", bin=alt.Bin(maxbins=30), title="Home margin"),
            y=alt.Y("count()", title="Games"),
        )
        .properties(width=280, height=220, title="Margin")
    )
    _total_chart = (
        alt.Chart(_scores.to_pandas())
        .mark_bar(color="#e07a3d")
        .encode(
            x=alt.X("total:Q", bin=alt.Bin(maxbins=30), title="Total points"),
            y=alt.Y("count()", title="Games"),
        )
        .properties(width=280, height=220, title="Total")
    )
    _home_wins = _df.filter(pl.col("home_score") > pl.col("away_score")).with_columns(
        (pl.col("home_score") - pl.col("away_score")).alias("margin")
    )
    _close = _home_wins.sort("margin").row(0, named=True)
    _blowout = _home_wins.sort("margin", descending=True).row(0, named=True)
    mo.vstack(
        [
            mo.md(f"Every completed {league.value} regular-season game in the snapshot."),
            mo.hstack([_margin_chart, _total_chart], justify="start"),
            mo.md(
                f"A win-only record treats these two home wins as the same result. "
                f"On {_close['game_date']}, {_close['away_team_abbr']} at "
                f"{_close['home_team_abbr']} finished "
                f"**{_close['away_score']}–{_close['home_score']}** "
                f"(margin {_close['margin']}). "
                f"On {_blowout['game_date']}, {_blowout['away_team_abbr']} at "
                f"{_blowout['home_team_abbr']} finished "
                f"**{_blowout['away_score']}–{_blowout['home_score']}** "
                f"(margin {_blowout['margin']})."
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    **Three sliders.** This box builds imaginary games, the home bump, and the width of margins. Imaginary games starts at 10. The home bump starts at that league's average home margin. The width starts at the standard deviation of home margins. The note above the sliders prints those measured starting points.
    """)
    return


@app.cell
def _(games, league, league_games, mo, season_environment):
    _env = season_environment(league_games(games, league.value))
    prior_games = mo.ui.slider(
        start=1,
        stop=40,
        step=1,
        value=10,
        label="Imaginary games at the league average",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    home_edge = mo.ui.slider(
        start=0.0,
        stop=8.0,
        step=0.1,
        value=float(min(8.0, max(0.0, round(_env["home_edge"], 1)))),
        label="Home bump, in points",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    sigma = mo.ui.slider(
        start=0.5,
        stop=40.0,
        step=0.5,
        value=float(max(0.5, round(_env["margin_std"] * 2) / 2)),
        label="Width of margins, in points",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    mo.vstack(
        [
            mo.md(
                f"The home bump starts at this league's average home margin "
                f"({_env['home_edge']:.2f}). The width starts at the standard "
                f"deviation of home margins ({_env['margin_std']:.2f}). "
                "Both are measured on the whole snapshot. Team offense and "
                "defense below also use the whole season, then get shrunk."
            ),
            prior_games,
            home_edge,
            sigma,
        ]
    )
    return home_edge, prior_games, sigma


@app.cell
def _(mo):
    mo.md("""
    **Home team.** This box builds the home-team menu for the league you picked. Changing the league rebuilds the menu.
    """)
    return


@app.cell
def _(games, league, league_games, mo, team_options):
    _opts = team_options(league_games(games, league.value))
    home_team = mo.ui.dropdown(
        options=_opts,
        value=next(iter(_opts)),
        label="Home team",
        searchable=True,
        allow_select_none=False,
    )
    home_team
    return (home_team,)


@app.cell
def _(mo):
    mo.md("""
    **Away team.** This box builds the away-team menu and leaves the home team off the list. Changing the home team or the league rebuilds the menu.
    """)
    return


@app.cell
def _(games, home_team, league, league_games, mo, team_options):
    _opts = {
        k: v
        for k, v in team_options(league_games(games, league.value)).items()
        if v != home_team.value
    }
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
    **Predicted score.** This box fits offense and defense on the whole season, shrunk by the imaginary games, with the home bump removed before the averaging. It predicts a home score and an away score for the two teams, then a margin, a total, and the chance the margin is positive. It also lists their meetings and the season ratings.
    """)
    return


@app.cell
def _(
    away_team,
    fit_team_points,
    games,
    home_edge,
    home_team,
    league,
    league_games,
    mo,
    normal_win_chance,
    pl,
    predict_points,
    prior_games,
    sigma,
):
    _df = league_games(games, league.value)
    _fitted, _league_ppg = fit_team_points(_df, prior_games.value, home_edge.value)
    _by = {row["abbr"]: row for row in _fitted.iter_rows(named=True)}
    _home = _by[home_team.value]
    _away = _by[away_team.value]
    _hp, _ap = predict_points(
        _home["offense"],
        _home["defense"],
        _away["offense"],
        _away["defense"],
        home_edge.value,
        _league_ppg,
    )
    _chance = normal_win_chance(_hp - _ap, sigma.value)
    _meetings = _df.filter(
        (
            (pl.col("home_team_abbr") == home_team.value)
            & (pl.col("away_team_abbr") == away_team.value)
        )
        | (
            (pl.col("home_team_abbr") == away_team.value)
            & (pl.col("away_team_abbr") == home_team.value)
        )
    ).select("game_date", "away_team_abbr", "away_score", "home_team_abbr", "home_score")
    _show = _fitted.select(
        "abbr",
        "name",
        "games",
        pl.col("offense").round(2),
        pl.col("defense").round(2),
        pl.col("margin_rating").round(2),
    )
    mo.vstack(
        [
            mo.md(
                f"League scoring level after the home bump is removed: "
                f"**{_league_ppg:.2f}** points per team per game."
            ),
            mo.md(
                f"**{home_team.value}** offense {_home['offense']:.1f}, "
                f"defense {_home['defense']:.1f}. "
                f"**{away_team.value}** offense {_away['offense']:.1f}, "
                f"defense {_away['defense']:.1f}."
            ),
            mo.md(
                f"Predicted score: **{home_team.value} {_hp:.1f}, {away_team.value} {_ap:.1f}**. "
                f"Margin **{_hp - _ap:+.1f}**. Total **{_hp + _ap:.1f}**. "
                f"Chance the margin is positive, using a bell curve of width "
                f"{sigma.value:.1f}: **{_chance:.1%}**."
            ),
            mo.md(
                "A smaller width makes that chance more extreme. A larger width "
                "pulls it back toward one half, even when the predicted margin stays put. "
                "More imaginary games pull both teams toward the league average, "
                "so the predicted margin moves toward the home bump."
            ),
            mo.md("Games these two teams played in the snapshot:"),
            _meetings if _meetings.height else mo.md("They did not play each other."),
            mo.md("Season ratings, strongest margin first."),
            mo.ui.table(_show, selection=None, page_size=12),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    ## What to notice

    Margin and total answer different questions. Two strong offenses can
    produce a large total and a small margin. A strong team against a weak
    team can produce a large margin without a strange total.

    These ratings use every game in the season, so they describe the season
    you already have. Lesson 8 builds the same kind of rating from earlier
    games only, and then checks the chances.

    NHL scores in this file include overtime and shootout winners. The margin
    is the final score in the file. The lesson does not model the shootout
    as its own step.

    Next: `06_player_ratings.py`.
    """)
    return


if __name__ == "__main__":
    app.run()
