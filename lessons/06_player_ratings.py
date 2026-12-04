import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="6. Player ratings")


@app.cell
def _(mo):
    mo.md("""
    **Setup.** This box imports the libraries, keeps the NBA games, and loads the NBA player log. It shows nothing. You do not change it.
    """)
    return


@app.cell
def _():
    import sys

    import marimo as mo
    import polars as pl

    _root = mo.notebook_dir()
    if _root is None:
        raise RuntimeError("This lesson needs its folder to find the data files.")
    _repo = _root.parent
    if str(_repo) not in sys.path:
        sys.path.insert(0, str(_repo))

    from course.data import load_games, load_nba_player_games, team_options

    games = load_games().filter(pl.col("league") == "NBA")
    players = load_nba_player_games()
    return games, mo, pl, players, team_options


@app.cell
def _(mo, players):
    mo.md(f"""
    # Player ratings, and games missed

    Companion guide: [guides/06_player_ratings.md](https://github.com/WalrusQuant/sports-modeling-course/blob/main/guides/06_player_ratings.md).

    A team rating hides who was on the floor. This lesson uses the NBA
    player game log in the snapshot: **{players.height:,}** regular-season
    rows, one per player per game, for the same 2026 season as the NBA scores.

    Each row has minutes, points, plus/minus, and a flag for whether the
    player did not play. Plus/minus is how the score moved while that player
    was on the court. The shrunk rating is

    `games / (games + imaginary games) × average plus/minus`

    with imaginary games of plus/minus zero. A short run of good or bad
    on-court minutes gets pulled toward zero, for the same reason a short
    win streak got pulled toward one half in lesson 4.

    The second part compares the team's scoring margin in games the player
    played with games the player was out. MLB, NFL, and NHL logs in the
    public files are split by role (batting and pitching, passing and rushing
    and receiving, skaters and goalies), so this lesson stays with the NBA
    file. Every number below is computed from those rows.
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    **Three filters.** This box builds the filters for the player table. Minimum games played starts at 20. Minimum minutes per game played starts at 15. Imaginary games of plus/minus zero starts at 10. The first two decide who is listed. The third pulls the shrunk rating toward zero.
    """)
    return


