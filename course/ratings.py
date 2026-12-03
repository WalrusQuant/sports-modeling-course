"""Rating arithmetic used by the later lessons.

Each notebook explains the idea in words. These functions keep the
arithmetic the same wherever a lesson replays it.
"""

from __future__ import annotations

import math
from collections import defaultdict

import numpy as np
import polars as pl


def logistic_win_chance(rating_diff: float, scale: float) -> float:
    """Chance the side with `rating_diff` wins.

    `rating_diff` is that side's rating minus the other side's rating,
    plus any home bump you want to include. `scale` is how many rating
    points it takes to move the chance. A larger scale makes the same
    gap a smaller change in the chance.
    """
    if scale <= 0:
        raise ValueError("scale must be positive")
    z = max(-60.0, min(60.0, float(rating_diff) / float(scale)))
    return 1.0 / (1.0 + math.exp(-z))


def normal_win_chance(margin: float, sigma: float) -> float:
    """Chance a bell curve centered on `margin` lands above zero.

    `sigma` is the width of that bell curve, in points.
    """
    if sigma <= 0:
        raise ValueError("sigma must be positive")
    z = float(margin) / float(sigma)
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def season_environment(games: pl.DataFrame) -> dict[str, float]:
    """Home bump and margin width measured on non-neutral games."""
    site = games.filter(~pl.col("neutral_site"))
    margin = (site["home_score"] - site["away_score"]).cast(pl.Float64)
    total = (site["home_score"] + site["away_score"]).cast(pl.Float64)
    return {
        "games": float(site.height),
        "neutral_games": float(games.filter(pl.col("neutral_site")).height),
        "home_edge": float(margin.mean()) if site.height else 0.0,
        "margin_std": float(margin.std()) if site.height > 1 else 1.0,
        "home_win_rate": float((margin > 0).mean()) if site.height else 0.5,
        "ties": float((margin == 0).sum()) if site.height else 0.0,
        "mean_total": float(total.mean()) if site.height else 0.0,
        "points_per_team": float(total.mean() / 2.0) if site.height else 0.0,
    }


def _neutral_points(home_score: float, away_score: float, edge: float) -> tuple[float, float]:
    """Take a home bump out of the score so team averages are comparable.

    The home side is treated as having scored `edge/2` extra points, and
    the away side as having scored `edge/2` fewer. The two adjustments
    cancel, so the game total stays the same.
    """
    return home_score - edge / 2.0, away_score + edge / 2.0


def fit_team_points(
    games: pl.DataFrame, prior_games: float, home_edge: float
) -> tuple[pl.DataFrame, float]:
    """Season offense, defense, and margin rating for each team.

    Offense is average points scored. Defense is average points allowed.
    Both are pulled toward the league average by `prior_games` imaginary
    games at that average. The home bump is removed before the averaging,
    using `home_edge` on games that were not at a neutral site.

    Margin rating is offense minus defense. A positive number means the
    team outscored its opponents after the home bump was removed.
    """
    if prior_games < 0:
        raise ValueError("prior_games must be zero or positive")

    scored: dict[str, float] = defaultdict(float)
    allowed: dict[str, float] = defaultdict(float)
    played: dict[str, int] = defaultdict(int)
    names: dict[str, str] = {}
    point_sum = 0.0
    team_games = 0

    for game in games.sort(["game_date", "game_id"]).iter_rows(named=True):
        edge = 0.0 if game["neutral_site"] else home_edge
        home_for, away_for = _neutral_points(game["home_score"], game["away_score"], edge)
        point_sum += home_for + away_for
        team_games += 2
        sides = (
            (game["home_team_abbr"], game["home_team_name"], home_for, away_for),
            (game["away_team_abbr"], game["away_team_name"], away_for, home_for),
        )
        for abbr, name, points_for, points_against in sides:
            scored[abbr] += points_for
            allowed[abbr] += points_against
            played[abbr] += 1
            names[abbr] = name

    league_ppg = point_sum / team_games if team_games else 0.0
    rows = []
    for abbr, n_games in played.items():
        weight = n_games + prior_games
        offense = (scored[abbr] + prior_games * league_ppg) / weight
        defense = (allowed[abbr] + prior_games * league_ppg) / weight
        rows.append(
            {
                "abbr": abbr,
                "name": names[abbr],
                "games": n_games,
                "offense": offense,
                "defense": defense,
                "margin_rating": offense - defense,
            }
        )
    table = pl.DataFrame(rows).sort("margin_rating", descending=True)
    return table, league_ppg


