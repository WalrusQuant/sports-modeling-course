import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="4. Bayesian updating")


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

    games = load_games()
    return LEAGUES, alt, games, league_games, mo, pl, team_options


@app.cell
def _(mo):
    mo.md("""
    # A prior, the games so far, and the posterior

    Companion guide: [guides/04_bayesian_updating.md](https://github.com/WalrusQuant/sports-modeling-course/blob/main/guides/04_bayesian_updating.md).

    A raw win rate after a handful of games can be 1.000 or 0.000. That is
    what happened. It is a shaky guess about the team.

    Start with a **prior**: before any games, treat the team as average.
    Give it `a` imaginary wins and `a` imaginary losses. After `w` real wins
    and `l` real losses, the **posterior** win rate is

    `(a + w) / (2a + w + l)`

    The posterior is the raw rate pulled toward one half. The pull is strong
    when `w + l` is small next to `2a`, and weak once the team has played
    many games. That is why a small sample gets pulled toward the prior:
    the imaginary games are still a large share of the total.

    A tie counts as half a win and half a loss. This snapshot has one tie, in the NFL.
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    **League and prior.** This box builds the league menu and the prior-strength slider. The league starts at NBA. The slider starts at 8, which is 8 imaginary wins and 8 imaginary losses. Running it only puts those controls on the page.
    """)
    return


