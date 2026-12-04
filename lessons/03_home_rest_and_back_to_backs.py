import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="3. Home, rest, and back-to-backs")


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

    from course.data import LEAGUES, league_games, load_games
    from course.ratings import season_environment

    games = load_games()
    return LEAGUES, alt, games, league_games, mo, pl, season_environment


@app.cell
def _(mo):
    mo.md("""
    # Home advantage, rest, and back-to-backs

    Companion guide: [guides/03_home_rest_and_back_to_backs.md](https://github.com/WalrusQuant/sports-modeling-course/blob/main/guides/03_home_rest_and_back_to_backs.md).

    A rating that ignores the calendar treats every game as the same kind of
    game. The scores in the snapshot say otherwise. Home teams win more often
    than away teams. Teams that played yesterday often score a bit worse than
    teams that had a day off.

    **Days since the previous game** is the calendar gap. A gap of 1 means
    the previous game was yesterday: a back-to-back. A gap of 0 is a second
    game on the same day. The first game of the season has no previous game,
    so it stays out of the rest chart.
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    **Home table.** This box measures every league, with neutral-site games left out. It shows the home win rate, the average home margin, and the ties. The margin is home score minus away score. There is no slider in this box.
    """)
    return


@app.cell
def _(games, mo, pl, season_environment):
    _rows = []
    for _league in ["MLB", "NBA", "NFL", "NHL"]:
        _env = season_environment(games.filter(pl.col("league") == _league))
        _rows.append(
            {
                "league": _league,
                "non_neutral_games": int(_env["games"]),
                "neutral_games_left_out": int(_env["neutral_games"]),
                "home_win_rate": round(_env["home_win_rate"], 3),
                "average_home_margin": round(_env["home_edge"], 2),
                "ties": int(_env["ties"]),
            }
        )
    mo.vstack(
        [
            mo.md(
                "Home win rate and average home margin, with neutral-site games "
                "left out. The margin is home score minus away score."
            ),
            pl.DataFrame(_rows),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    The home bump is not the same size in every league. In a low-scoring
    league the average margin can sit close to zero even when the home team
    wins a bit more than half the games, because many games are decided by
    one run or one goal.

    Use the league menu for the rest charts. The short-rest slider is the
    longest gap that still counts as a short rest: the previous game was
    at most that many days ago. A setting of 1 counts a second game on the
    same day (gap 0) and a back-to-back (gap 1).
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    **League and short rest.** This box builds the league menu and the short-rest slider. The league starts at NBA. The slider starts at 1, and it runs from 1 to 4. A gap of that many days or fewer counts as a short rest in the boxes below.
    """)
    return


@app.cell
def _(LEAGUES, mo):
    league = mo.ui.dropdown(
        options=LEAGUES, value="NBA", label="League", allow_select_none=False
    )
    short_rest = mo.ui.slider(
        start=1,
        stop=4,
        step=1,
        value=1,
        label="Short rest: previous game was at most this many days ago",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    mo.vstack([league, short_rest])
    return league, short_rest


@app.cell
def _(mo):
    mo.md("""
    **Rest chart.** This box counts days since each team's previous game and charts the average scoring margin for each gap. A team's first game has no gap, so it stays out. The text counts back-to-backs and same-day second games, then compares short rest with a longer gap at the slider setting.
    """)
    return


@app.cell
def _(alt, games, league, league_games, mo, pl, short_rest):
    _df = league_games(games, league.value)
    _home = _df.select(
        "game_id",
        "game_date",
        pl.col("home_team_abbr").alias("team"),
        (pl.col("home_score") - pl.col("away_score")).alias("margin"),
        pl.lit(True).alias("is_home"),
        "neutral_site",
        (pl.col("home_score") > pl.col("away_score")).alias("home_won"),
    )
    _away = _df.select(
        "game_id",
        "game_date",
        pl.col("away_team_abbr").alias("team"),
        (pl.col("away_score") - pl.col("home_score")).alias("margin"),
        pl.lit(False).alias("is_home"),
        "neutral_site",
        (pl.col("home_score") > pl.col("away_score")).alias("home_won"),
    )
    _long = pl.concat([_home, _away]).sort(["team", "game_date", "game_id"])
    _long = _long.with_columns(
        pl.col("game_date").diff().over("team").dt.total_days().alias("days_since_previous")
    )
    _with_gap = _long.filter(pl.col("days_since_previous").is_not_null())
    _bucket = (
        pl.when(pl.col("days_since_previous") <= 0)
        .then(pl.lit("0 same day"))
        .when(pl.col("days_since_previous") >= 6)
        .then(pl.lit("6+"))
        .otherwise(pl.col("days_since_previous").cast(pl.Utf8))
        .alias("gap")
    )
    _by_gap = (
        _with_gap.with_columns(_bucket)
        .group_by("gap")
        .agg(
            pl.len().alias("team_games"),
            pl.col("margin").mean().round(2).alias("average_margin"),
        )
        .sort("gap")
    )
    _chart = (
        alt.Chart(_by_gap.to_pandas())
        .mark_bar(color="#1f4e79")
        .encode(
            x=alt.X("gap:N", title="Days since the previous game", sort=_by_gap["gap"].to_list()),
            y=alt.Y("average_margin:Q", title="Average scoring margin"),
            tooltip=["gap", "team_games", "average_margin"],
        )
        .properties(width=560, height=300)
    )
    _b2b = _with_gap.filter(pl.col("days_since_previous") == 1).height
    _same_day = _with_gap.filter(pl.col("days_since_previous") == 0).height
    _short = _with_gap.filter(pl.col("days_since_previous") <= short_rest.value)
    _longer = _with_gap.filter(pl.col("days_since_previous") > short_rest.value)
    mo.vstack(
        [
            mo.md(
                f"In {league.value}, **{_b2b}** team-games came the day after another "
                f"game, and **{_same_day}** were a second game on the same day. "
                f"The chart uses **{_with_gap.height}** team-games that had a previous game."
            ),
            _chart,
            mo.md(
                f"Short rest is a gap of 0 through {short_rest.value}: "
                f"**{_short.height}** team-games, average margin "
                f"**{float(_short['margin'].mean()) if _short.height else float('nan'):+.2f}**. "
                f"A longer gap: **{_longer.height}** team-games, average margin "
                f"**{float(_longer['margin'].mean()) if _longer.height else float('nan'):+.2f}**."
            ),
            _by_gap,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    **Short-rest split.** This box splits the non-neutral games into four groups: both teams on a short rest, only the home team, only the away team, and neither. Each game is in one row. The gap still counts a neutral-site game as a previous game. Moving the slider changes who lands in each row.
    """)
    return


@app.cell
def _(games, league, league_games, mo, pl, short_rest):
    _all = league_games(games, league.value)
    _home = _all.select(
        "game_id",
        "game_date",
        pl.col("home_team_abbr").alias("team"),
        pl.lit("home").alias("side"),
        "neutral_site",
    )
    _away = _all.select(
        "game_id",
        "game_date",
        pl.col("away_team_abbr").alias("team"),
        pl.lit("away").alias("side"),
        "neutral_site",
    )
    _long = pl.concat([_home, _away]).sort(["team", "game_date", "game_id"])
    _long = _long.with_columns(
        pl.col("game_date").diff().over("team").dt.total_days().alias("days_since_previous")
    )
    # Gap uses every game, including a neutral-site game. The table keeps non-neutral games.
    _kept = _long.filter(~pl.col("neutral_site"))
    _df = _all.filter(~pl.col("neutral_site"))
    _home_gap = _kept.filter(pl.col("side") == "home").select(
        "game_id", pl.col("days_since_previous").alias("home_gap")
    )
    _away_gap = _kept.filter(pl.col("side") == "away").select(
        "game_id", pl.col("days_since_previous").alias("away_gap")
    )
    _joined = (
        _df.join(_home_gap, on="game_id")
        .join(_away_gap, on="game_id")
        .with_columns(
            (pl.col("home_score") - pl.col("away_score")).alias("home_margin"),
            (pl.col("home_score") > pl.col("away_score")).alias("home_won"),
            (
                pl.col("home_gap").is_not_null()
                & (pl.col("home_gap") <= short_rest.value)
            ).alias("home_short"),
            (
                pl.col("away_gap").is_not_null()
                & (pl.col("away_gap") <= short_rest.value)
            ).alias("away_short"),
        )
    )

    def _group(frame: pl.DataFrame, label: str) -> dict:
        if frame.height == 0:
            return {
                "group": label,
                "games": 0,
                "home_win_rate": None,
                "average_home_margin": None,
            }
        return {
            "group": label,
            "games": frame.height,
            "home_win_rate": round(float(frame["home_won"].mean()), 3),
            "average_home_margin": round(float(frame["home_margin"].mean()), 2),
        }

    _both = _joined.filter(pl.col("home_short") & pl.col("away_short"))
    _only_home = _joined.filter(pl.col("home_short") & ~pl.col("away_short"))
    _only_away = _joined.filter(~pl.col("home_short") & pl.col("away_short"))
    _neither = _joined.filter(~pl.col("home_short") & ~pl.col("away_short"))
    _table = pl.DataFrame(
        [
            _group(_both, "Both teams on a short rest"),
            _group(_only_home, "Only the home team on a short rest"),
            _group(_only_away, "Only the away team on a short rest"),
            _group(_neither, "Neither team on a short rest"),
        ]
    )
    _games_sum = int(_table["games"].sum())
    _cutoff = int(short_rest.value)
    _unit = "day" if _cutoff == 1 else "days"
    mo.vstack(
        [
            mo.md(
                f"These four rows split the **{_joined.height}** non-neutral "
                f"{league.value} games. Each game is in one row, and the game "
                f"counts add up to **{_games_sum}**."
            ),
            mo.md(f"""
A team is on a short rest when it has already played and its previous game was at most **{_cutoff}** {_unit} earlier. A second game on the same day counts. A team with no earlier game in this snapshot is outside that cutoff.

**Both teams on a short rest.** Both previous games fall inside the cutoff. The two gaps can still differ.

**Only the home team on a short rest.** The home team's previous game falls inside the cutoff. The away team's does not: it was longer ago, or the away team has not played yet.

**Only the away team on a short rest.** The away team's previous game falls inside the cutoff. The home team's does not: it was longer ago, or the home team has not played yet.

**Neither team on a short rest.** Neither team's previous game falls inside the cutoff.
"""),
            _table,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    ## What to notice

    Baseball teams play on most days, so a one-day gap is the ordinary game
    and the rest split is small. Basketball and hockey mix back-to-backs with
    days off, and the short-rest margin is the comparison to look at. Football
    weeks are longer, so the short-rest slider has to reach 4, its top
    setting, before any NFL games qualify.

    These are averages over many opponents. A tired team can also be a team
    that travels, or a team in the middle of a hard stretch. The number says
    what happened on short rest. It does not separate those reasons.

    Lesson 2 let you type in a home edge. The table at the top is one way to
    choose that number from the games.

    Next: `04_bayesian_updating.py`.
    """)
    return


if __name__ == "__main__":
    app.run()