def predict_points(
    offense_home: float,
    defense_home: float,
    offense_away: float,
    defense_away: float,
    home_edge: float,
    league_ppg: float,
) -> tuple[float, float]:
    """Predicted home and away points for one game.

    Offense and defense are points per game, each near `league_ppg`.
    Add one team's scoring to the points the opponent allows, then
    subtract the league level once so that average is not counted twice.
    Averaging the two levels would cut the strength gap about in half.
    A home game adds half the home bump to the home side and subtracts
    half from the away side. A neutral site passes `home_edge` of 0.
    """
    home_points = offense_home + defense_away - league_ppg + home_edge / 2.0
    away_points = offense_away + defense_home - league_ppg - home_edge / 2.0
    return home_points, away_points


def game_probabilities(
    games: pl.DataFrame,
    prior_games: float,
    home_edge: float,
    sigma: float,
) -> tuple[pl.DataFrame, pl.DataFrame]:
    """One home-win chance per game, from season-long team ratings.

    The ratings use every game in `games`, including the game being given
    a chance. That is a replay of the season with those strengths, which
    lesson 7 uses. Lesson 8 uses `walk_forward` instead, so each chance
    is built only from earlier games.
    """
    fitted, league_ppg = fit_team_points(games, prior_games, home_edge)
    by_team = {row["abbr"]: row for row in fitted.iter_rows(named=True)}
    rows = []
    for game in games.sort(["game_date", "game_id"]).iter_rows(named=True):
        home = by_team[game["home_team_abbr"]]
        away = by_team[game["away_team_abbr"]]
        edge = 0.0 if game["neutral_site"] else home_edge
        home_points, away_points = predict_points(
            home["offense"],
            home["defense"],
            away["offense"],
            away["defense"],
            edge,
            league_ppg,
        )
        margin = home_points - away_points
        rows.append(
            {
                "game_id": game["game_id"],
                "game_date": game["game_date"],
                "home_team_abbr": game["home_team_abbr"],
                "away_team_abbr": game["away_team_abbr"],
                "home_team_name": game["home_team_name"],
                "away_team_name": game["away_team_name"],
                "home_score": game["home_score"],
                "away_score": game["away_score"],
                "neutral_site": game["neutral_site"],
                "pred_home_points": home_points,
                "pred_away_points": away_points,
                "pred_margin": margin,
                "pred_total": home_points + away_points,
                "p_home": normal_win_chance(margin, sigma),
            }
        )
    return pl.DataFrame(rows), fitted


def walk_forward(
    games: pl.DataFrame,
    prior_games: float,
    home_edge: float,
    sigma: float,
    league_ppg: float,
) -> pl.DataFrame:
    """Home-win chance for each game from team ratings built so far.

    Team offense and defense start at `league_ppg` and move only after a
    game is played. `home_edge`, `sigma`, and `league_ppg` stay fixed for
    the pass. A tie has no 0/1 result (`result` is null).
    """
    if prior_games <= 0:
        raise ValueError("prior_games must be positive")
    scored: dict[str, float] = defaultdict(float)
    allowed: dict[str, float] = defaultdict(float)
    played: dict[str, int] = defaultdict(int)
    rows = []

    def shrunk(abbr: str, store: dict[str, float]) -> float:
        return (store[abbr] + prior_games * league_ppg) / (played[abbr] + prior_games)

    for game in games.sort(["game_date", "game_id"]).iter_rows(named=True):
        home = game["home_team_abbr"]
        away = game["away_team_abbr"]
        edge = 0.0 if game["neutral_site"] else home_edge
        home_points, away_points = predict_points(
            shrunk(home, scored),
            shrunk(home, allowed),
            shrunk(away, scored),
            shrunk(away, allowed),
            edge,
            league_ppg,
        )
        margin = home_points - away_points
        if game["home_score"] > game["away_score"]:
            result: float | None = 1.0
        elif game["home_score"] < game["away_score"]:
            result = 0.0
        else:
            result = None
        rows.append(
            {
                "game_id": game["game_id"],
                "game_date": game["game_date"],
                "home_team_abbr": home,
                "away_team_abbr": away,
                "home_score": game["home_score"],
                "away_score": game["away_score"],
                "neutral_site": game["neutral_site"],
                "pred_margin": margin,
                "pred_total": home_points + away_points,
                "p_home": normal_win_chance(margin, sigma),
                "result": result,
            }
        )
        home_for, away_for = _neutral_points(game["home_score"], game["away_score"], edge)
        scored[home] += home_for
        allowed[home] += away_for
        played[home] += 1
        scored[away] += away_for
        allowed[away] += home_for
        played[away] += 1

    return pl.DataFrame(rows)