@app.cell
def _(LEAGUES, mo):
    league = mo.ui.dropdown(
        options=LEAGUES, value="NBA", label="League", allow_select_none=False
    )
    prior_each = mo.ui.slider(
        start=1,
        stop=40,
        step=1,
        value=8,
        label="Prior strength: imaginary wins, and the same number of imaginary losses",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    mo.vstack([league, prior_each])
    return league, prior_each


@app.cell
def _(mo):
    mo.md("""
    **Team.** This box builds a menu of teams in the league you picked. The next boxes follow that team's games. Changing the league rebuilds the menu.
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
    **Games into the season.** This box lists the chosen team's games in date order and builds a slider for how far into that season to look. The slider starts at 10, or at the team's game count if the team played fewer than 10. It also prints how many games that team played.
    """)
    return


@app.cell
def _(games, league, league_games, mo, pl, team):
    _df = league_games(games, league.value)
    _home = _df.select(
        "game_date",
        "game_id",
        pl.col("home_team_abbr").alias("team"),
        (pl.col("home_score") - pl.col("away_score")).alias("margin"),
    )
    _away = _df.select(
        "game_date",
        "game_id",
        pl.col("away_team_abbr").alias("team"),
        (pl.col("away_score") - pl.col("home_score")).alias("margin"),
    )
    team_games = (
        pl.concat([_home, _away])
        .filter(pl.col("team") == team.value)
        .sort(["game_date", "game_id"])
    )
    through_game = mo.ui.slider(
        start=1,
        stop=team_games.height,
        step=1,
        value=min(10, team_games.height),
        label=f"Games into the season for {team.value}",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    mo.vstack([through_game, mo.md(f"{team.value} played {team_games.height} games in this snapshot.")])
    return team_games, through_game


@app.cell
def _(mo):
    mo.md("""
    **Raw rate and posterior.** This box walks the team's games and computes `(a + w) / (2a + w + l)`. A tie counts as half a win and half a loss. It prints the raw win rate and the posterior after the game you picked, and charts both for the whole season. Orange is the raw rate. Blue is the posterior.
    """)
    return


@app.cell
def _(alt, mo, pl, prior_each, team, team_games, through_game):
    def _posterior(wins: float, losses: float, prior: float) -> float:
        return (prior + wins) / (2 * prior + wins + losses)

    _rows = []
    _wins = 0.0
    _losses = 0.0
    for _i, _game in enumerate(team_games.iter_rows(named=True), start=1):
        if _game["margin"] > 0:
            _wins += 1.0
        elif _game["margin"] < 0:
            _losses += 1.0
        else:
            _wins += 0.5
            _losses += 0.5
        _rows.append(
            {
                "game_number": _i,
                "wins": _wins,
                "losses": _losses,
                "raw_win_rate": _wins / _i,
                "posterior_win_rate": _posterior(_wins, _losses, prior_each.value),
            }
        )
    _path = pl.DataFrame(_rows)
    _so_far = _path.filter(pl.col("game_number") <= through_game.value).row(-1, named=True)
    _long = _path.rename(
        {
            "raw_win_rate": "Raw win rate",
            "posterior_win_rate": "Posterior win rate",
        }
    ).unpivot(
        index="game_number",
        on=["Raw win rate", "Posterior win rate"],
        variable_name="which",
        value_name="win_rate",
    )
    _chart = (
        alt.Chart(_long.to_pandas())
        .mark_line()
        .encode(
            x=alt.X("game_number:Q", title="Games played"),
            y=alt.Y("win_rate:Q", title="Win rate", scale=alt.Scale(domain=[0, 1])),
            color=alt.Color(
                "which:N",
                title="",
                scale=alt.Scale(
                    domain=["Raw win rate", "Posterior win rate"],
                    range=["#e07a3d", "#1f4e79"],
                ),
            ),
        )
        .properties(width=560, height=320)
    )
    _raw = _so_far["raw_win_rate"]
    _post = _so_far["posterior_win_rate"]
    mo.vstack(
        [
            mo.md(
                f"After **{through_game.value}** games, {team.value} has "
                f"**{_so_far['wins']:.1f}** wins and **{_so_far['losses']:.1f}** losses. "
                f"Raw win rate: **{_raw:.1%}**. "
                f"Posterior, with {prior_each.value} imaginary wins and "
                f"{prior_each.value} imaginary losses: **{_post:.1%}**."
            ),
            mo.md(
                f"The imaginary games are "
                f"**{2 * prior_each.value} / {2 * prior_each.value + through_game.value:.0f}** "
                f"= **{(2 * prior_each.value) / (2 * prior_each.value + through_game.value):.0%}** "
                "of the games in the posterior. That share is why the blue line "
                "stays nearer one half early on, then follows the orange line "
                "once the real games outnumber the prior."
            ),
            _chart,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    **Same sample size.** This box finds the fewest games any team in the league played, and builds a slider that cannot go past that count. The lowest setting is 5. It opens at 15, or at that minimum if the minimum is smaller. Every team can be lined up after the same number of games.
    """)
    return


@app.cell
def _(games, league, league_games, mo, pl):
    _df = league_games(games, league.value)
    _home = _df.select(
        "game_date",
        "game_id",
        pl.col("home_team_abbr").alias("team"),
        (pl.col("home_score") - pl.col("away_score")).alias("margin"),
    )
    _away = _df.select(
        "game_date",
        "game_id",
        pl.col("away_team_abbr").alias("team"),
        (pl.col("away_score") - pl.col("home_score")).alias("margin"),
    )
    _counts = pl.concat([_home, _away]).group_by("team").len()
    _min_games = int(_counts["len"].min())
    snapshot_n = mo.ui.slider(
        start=5,
        stop=_min_games,
        step=1,
        value=min(15, _min_games),
        label="Compare every team after this many games",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    mo.vstack(
        [
            mo.md(
                f"Every {league.value} team played at least **{_min_games}** games, "
                "so this slider can line them up at the same sample size."
            ),
            snapshot_n,
        ]
    )
    return (snapshot_n,)


@app.cell
def _(mo):
    mo.md("""
    **Every team.** This box takes each team's first games, up to the sample-size slider, and plots raw win rate against the posterior. The dashed line is where those two would match. Raise the prior and the dots move toward one half. Raise the game count and they drift toward the line.
    """)
    return


@app.cell
def _(alt, games, league, league_games, mo, pl, prior_each, snapshot_n):
    _df = league_games(games, league.value)
    _home = _df.select(
        "game_date",
        "game_id",
        pl.col("home_team_abbr").alias("team"),
        (pl.col("home_score") - pl.col("away_score")).alias("margin"),
    )
    _away = _df.select(
        "game_date",
        "game_id",
        pl.col("away_team_abbr").alias("team"),
        (pl.col("away_score") - pl.col("home_score")).alias("margin"),
    )
    _long = pl.concat([_home, _away]).sort(["team", "game_date", "game_id"])
    _first = _long.with_columns(pl.col("margin").cum_count().over("team").alias("n")).filter(
        pl.col("n") <= snapshot_n.value
    )
    _records = _first.group_by("team").agg(
        pl.when(pl.col("margin") > 0).then(1.0).when(pl.col("margin") < 0).then(0.0).otherwise(0.5).sum().alias("wins"),
        pl.len().alias("games"),
    ).with_columns(
        (pl.col("games") - pl.col("wins")).alias("losses"),
        (pl.col("wins") / pl.col("games")).alias("raw_win_rate"),
    ).with_columns(
        (
            (prior_each.value + pl.col("wins"))
            / (2 * prior_each.value + pl.col("games"))
        ).alias("posterior_win_rate")
    )
    _scatter = (
        alt.Chart(_records.to_pandas())
        .mark_circle(size=80, color="#1f4e79")
        .encode(
            x=alt.X("raw_win_rate:Q", title="Raw win rate", scale=alt.Scale(domain=[0, 1])),
            y=alt.Y(
                "posterior_win_rate:Q",
                title="Posterior win rate",
                scale=alt.Scale(domain=[0, 1]),
            ),
            tooltip=["team", "wins", "losses", "raw_win_rate", "posterior_win_rate"],
        )
    )
    _guide = (
        alt.Chart(pl.DataFrame({"raw_win_rate": [0.0, 1.0], "posterior_win_rate": [0.0, 1.0]}).to_pandas())
        .mark_line(strokeDash=[4, 4], color="#8a8f98")
        .encode(x="raw_win_rate:Q", y="posterior_win_rate:Q")
    )
    mo.vstack(
        [
            mo.md(
                f"Each dot is a team after **{snapshot_n.value}** games. "
                "The dashed line is where the posterior would equal the raw rate. "
                "Dots sit closer to one half than to that line. Raise the prior "
                "strength and they bunch tighter. Raise the game count and they "
                "drift toward the line, because the prior is a smaller share of the total."
            ),
            (_guide + _scatter).properties(width=480, height=480),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    ## What to notice

    The prior is a choice. A larger `a` says you need more games before you
    let a hot or cold start move your estimate. A smaller `a` lets the first
    weeks speak louder.

    The same pull shows up in the points model in the next lesson: a team's
    average is mixed with the league average, and the mix weight is a count
    of imaginary games.

    Next: `05_margin_and_total.py`.
    """)
    return


if __name__ == "__main__":
    app.run()
