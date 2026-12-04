import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="9. Grading against the closing line")


@app.cell
def _(mo):
    mo.md("""
    **Cell 1. Setup.** This is the first cell, above the introduction. It imports the libraries and loads the games. It shows nothing. You do not change it.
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

    from course.data import LEAGUES, league_games, load_draftkings_closes, load_games
    from course.ratings import season_environment, walk_forward

    games = load_games()
    return (
        LEAGUES,
        alt,
        games,
        league_games,
        load_draftkings_closes,
        mo,
        np,
        pl,
        season_environment,
        walk_forward,
    )


@app.cell
def _(mo):
    mo.md("""
    # Grading against the closing line

    Companion guide: [guides/09_grading_against_the_closing_line.md](https://github.com/WalrusQuant/sports-modeling-course/blob/main/guides/09_grading_against_the_closing_line.md).

    Lesson 8 walks the season in order and scores the model's pregame
    home-win chance against the result. This lesson does that same check.
    It also sets the DraftKings closing price next to the model's chance
    on the same games, so you can see which log loss was smaller.

    The close is the last DraftKings moneyline before the game, one number
    for the home team and one for the away team. The code below turns those
    two American odds into a home price with the book's margin removed.
    That price is what the market was offering. It is not the true chance
    the home team wins.

    The closes file has one row per game and is read from disk. A null
    moneyline means there is no numeric DraftKings close. Some rows name
    DraftKings but store the close as the text OFF. Those are null in the
    file, not a price. The close comparison scores only games with a
    numeric close. Ties have no 0/1 winner, so they stay out of both
    scores, same as lesson 8. The page says how many games that is for
    the league you picked.

    Chances are capped between 0.1% and 99.9% inside the log loss, so a
    single extreme chance cannot make the average infinite.
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    **Cell 3. League dropdown.** This code box builds the League menu. It starts at NBA, and the choices are MLB, NBA, NFL, and NHL. Running it only puts that menu on the page. It does not score anything.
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
    **Cell 4. The three sliders.** This code box builds the three model sliders. Imaginary games at the league average starts at 10. Home bump, in points, starts at that league's average home margin. Width of margins, in points, starts at the standard deviation of home margins. Above the sliders it prints those starting points for the league you picked. These sliders change the model. They do not change the DraftKings close.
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
    **Cell 5. Turn the two closing moneylines into a home price.** This code box reads the DraftKings closes from disk and joins them to the model's walk-forward chances. It turns each American closing moneyline into a raw implied probability, then divides the home raw probability by the sum of the two. That removes the book's margin. It shows the formula, works one game as an example, and checks the result against the stored column `draftkings_close_home_prob`.
    """)
    return


@app.cell
def _(
    games,
    home_edge,
    league,
    league_games,
    load_draftkings_closes,
    mo,
    pl,
    prior_games,
    season_environment,
    sigma,
    walk_forward,
):
    def _raw_implied(odds):
        # American odds to a raw implied probability, before the vig is removed.
        if odds > 0:
            return 100.0 / (odds + 100.0)
        return (-odds) / ((-odds) + 100.0)

    def _vig_removed_home_probability(home_ml, away_ml):
        if home_ml is None or away_ml is None:
            return None
        home_raw = _raw_implied(home_ml)
        away_raw = _raw_implied(away_ml)
        return home_raw / (home_raw + away_raw)

    def _moneyline(odds):
        odds = int(odds)
        if odds > 0:
            return f"+{odds}"
        return str(odds)

    _env = season_environment(league_games(games, league.value))
    _preds = walk_forward(
        league_games(games, league.value),
        prior_games=prior_games.value,
        home_edge=home_edge.value,
        sigma=sigma.value,
        league_ppg=_env["points_per_team"],
    )
    _closes = load_draftkings_closes().select(
        "league",
        "game_id",
        "draftkings_home_close_ml",
        "draftkings_away_close_ml",
        "draftkings_close_home_prob",
    )
    _joined = _preds.with_columns(pl.lit(league.value).alias("league")).join(
        _closes, on=["league", "game_id"], how="left"
    )
    _close_home = [
        _vig_removed_home_probability(home_ml, away_ml)
        for home_ml, away_ml in zip(
            _joined["draftkings_home_close_ml"].to_list(),
            _joined["draftkings_away_close_ml"].to_list(),
        )
    ]
    graded = _joined.with_columns(pl.Series("close_home", _close_home, dtype=pl.Float64))
    _numeric = graded.filter(pl.col("close_home").is_not_null())
    if _numeric.height:
        _gap = float(
            (_numeric["close_home"] - _numeric["draftkings_close_home_prob"]).abs().max()
        )
        _check = (
            f"The file stores this price in `draftkings_close_home_prob`. "
            f"On **{_numeric.height}** numeric closes, the largest absolute "
            f"difference between this calculation and that column is **{_gap:.3g}**."
        )
        _sample = _numeric.row(0, named=True)
        _home_raw = _raw_implied(_sample["draftkings_home_close_ml"])
        _away_raw = _raw_implied(_sample["draftkings_away_close_ml"])
        _example = (
            f"**{_sample['away_team_abbr']} at {_sample['home_team_abbr']}** "
            f"on {_sample['game_date']}. "
            f"Home close **{_moneyline(_sample['draftkings_home_close_ml'])}**, "
            f"away close **{_moneyline(_sample['draftkings_away_close_ml'])}**. "
            f"Home raw implied probability **{_home_raw:.4f}**. "
            f"Away raw implied probability **{_away_raw:.4f}**. "
            f"Those two sum to **{_home_raw + _away_raw:.4f}**, more than 1 "
            f"because of the book's margin. "
            f"Vig-removed home price: home raw / (home raw + away raw) = "
            f"**{_sample['close_home']:.3f}**."
        )
    else:
        _check = "This league has no numeric DraftKings close to check."
        _example = "This league has no numeric DraftKings close to convert."
    mo.vstack(
        [
            mo.md(
                "Positive American odds convert as 100 / (odds + 100). "
                "Negative American odds convert as (-odds) / ((-odds) + 100). "
                "Divide the home raw probability by the sum of the two raw "
                "probabilities. That removes the vig. A null moneyline stays null."
            ),
            mo.md(_example),
            mo.md(_check),
        ]
    )
    return (graded,)


@app.cell
def _(mo):
    mo.md("""
    **Cell 6. Score the model and the close.** This code box does two scores. First it repeats the lesson 8 check on every game with a winner: this model, always one half, always the season home-win rate, and a home-win rate from games already played. Then, on the games that also have a numeric DraftKings close, it compares the model's log loss with the close's log loss. It draws the chart, blue for the model and orange for the close, and lists those games with both moneylines, the close price, the model chance, and the result.
    """)
    return


@app.cell
def _(alt, graded, league, mo, np, pl):
    _scored = graded.filter(pl.col("result").is_not_null())
    _y = _scored["result"].to_numpy().astype(float)
    _p = np.clip(_scored["p_home"].to_numpy().astype(float), 1e-3, 1 - 1e-3)

    def _log_loss(outcome, prob):
        return float(-np.mean(outcome * np.log(prob) + (1 - outcome) * np.log(1 - prob)))

    _model = _log_loss(_y, _p)
    _coin = _log_loss(_y, np.full(len(_y), 0.5))
    _home_rate = float(_y.mean())
    _const = _log_loss(_y, np.full(len(_y), np.clip(_home_rate, 1e-3, 1 - 1e-3)))
    _expanding = np.empty(len(_y))
    _expanding[0] = 0.5
    if len(_y) > 1:
        _expanding[1:] = np.cumsum(_y)[:-1] / np.arange(1, len(_y))
    _running = _log_loss(_y, np.clip(_expanding, 1e-3, 1 - 1e-3))
    _numeric_n = int(graded["close_home"].is_not_null().sum())
    _compared = _scored.filter(pl.col("close_home").is_not_null())

    def _bins(prob, outcome, label):
        _edges = np.linspace(0.0, 1.0, 11)
        _rows = []
        for _i in range(len(_edges) - 1):
            if _i == len(_edges) - 2:
                _mask = (prob >= _edges[_i]) & (prob <= _edges[_i + 1])
            else:
                _mask = (prob >= _edges[_i]) & (prob < _edges[_i + 1])
            _n = int(_mask.sum())
            if _n == 0:
                continue
            _rows.append(
                {
                    "price": label,
                    "from_chance": round(float(_edges[_i]), 1),
                    "to_chance": round(float(_edges[_i + 1]), 1),
                    "games": _n,
                    "average_chance": round(float(prob[_mask].mean()), 3),
                    "home_wins": round(float(outcome[_mask].mean()), 3),
                }
            )
        return _rows

    if _compared.height == 0:
        _comparison = mo.md(
            f"Numeric DraftKings closes: **{_numeric_n}** of **{graded.height}** "
            f"{league.value} games. None of those games have a winner to score, "
            "so the close comparison is empty."
        )
    else:
        _ys = _compared["result"].to_numpy().astype(float)
        _model_p = np.clip(_compared["p_home"].to_numpy().astype(float), 1e-3, 1 - 1e-3)
        _close_p = np.clip(_compared["close_home"].to_numpy().astype(float), 1e-3, 1 - 1e-3)
        _model_close = _log_loss(_ys, _model_p)
        _close_loss = _log_loss(_ys, _close_p)
        if _close_loss < _model_close:
            _which = "At these settings, the close has the smaller log loss."
        elif _model_close < _close_loss:
            _which = "At these settings, the model has the smaller log loss."
        else:
            _which = "At these settings, the two log losses are equal."
        _bin_table = pl.DataFrame(
            _bins(_model_p, _ys, "Model") + _bins(_close_p, _ys, "DraftKings close")
        )
        _dots = (
            alt.Chart(_bin_table.to_pandas())
            .mark_circle(size=90)
            .encode(
                x=alt.X(
                    "average_chance:Q",
                    title="Average chance or price for the home team",
                    scale=alt.Scale(domain=[0, 1]),
                ),
                y=alt.Y(
                    "home_wins:Q",
                    title="Share of games the home team won",
                    scale=alt.Scale(domain=[0, 1]),
                ),
                color=alt.Color(
                    "price:N",
                    title="",
                    scale=alt.Scale(
                        domain=["Model", "DraftKings close"],
                        range=["#1f4e79", "#e07a3d"],
                    ),
                ),
                size=alt.Size("games:Q", title="Games"),
                tooltip=["price", "from_chance", "to_chance", "games", "average_chance", "home_wins"],
            )
        )
        _line = (
            alt.Chart(
                pl.DataFrame({"average_chance": [0.0, 1.0], "home_wins": [0.0, 1.0]}).to_pandas()
            )
            .mark_line(strokeDash=[4, 4], color="#8a8f98")
            .encode(x="average_chance:Q", y="home_wins:Q")
        )
        _games = _compared.select(
            pl.col("game_date").alias("Date"),
            (pl.col("away_team_abbr") + pl.lit(" at ") + pl.col("home_team_abbr")).alias("Game"),
            pl.when(pl.col("draftkings_home_close_ml") > 0)
            .then(pl.format("+{}", pl.col("draftkings_home_close_ml")))
            .otherwise(pl.col("draftkings_home_close_ml").cast(pl.Utf8))
            .alias("Home close"),
            pl.when(pl.col("draftkings_away_close_ml") > 0)
            .then(pl.format("+{}", pl.col("draftkings_away_close_ml")))
            .otherwise(pl.col("draftkings_away_close_ml").cast(pl.Utf8))
            .alias("Away close"),
            pl.col("close_home").round(3).alias("Close price"),
            pl.col("p_home").round(3).alias("Model chance"),
            pl.when(pl.col("result") == 1)
            .then(pl.lit("Home win"))
            .otherwise(pl.lit("Away win"))
            .alias("Result"),
        )
        _comparison = mo.vstack(
            [
                mo.md(
                    f"Numeric DraftKings closes: **{_numeric_n}** of **{graded.height}** "
                    f"{league.value} games. The close comparison uses **{_compared.height}** "
                    "games with a numeric close and a winner. Games without a numeric "
                    "close are left out."
                ),
                mo.md(
                    f"On those **{_compared.height}** games, log loss of this model: "
                    f"**{_model_close:.3f}**. "
                    f"Log loss of the vig-removed DraftKings close: **{_close_loss:.3f}**. "
                    f"{_which} Smaller is closer to these results under this score. "
                    "The model's number here uses only games with a close, so it can "
                    "differ from the line above. The close is a market price with the "
                    "book's margin removed, not the true chance the home team wins."
                ),
                mo.md(
                    "On the chart, blue is the model and orange is the DraftKings close, "
                    "on the same games. A dot on the dashed line means that bin won as "
                    "often as the chance or the price said. A dot above the line means "
                    "the home team won more often. A dot below means the home team won "
                    "less often. Small dots are thin bins and will jump."
                ),
                (_line + _dots).properties(width=480, height=480),
                _bin_table,
                mo.md("Games in the close comparison. The close price is the vig-removed home price."),
                mo.ui.table(_games, selection=None, page_size=8),
            ]
        )
    mo.vstack(
        [
            mo.md(
                f"Same check as lesson 8, on games with a winner: **{len(_y)}** of {graded.height}. "
                f"Log loss of this model: **{_model:.3f}**. "
                f"Always one half: **{_coin:.3f}**. "
                f"Always the season home-win rate ({_home_rate:.1%}): **{_const:.3f}**. "
                f"Home-win rate from games already played: **{_running:.3f}**."
            ),
            _comparison,
        ]
    )
    return


@app.cell
def _(mo):
    mo.md("""
    ## What to notice

    The lesson 8 check still uses every game with a winner. The close
    comparison does not. A game with no numeric DraftKings close stays in
    the first score and stays out of the second. The count on the page is
    how many games the comparison uses for the league you picked. MLB in
    this file has a close on every game. The other three leagues do not.

    Moving the sliders changes the model's chances and leaves the close
    where it was. The close is the DraftKings price from before the game,
    with the book's margin removed. A smaller log loss means that set of
    numbers was closer to these results under this score. That score does
    not make the price the true chance.

    A smaller margin width still pushes the model's favorites toward 0
    and 1. The close does not move with that slider. Thin bins jump, and
    the NFL comparison is a short list of games.

    This is the last lesson.
    """)
    return


if __name__ == "__main__":
    app.run()