def run_elo(
    games: pl.DataFrame,
    k: float,
    scale: float,
    home_edge: float,
    start: float = 1500.0,
) -> tuple[pl.DataFrame, pl.DataFrame]:
    """Walk the season and move ratings by `k` times the surprise.

    A win scores 1, a loss scores 0, and a tie scores 0.5. The chance
    comes from `logistic_win_chance`. Neutral-site games do not get the
    home bump. Games are applied in date order, then by game id.

    Returns a row per team per game, and a final-rating table.
    """
    rating: dict[str, float] = defaultdict(lambda: start)
    names: dict[str, str] = {}
    history = []
    for game in games.sort(["game_date", "game_id"]).iter_rows(named=True):
        home = game["home_team_abbr"]
        away = game["away_team_abbr"]
        names[home] = game["home_team_name"]
        names[away] = game["away_team_name"]
        home_before = rating[home]
        away_before = rating[away]
        edge = 0.0 if game["neutral_site"] else home_edge
        expected = logistic_win_chance(home_before - away_before + edge, scale)
        if game["home_score"] > game["away_score"]:
            result = 1.0
        elif game["home_score"] < game["away_score"]:
            result = 0.0
        else:
            result = 0.5
        home_after = home_before + k * (result - expected)
        away_after = away_before + k * ((1.0 - result) - (1.0 - expected))
        rating[home] = home_after
        rating[away] = away_after
        history.append(
            {
                "game_date": game["game_date"],
                "game_id": game["game_id"],
                "team": home,
                "opponent": away,
                "is_home": True,
                "neutral_site": game["neutral_site"],
                "rating_before": home_before,
                "rating_after": home_after,
                "expected": expected,
                "result": result,
                "points_for": game["home_score"],
                "points_against": game["away_score"],
            }
        )
        history.append(
            {
                "game_date": game["game_date"],
                "game_id": game["game_id"],
                "team": away,
                "opponent": home,
                "is_home": False,
                "neutral_site": game["neutral_site"],
                "rating_before": away_before,
                "rating_after": away_after,
                "expected": 1.0 - expected,
                "result": 1.0 - result,
                "points_for": game["away_score"],
                "points_against": game["home_score"],
            }
        )
    history_frame = pl.DataFrame(history)
    final_rows = [
        {"abbr": abbr, "name": names[abbr], "rating": rating[abbr]}
        for abbr in names
    ]
    final = pl.DataFrame(final_rows).sort("rating", descending=True)
    return history_frame, final


def simulate_wins(
    games: pl.DataFrame, p_home: np.ndarray, n_sims: int, seed: int
) -> tuple[list[str], np.ndarray]:
    """Replay the schedule `n_sims` times. Returns teams and a wins matrix.

    `p_home` lines up with `games` sorted by date and game id. Each draw
    is a home win when a uniform random number is below that chance.
    Shape of the matrix is (n_sims, n_teams).
    """
    ordered = games.sort(["game_date", "game_id"])
    if len(p_home) != ordered.height:
        raise ValueError("p_home must have one chance per game")
    teams = sorted(
        set(ordered["home_team_abbr"].to_list()) | set(ordered["away_team_abbr"].to_list())
    )
    index = {team: i for i, team in enumerate(teams)}
    home_idx = [index[team] for team in ordered["home_team_abbr"].to_list()]
    away_idx = [index[team] for team in ordered["away_team_abbr"].to_list()]
    rng = np.random.default_rng(int(seed))
    draws = rng.random((int(n_sims), ordered.height))
    wins = np.zeros((int(n_sims), len(teams)), dtype=np.float64)
    for game_i, (home_i, away_i) in enumerate(zip(home_idx, away_idx)):
        home_won = draws[:, game_i] < p_home[game_i]
        wins[:, home_i] += home_won
        wins[:, away_i] += ~home_won
    return teams, wins


def actual_wins(games: pl.DataFrame) -> pl.DataFrame:
    """Wins in the snapshot. A tie counts as half a win for each team."""
    totals: dict[str, float] = defaultdict(float)
    played: dict[str, int] = defaultdict(int)
    names: dict[str, str] = {}
    for game in games.iter_rows(named=True):
        names[game["home_team_abbr"]] = game["home_team_name"]
        names[game["away_team_abbr"]] = game["away_team_name"]
        played[game["home_team_abbr"]] += 1
        played[game["away_team_abbr"]] += 1
        if game["home_score"] > game["away_score"]:
            totals[game["home_team_abbr"]] += 1.0
        elif game["home_score"] < game["away_score"]:
            totals[game["away_team_abbr"]] += 1.0
        else:
            totals[game["home_team_abbr"]] += 0.5
            totals[game["away_team_abbr"]] += 0.5
    return pl.DataFrame(
        [
            {
                "abbr": abbr,
                "name": names[abbr],
                "wins": totals[abbr],
                "games": played[abbr],
            }
            for abbr in names
        ]
    )