@app.cell
def _(mo):
    min_games = mo.ui.slider(
        start=5,
        stop=60,
        step=1,
        value=20,
        label="Minimum games played",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    min_minutes = mo.ui.slider(
        start=0,
        stop=36,
        step=1,
        value=15,
        label="Minimum minutes per game played",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    prior_games = mo.ui.slider(
        start=0,
        stop=40,
        step=1,
        value=10,
        label="Imaginary games of plus/minus zero",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    mo.vstack([min_games, min_minutes, prior_games])
    return min_games, min_minutes, prior_games


@app.cell
def _(mo):
    mo.md("""
    **Player table.** This box keeps games the player played, with a plus/minus, and drops rows that miss the games or minutes filter. Shrunk plus/minus is `games / (games + imaginary games) × average plus/minus`. A player who changed teams has one row per team. The table is sorted by the shrunk column.
    """)
    return


@app.cell
def _(min_games, min_minutes, mo, pl, players, prior_games):
    _played = players.filter(~pl.col("did_not_play") & pl.col("plus_minus").is_not_null())
    _ratings = (
        _played.group_by("player_id", "player_name", "team_abbr")
        .agg(
            pl.len().alias("games"),
            pl.col("minutes").mean().alias("minutes"),
            pl.col("points").mean().alias("points"),
            pl.col("plus_minus").mean().alias("plus_minus"),
        )
        .filter(
            (pl.col("games") >= min_games.value)
            & (pl.col("minutes") >= min_minutes.value)
        )
        .with_columns(
            (
                pl.col("games")
                / (pl.col("games") + prior_games.value)
                * pl.col("plus_minus")
            ).alias("shrunk_plus_minus")
        )
        .select(
            "player_name",
            "team_abbr",
            "games",
            pl.col("minutes").round(1),
            pl.col("points").round(1),
            pl.col("plus_minus").round(2),
            pl.col("shrunk_plus_minus").round(2),
        )
        .sort("shrunk_plus_minus", descending=True)
    )
    mo.vstack(
        [
            mo.md(
                f"**{_ratings.height}** player-team rows clear the filters. "
                "A player who changed teams has one row per team. "
                "Raising the imaginary-game count pulls the shrunk column toward zero."
            ),
            mo.ui.table(_ratings, selection=None, page_size=12),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    **Games missed.** This box builds the team menu, the coach's-decision box, and the minimum games out. The coach's-decision box starts off, so those absences are left out. Minimum games out starts at 1. A game out is a did-not-play row that passes that rule.
    """)
    return


@app.cell
def _(games, mo, team_options):
    _opts = team_options(games)
    team = mo.ui.dropdown(
        options=_opts,
        value=next(iter(_opts)),
        label="Team",
        searchable=True,
        allow_select_none=False,
    )
    include_coach = mo.ui.checkbox(
        label="Count a coach's decision as a game out",
        value=False,
    )
    min_out = mo.ui.slider(
        start=1,
        stop=20,
        step=1,
        value=1,
        label="Minimum games out",
        show_value=True,
        include_input=True,
        full_width=True,
    )
    mo.vstack(
        [
            mo.md(
                "A game out is a did-not-play row. By default, a coach's "
                "decision is left out of that count, so the comparison is "
                "about absences the log lists for another reason. Turn the "
                "box on to include those decisions."
            ),
            team,
            include_coach,
            min_out,
        ]
    )
    return include_coach, min_out, team


@app.cell
def _(mo):
    mo.md("""
    **Player.** This box lists players on the team who played at least 10 games and were out at least as often as the minimum. Each label shows games played and games out. If nobody qualifies, the page says so instead of offering a menu.
    """)
    return


@app.cell
def _(games, include_coach, min_out, mo, pl, players, team):
    _scores = games.select("game_id", "home_score", "away_score")
    _rows = players.join(_scores, on="game_id").filter(pl.col("team_abbr") == team.value)
    _rows = _rows.with_columns(
        pl.when(pl.col("is_home"))
        .then(pl.col("home_score") - pl.col("away_score"))
        .otherwise(pl.col("away_score") - pl.col("home_score"))
        .alias("team_margin"),
        (
            pl.col("did_not_play")
            & (
                include_coach.value
                | (pl.col("dnp_reason") != "COACH'S DECISION")
            )
        ).alias("is_out")
    )
    _summary = (
        _rows.group_by("player_id", "player_name")
        .agg(
            (~pl.col("did_not_play")).sum().alias("played"),
            pl.col("is_out").sum().alias("games_out"),
            pl.col("minutes").filter(~pl.col("did_not_play")).mean().alias("minutes"),
        )
        .filter((pl.col("played") >= 10) & (pl.col("games_out") >= min_out.value))
        .sort("player_name")
    )
    if _summary.height == 0:
        player = None
        _picker = mo.md(
            f"No {team.value} player has at least 10 games played and "
            f"{min_out.value} games out under this rule. Lower the minimum, "
            "or count coach's decisions."
        )
    else:
        _opts = {
            f"{row['player_name']} ({row['played']} played, {row['games_out']} out)": row[
                "player_id"
            ]
            for row in _summary.iter_rows(named=True)
        }
        player = mo.ui.dropdown(
            options=_opts,
            value=next(iter(_opts)),
            label="Player",
            searchable=True,
            allow_select_none=False,
        )
        _picker = player
    mo.vstack([_picker])
    return (player,)


@app.cell
def _(mo):
    mo.md("""
    **Played and out.** This box compares the team's scoring margin in games the player played with games the player was out. It also gives plus/minus and points in the games played, and lists the games out with the date, the opponent, the reason, and the team margin.
    """)
    return


@app.cell
def _(games, include_coach, mo, pl, player, players, team):
    if player is None:
        _output = mo.md("Choose a player to compare games played and games out.")
    else:
        _scores = games.select(
            "game_id", "game_date", "home_team_abbr", "away_team_abbr", "home_score", "away_score"
        )
        _rows = (
            players.join(_scores, on="game_id")
            .filter(
                (pl.col("team_abbr") == team.value) & (pl.col("player_id") == player.value)
            )
            .with_columns(
                pl.when(pl.col("is_home"))
                .then(pl.col("home_score") - pl.col("away_score"))
                .otherwise(pl.col("away_score") - pl.col("home_score"))
                .alias("team_margin"),
                (
                    pl.col("did_not_play")
                    & (
                        include_coach.value
                        | (pl.col("dnp_reason") != "COACH'S DECISION")
                    )
                ).alias("is_out"),
            )
            .sort("game_date")
        )
        _name = _rows["player_name"][0]
        _played = _rows.filter(~pl.col("did_not_play"))
        _out = _rows.filter(pl.col("is_out"))
        _pm = _played.filter(pl.col("plus_minus").is_not_null())
        _played_margin = float(_played["team_margin"].mean()) if _played.height else None
        _out_margin = float(_out["team_margin"].mean()) if _out.height else None
        _gap = (
            None
            if _played_margin is None or _out_margin is None
            else _played_margin - _out_margin
        )
        _out_table = _out.select(
            "game_date", "opponent_abbr", "dnp_reason", pl.col("team_margin").alias("team_margin")
        )
        _output = mo.vstack(
            [
                mo.md(
                    f"**{_name}** played **{_played.height}** games"
                    + (
                        f", averaging **{float(_pm['plus_minus'].mean()):+.2f}** plus/minus"
                        if _pm.height
                        else ""
                    )
                    + f" and **{float(_played['points'].mean()):.1f}** points. "
                    f"The team margin in those games averaged "
                    f"**{_played_margin:+.2f}**."
                ),
                mo.md(
                    f"Games out under the current rule: **{_out.height}**. "
                    + (
                        f"Team margin in those games averaged **{_out_margin:+.2f}**. "
                        f"Played minus out: **{_gap:+.2f}** points."
                        if _out_margin is not None
                        else "There are no games out to compare."
                    )
                ),
                mo.md(
                    "The opponents and the rest of the roster change between "
                    "these games. A small number of games out will swing the "
                    "gap. Treat a handful of absences the way lesson 4 treats "
                    "a handful of wins: as a description that still sits close "
                    "to the prior until the sample grows."
                ),
                mo.md("Games out:"),
                _out_table if _out.height else mo.md("None for this filter."),
            ]
        )
    _output
    return


@app.cell
def _(mo):
    mo.md("""
    ## What to notice

    Plus/minus follows the minutes a player was in the game. The played-versus-out
    margin follows games the player missed entirely. They answer different
    questions. A player can have a strong plus/minus and still be on a team
    whose results barely change when they sit, or the other way around.

    Next: `07_simulating_a_season.py`.
    """)
    return


if __name__ == "__main__":
    app.run()
