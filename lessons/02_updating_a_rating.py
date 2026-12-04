import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="2. Updating a rating")


@app.cell
def _(mo):
    mo.md("""
    **Setup.** This box imports the libraries and loads the frozen games. It shows nothing. You do not change it.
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
    from course.ratings import run_elo

    games = load_games()
    return LEAGUES, alt, games, league_games, mo, pl, run_elo, team_options


@app.cell
def _(mo):
    mo.md("""
    # Updating a rating after a game

    Companion guide: [guides/02_updating_a_rating.md](https://github.com/WalrusQuant/sports-modeling-course/blob/main/guides/02_updating_a_rating.md).

    Lesson 1 turned a rating gap into a win chance. This lesson moves the
    ratings after each game.

    Every team starts at **1500**. Before a game, the win chance comes from
    the same curve as lesson 1. After the game, each rating takes a step:

    `new = old + K × (result − chance)`

    A win has result 1, a loss has result 0, and a tie has result 0.5.
    `K` is the step size. A win the model already expected moves the rating
    a little. A win the model thought was unlikely moves it a lot. The loser
    moves the other way by the same amount.

    Games are applied in date order. Two games on the same date go in game-id
    order. A neutral site does not get the home edge.
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    **League and step size.** This box builds the league menu and three sliders. The league starts at NBA. Step size K starts at 20. Scale, in rating points, starts at 200. Home edge, in rating points, starts at 30. Running it only puts those controls on the page.
    """)
    return


@app.cell
def _(LEAGUES, mo):
    league = mo.ui.dropdown(
        options=LEAGUES, value="NBA", label="League", allow_select_none=False
    )
    k_slider = mo.ui.slider(
        start=1,
        stop=60,
        step=1,
        value=20,
        label="Step size K",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    scale = mo.ui.slider(
        start=50,
        stop=400,
        step=10,
        value=200,
        label="Scale, in rating points",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    home_edge = mo.ui.slider(
        start=0,
        stop=100,
        step=1,
        value=30,
        label="Home edge, in rating points",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    mo.vstack([league, k_slider, scale, home_edge])
    return home_edge, k_slider, league, scale


@app.cell
def _(mo):
    mo.md("""
    **Team to follow.** This box builds a menu of teams in the league you picked. The chart in the next box follows that team. Changing the league rebuilds the menu.
    """)
    return


@app.cell
def _(games, league, league_games, mo, team_options):
    _opts = team_options(league_games(games, league.value))
    team = mo.ui.dropdown(
        options=_opts,
        value=next(iter(_opts)),
        label="Team to follow",
        searchable=True,
        allow_select_none=False,
    )
    team
    return (team,)


@app.cell
def _(mo):
    mo.md("""
    **Rating path.** This box walks the season in date order, then game id, and updates ratings with `new = old + K × (result − chance)`. It describes the team's first game, including the chance, the result, and the size of the step. The chart draws your K in blue and a step of K = 5 in orange.
    """)
    return


@app.cell
def _(alt, games, home_edge, k_slider, league, league_games, mo, pl, run_elo, scale, team):
    _df = league_games(games, league.value)
    _history, _final = run_elo(_df, k=k_slider.value, scale=scale.value, home_edge=home_edge.value)
    _slow, _ = run_elo(_df, k=5, scale=scale.value, home_edge=home_edge.value)
    _path = _history.filter(pl.col("team") == team.value).with_columns(
        pl.lit("Your step size").alias("step")
    )
    _slow_path = _slow.filter(pl.col("team") == team.value).with_columns(
        pl.lit("Slow step, K = 5").alias("step")
    )
    _chart_df = pl.concat([_path, _slow_path]).to_pandas()
    _chart = (
        alt.Chart(_chart_df)
        .mark_line()
        .encode(
            x=alt.X("game_date:T", title="Date"),
            y=alt.Y("rating_after:Q", title="Rating after the game"),
            color=alt.Color(
                "step:N",
                title="Step size",
                scale=alt.Scale(
                    domain=["Your step size", "Slow step, K = 5"],
                    range=["#1f4e79", "#e07a3d"],
                ),
            ),
            tooltip=["game_date", "opponent", "rating_before", "rating_after", "result", "expected"],
        )
        .properties(width=560, height=320)
    )
    _example = _path.row(0, named=True)
    _surprise = _example["result"] - _example["expected"]
    _outcome = {1.0: "won", 0.0: "lost", 0.5: "tied"}[_example["result"]]
    _where = "at home" if _example["is_home"] else "on the road"
    mo.vstack(
        [
            mo.md(
                f"**{team.value}** opened the season {_where} against "
                f"**{_example['opponent']}** on {_example['game_date']}. "
                f"{team.value}'s win chance was **{_example['expected']:.1%}**. "
                f"They {_outcome}, {_example['points_for']:.0f}–{_example['points_against']:.0f}. "
                f"The surprise was **{_surprise:+.2f}**, so the rating moved by "
                f"K × that surprise = **{k_slider.value * _surprise:+.1f}**, "
                f"from {_example['rating_before']:.1f} to {_example['rating_after']:.1f}."
            ),
            _chart,
            mo.md(
                "Blue is the step size on the slider. Orange is a slow step of K = 5 "
                "with the same scale and home edge. A large K swings after an upset. "
                "A small K keeps the rating close to where it started. Set the slider "
                "to 5 and the two lines lie on top of each other."
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    **Final ratings.** This box runs the same update again and lists each team's games, wins, win rate, and rating after its last game. A tie counts as half a win. The table is sorted by rating.
    """)
    return


@app.cell
def _(games, home_edge, k_slider, league, league_games, mo, pl, run_elo, scale):
    _df = league_games(games, league.value)
    _history, _final = run_elo(
        _df, k=k_slider.value, scale=scale.value, home_edge=home_edge.value
    )
    _summary = (
        _history.group_by("team")
        .agg(
            pl.col("result").sum().alias("wins"),
            pl.len().alias("games"),
            pl.col("rating_after").last().alias("rating"),
        )
        .with_columns((pl.col("wins") / pl.col("games")).round(3).alias("win_rate"))
        .select("team", "games", "wins", "win_rate", pl.col("rating").round(1))
        .sort("rating", descending=True)
    )
    _ties = _df.filter(pl.col("home_score") == pl.col("away_score")).height
    mo.vstack(
        [
            mo.md(
                "Final ratings for this step size, beside wins in the snapshot. "
                f"A tie counts as half a win in the update. "
                f"This {league.value} snapshot has **{_ties}** "
                f"{'tie' if _ties == 1 else 'ties'}."
            ),
            mo.ui.table(_summary, selection=None, page_size=16),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    ## What to notice

    K is the same for every game, so the same surprise moves the rating as
    much late in the season as early. Lesson 4 is different: imaginary games
    make each new game a smaller share of the total. K is how many rating
    points you are willing to move on a single surprise.

    Home edge lives in the chance, and it is added only for that game. It is
    kept out of the team rating, so a team is not marked stronger just for
    playing at home.

    The next lesson measures home edge, rest, and back-to-backs from the scores.

    Next: `03_home_rest_and_back_to_backs.py`.
    """)
    return


if __name__ == "__main__":
    app.run()
