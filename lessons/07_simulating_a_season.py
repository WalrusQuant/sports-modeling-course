import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="7. Simulating a season")


@app.cell
def _(mo):
    mo.md("""
    **Setup.** This box imports the libraries and loads the frozen games. It shows nothing. You do not change it. It does not replay the schedule yet.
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

    from course.data import LEAGUES, league_games, load_games, team_options
    from course.ratings import actual_wins, game_probabilities, season_environment, simulate_wins

    games = load_games()
    return (
        LEAGUES,
        actual_wins,
        alt,
        game_probabilities,
        games,
        league_games,
        mo,
        np,
        pl,
        season_environment,
        simulate_wins,
        team_options,
    )


@app.cell
def _(mo):
    mo.md("""
    # Simulating a season

    Companion guide: [guides/07_simulating_a_season.md](https://github.com/WalrusQuant/sports-modeling-course/blob/main/guides/07_simulating_a_season.md).

    A win chance is one game. A season is the whole schedule. Simulation
    turns the chances into season records: for each game, draw a random
    number and give the home team the win when the draw is below that
    team's chance. Repeat the schedule many times.

    The chances here come from the points model in lesson 5. Offense and
    defense are fit to the **whole** season, then every game on that same
    schedule is replayed. The actual season is one draw from strengths that
    were estimated on these very games. The spread of simulated wins is the
    luck around those strengths. Lesson 8 checks chances that use only
    earlier games.

    Each simulated game has a winner. The one tied NFL game in the snapshot
    counts as half a win for each team in the actual column.
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    **League.** This box builds the league menu. It starts at NBA. Changing the league changes the sliders' starting points and the team list below.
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
    **Model and simulation sliders.** This box builds the three lesson 5 sliders, plus how many seasons to replay and the random seed. Imaginary games starts at 10. The home bump starts at that league's average home margin. The width starts at the standard deviation of home margins. Simulated seasons starts at 80. The seed starts at 1.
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
    n_sims = mo.ui.slider(
        start=20,
        stop=200,
        step=10,
        value=80,
        label="Simulated seasons",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    seed = mo.ui.slider(
        start=0,
        stop=50,
        step=1,
        value=1,
        label="Random seed",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    mo.vstack([prior_games, home_edge, sigma, n_sims, seed])
    return home_edge, n_sims, prior_games, seed, sigma


@app.cell
def _(mo):
    mo.md("""
    **Team.** This box builds a menu of teams in the league you picked. The histogram follows that team. Changing the league rebuilds the menu.
    """)
    return


@app.cell
def _(games, league, league_games, mo, team_options):
    _opts = team_options(league_games(games, league.value))
    team = mo.ui.dropdown(
        options=_opts,
        value=next(iter(_opts)),
        label="Team",
        searchable=True,
        allow_select_none=False,
    )
    team
    return (team,)


@app.cell
def _(mo):
    mo.md("""
    **Replays.** This box fits offense and defense to the whole season, gives every game a home-win chance, and replays the schedule. The bars are simulated win totals for the team you picked. The orange line is that team's actual wins. The table lists every team, with the mean and the 10th-to-90th range.
    """)
    return


@app.cell
def _(
    actual_wins,
    alt,
    game_probabilities,
    games,
    home_edge,
    league,
    league_games,
    mo,
    n_sims,
    np,
    pl,
    prior_games,
    seed,
    sigma,
    simulate_wins,
    team,
):
    _df = league_games(games, league.value)
    _probs, _fitted = game_probabilities(_df, prior_games.value, home_edge.value, sigma.value)
    _p = _probs.sort(["game_date", "game_id"])["p_home"].to_numpy()
    _teams, _wins = simulate_wins(_df, _p, n_sims.value, seed.value)
    _actual = actual_wins(_df)
    _names = {row["abbr"]: row["name"] for row in _actual.iter_rows(named=True)}
    _actual_map = {row["abbr"]: row["wins"] for row in _actual.iter_rows(named=True)}
    _rows = []
    for _i, _abbr in enumerate(_teams):
        _col = _wins[:, _i]
        _rows.append(
            {
                "team": _abbr,
                "name": _names[_abbr],
                "actual_wins": round(float(_actual_map[_abbr]), 1),
                "mean_simulated_wins": round(float(_col.mean()), 1),
                "p10": round(float(np.quantile(_col, 0.10)), 1),
                "p90": round(float(np.quantile(_col, 0.90)), 1),
            }
        )
    _table = pl.DataFrame(_rows).sort("actual_wins", descending=True)
    _team_i = _teams.index(team.value)
    _sample = _wins[:, _team_i]
    _hist = (
        pl.DataFrame({"simulated_wins": _sample})
        .group_by("simulated_wins")
        .len()
        .rename({"len": "seasons"})
        .sort("simulated_wins")
    )
    _bars = (
        alt.Chart(_hist.to_pandas())
        .mark_bar(color="#1f4e79")
        .encode(
            x=alt.X("simulated_wins:Q", title=f"{team.value} wins in a simulated season"),
            y=alt.Y("seasons:Q", title="Simulated seasons"),
        )
    )
    _actual_line = (
        alt.Chart(pl.DataFrame({"actual_wins": [_actual_map[team.value]]}).to_pandas())
        .mark_rule(color="#e07a3d", size=2)
        .encode(x="actual_wins:Q")
    )
    _row = _table.filter(pl.col("team") == team.value).row(0, named=True)
    mo.vstack(
        [
            mo.md(
                f"**{team.value}** won **{_row['actual_wins']}** games in the snapshot. "
                f"Across {n_sims.value} replays the mean is **{_row['mean_simulated_wins']}**, "
                f"and 80% of replays fall between **{_row['p10']}** and **{_row['p90']}**. "
                "The orange line is the actual win total."
            ),
            (_bars + _actual_line).properties(width=560, height=280),
            mo.md(
                "A wide bar chart means the schedule still had a lot of room for "
                "luck at these chances. A narrow chart means the chances were "
                "already extreme, so most replays land in the same place. "
                "Change the margin width or the imaginary-game count and watch the width move."
            ),
            mo.ui.table(_table, selection=None, page_size=16),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    ## What to notice

    The simulated mean is a typical win total for these ratings on this
    schedule. It is a replay of the season, not a forecast made before the
    games, and it does not have to match the actual total. Some actual
    totals sit near the mean. Some sit outside the 10th-to-90th range.
    That range is the luck still left in the schedule: how many wins this
    strength might have produced on another roll.

    Change the seed to draw a new set of seasons. The percentiles should
    stay in the same neighborhood. If they jump around, add more simulated seasons.

    Next: `08_checking_a_model.py`.
    """)
    return


if __name__ == "__main__":
    app.run()
