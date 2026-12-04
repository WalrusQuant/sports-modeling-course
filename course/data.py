"""Load the frozen game snapshot shipped with this course.

Lessons read these files. They do not download a fresh copy.
"""

from __future__ import annotations

import json
from pathlib import Path

import polars as pl

ROOT = Path(__file__).resolve().parents[1]
GAMES_PATH = ROOT / "data" / "games.parquet"
PLAYER_GAMES_PATH = ROOT / "data" / "nba_player_games.parquet"
CLOSES_PATH = ROOT / "data" / "draftkings_closes.parquet"
SNAPSHOT_PATH = ROOT / "data" / "snapshot.json"

LEAGUES = ["MLB", "NBA", "NFL", "NHL"]


def load_games() -> pl.DataFrame:
    """Completed regular-season games for MLB, NBA, NFL, and NHL."""
    return pl.read_parquet(GAMES_PATH)


def load_nba_player_games() -> pl.DataFrame:
    """NBA regular-season player rows for the same season as the NBA games."""
    return pl.read_parquet(PLAYER_GAMES_PATH)


def load_draftkings_closes() -> pl.DataFrame:
    """DraftKings closing moneylines, one row per game in the games file.

    A null moneyline means that game has no numeric DraftKings close.
    """
    return pl.read_parquet(CLOSES_PATH)


def load_snapshot() -> dict:
    """Provenance for the frozen files: source URL, season, and row counts."""
    return json.loads(SNAPSHOT_PATH.read_text())


def league_games(games: pl.DataFrame, league: str) -> pl.DataFrame:
    """One league, in the order the lessons walk through the season."""
    return games.filter(pl.col("league") == league).sort(["game_date", "game_id"])


def team_options(games: pl.DataFrame) -> dict[str, str]:
    """Dropdown labels mapped to team abbreviations."""
    home = games.select(
        pl.col("home_team_abbr").alias("abbr"),
        pl.col("home_team_name").alias("name"),
    )
    away = games.select(
        pl.col("away_team_abbr").alias("abbr"),
        pl.col("away_team_name").alias("name"),
    )
    both = pl.concat([home, away]).unique(subset=["abbr"]).sort("abbr")
    return {
        f"{row['abbr']} · {row['name']}": row["abbr"]
        for row in both.iter_rows(named=True)
    }
