import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="8. Checking a model")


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
    import numpy as np
    import polars as pl

    _root = mo.notebook_dir()
    if _root is None:
        raise RuntimeError("This lesson needs its folder to find the data files.")
    _repo = _root.parent
    if str(_repo) not in sys.path:
        sys.path.insert(0, str(_repo))

    from course.data import LEAGUES, league_games, load_games
    from course.ratings import season_environment, walk_forward

    games = load_games()
    return (
        LEAGUES,
        alt,
        games,
        league_games,
        mo,
        np,
        pl,
        season_environment,
        walk_forward,
    )


@app.cell
def _(mo):
    mo.md("""
    # Checking a model

    Companion guide: [guides/08_checking_a_model.md](https://github.com/WalrusQuant/sports-modeling-course/blob/main/guides/08_checking_a_model.md).

    A chance is useful when the things you called 70% really happen about
    70% of the time, and when the chances you wrote down score well against
    the results.

    This lesson walks the season in order. Before each game, offense and
    defense use only games already played, shrunk toward the league scoring
    level. The home bump, the width of margins, and that league scoring
    level stay fixed for the pass. You set the first two. The scoring level
    is the season average in the snapshot.

    **Calibration** groups games by the chance you gave the home team and
    asks how often the home team won.

    **Log loss** scores the chances. For each game it takes the negative
    log of the chance you gave to the result that happened. A result you
    called likely costs a little. A result you called rare costs a lot.
    The number below is the average of those costs. Smaller is better.

    Ties have no 0/1 winner, so they are left out of both scores. This
    snapshot has one tie, in the NFL. Chances are capped between 0.1% and
    99.9% inside the log loss, so a single extreme chance cannot make the
    average infinite.
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    **League.** This box builds the league menu. It starts at NBA. Changing the league changes which games are scored and where the sliders start.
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
    **Three sliders.** This box builds imaginary games, the home bump, and the width of margins. Imaginary games starts at 10. The home bump starts at that league's average home margin. The width starts at the standard deviation of home margins. The note above the sliders prints those measured starting points. These sliders change the model.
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
                f"Starting points, measured on all non-neutral {league.value} games: "
                f"home margin **{_env['home_edge']:.2f}**, "
                f"margin width **{_env['margin_std']:.2f}**, "
                f"home win rate **{_env['home_win_rate']:.1%}**."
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
    **Calibration and log loss.** This box walks the season in order and scores the pregame home-win chance against the result. It prints four log losses: this model, always one half, the season home-win rate, and a home-win rate from games already played. The chart bins those chances. A tie has no winner, so it is left out.
    """)
    return


@app.cell
def _(
    alt,
    games,
    home_edge,
    league,
    league_games,
    mo,
    np,
    pl,
    prior_games,
    season_environment,
    sigma,
    walk_forward,
):
    _df = league_games(games, league.value)
    _env = season_environment(_df)
    _preds = walk_forward(
        _df,
        prior_games=prior_games.value,
        home_edge=home_edge.value,
        sigma=sigma.value,
        league_ppg=_env["points_per_team"],
    )
    _scored = _preds.filter(pl.col("result").is_not_null())
    _y = _scored["result"].to_numpy().astype(float)
    _p = np.clip(_scored["p_home"].to_numpy().astype(float), 1e-3, 1 - 1e-3)

    def _log_loss(prob: np.ndarray) -> float:
        return float(-np.mean(_y * np.log(prob) + (1 - _y) * np.log(1 - prob)))

    _model = _log_loss(_p)
    _coin = _log_loss(np.full(len(_y), 0.5))
    _home_rate = float(_y.mean())
    _const = _log_loss(np.full(len(_y), np.clip(_home_rate, 1e-3, 1 - 1e-3)))
    _expanding = np.empty(len(_y))
    _expanding[0] = 0.5
    if len(_y) > 1:
        _expanding[1:] = np.cumsum(_y)[:-1] / np.arange(1, len(_y))
    _running = _log_loss(np.clip(_expanding, 1e-3, 1 - 1e-3))

    _edges = np.linspace(0.0, 1.0, 11)
    _bins = []
    for _i in range(len(_edges) - 1):
        if _i == len(_edges) - 2:
            _mask = (_p >= _edges[_i]) & (_p <= _edges[_i + 1])
        else:
            _mask = (_p >= _edges[_i]) & (_p < _edges[_i + 1])
        _n = int(_mask.sum())
        if _n == 0:
            continue
        _bins.append(
            {
                "from_chance": round(float(_edges[_i]), 1),
                "to_chance": round(float(_edges[_i + 1]), 1),
                "games": _n,
                "average_chance": round(float(_p[_mask].mean()), 3),
                "home_wins": round(float(_y[_mask].mean()), 3),
            }
        )
    _bin_table = pl.DataFrame(_bins)
    _dots = (
        alt.Chart(_bin_table.to_pandas())
        .mark_circle(color="#1f4e79", size=90)
        .encode(
            x=alt.X("average_chance:Q", title="Average chance given to the home team", scale=alt.Scale(domain=[0, 1])),
            y=alt.Y("home_wins:Q", title="Share of games the home team won", scale=alt.Scale(domain=[0, 1])),
            size=alt.Size("games:Q", title="Games"),
            tooltip=["from_chance", "to_chance", "games", "average_chance", "home_wins"],
        )
    )
    _line = (
        alt.Chart(pl.DataFrame({"average_chance": [0.0, 1.0], "home_wins": [0.0, 1.0]}).to_pandas())
        .mark_line(strokeDash=[4, 4], color="#8a8f98")
        .encode(x="average_chance:Q", y="home_wins:Q")
    )
    mo.vstack(
        [
            mo.md(
                f"Scored games: **{len(_y)}** of {_preds.height}. "
                f"Log loss of this model: **{_model:.3f}**. "
                f"Always one half: **{_coin:.3f}**. "
                f"Always the season home-win rate ({_home_rate:.1%}): **{_const:.3f}**. "
                f"Home-win rate from games already played: **{_running:.3f}**."
            ),
            mo.md(
                "On the chart, a dot on the dashed line means that bin won as "
                "often as the chance said. A dot above the line means the home "
                "team won more often than the chance. A dot below means the "
                "home team won less often. Small dots are thin bins and will jump."
            ),
            (_line + _dots).properties(width=480, height=480),
            _bin_table,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    ## What to notice

    A smaller margin width pushes favorites toward 0 and 1. That can help
    the log loss when favorites really do win, and it can hurt when a bin
    of "sure things" loses more often than the chance allows. A larger width
    keeps chances nearer one half. The log loss then sits closer to the
    coin-flip score, and the dots have less room to leave the middle of the chart.

    More imaginary games do the same kind of thing to team ratings: early
    results move the chance less. That is the prior from lesson 4, now
    inside a check against games the rating had not seen yet.

    The home bump and the margin width are still taken from the whole
    season when you leave the sliders at their starting points. Move them
    if you want the check to use a bump you chose yourself.

    The next lesson keeps this check and sets the model's pregame chance
    next to the DraftKings closing price on the same games.

    Next: `09_grading_against_the_closing_line.py`.
    """)
    return


if __name__ == "__main__":
    app.run()
