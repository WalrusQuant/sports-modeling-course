"""Checks that the frozen snapshot matches the record in data/snapshot.json."""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

import polars as pl

from course.data import (
    CLOSES_PATH,
    GAMES_PATH,
    PLAYER_GAMES_PATH,
    SNAPSHOT_PATH,
    load_draftkings_closes,
    load_games,
    load_nba_player_games,
    load_snapshot,
)
from course.ratings import logistic_win_chance, normal_win_chance, walk_forward

ROOT = Path(__file__).resolve().parents[1]


def _american_implied(odds: int) -> float:
    if odds > 0:
        return 100.0 / (odds + 100.0)
    return (-odds) / ((-odds) + 100.0)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()


class SnapshotTests(unittest.TestCase):
    def test_record_matches_files(self) -> None:
        snapshot = load_snapshot()
        games = load_games()
        players = load_nba_player_games()
        self.assertEqual(games.height, snapshot["games_stored_rows"])
        self.assertEqual(_sha256(GAMES_PATH), snapshot["games_stored_sha256"])
        self.assertEqual(players.height, snapshot["nba_player_games"]["stored_rows"])
        self.assertEqual(
            _sha256(PLAYER_GAMES_PATH), snapshot["nba_player_games_stored_sha256"]
        )
        self.assertEqual(SNAPSHOT_PATH, ROOT / "data" / "snapshot.json")
        stored = {row["league"]: row for row in snapshot["games"]}
        counts = games.group_by("league", "season").len()
        for row in counts.iter_rows(named=True):
            record = stored[row["league"]]
            self.assertEqual(record["season"], row["season"])
            self.assertEqual(record["stored_rows"], row["len"])
            self.assertTrue(record["source_url"].startswith("https://github.com/"))

    def test_games_are_completed_regular_season_results(self) -> None:
        games = load_games()
        self.assertEqual(games["home_score"].null_count(), 0)
        self.assertEqual(games["away_score"].null_count(), 0)
        self.assertEqual(set(games["league"].unique().to_list()), {"MLB", "NBA", "NFL", "NHL"})
        self.assertNotIn("season_type", games.columns)

    def test_curves_are_centered(self) -> None:
        self.assertAlmostEqual(logistic_win_chance(0, 200), 0.5)
        self.assertGreater(logistic_win_chance(100, 200), 0.5)
        self.assertAlmostEqual(normal_win_chance(0, 10), 0.5)
        self.assertGreater(normal_win_chance(5, 10), 0.5)

    def test_draftkings_closes_match_the_record(self) -> None:
        snapshot = load_snapshot()
        closes = load_draftkings_closes()
        games = load_games().select(["league", "season", "game_id"])
        record = snapshot["draftkings_closes"]
        self.assertEqual(closes.height, record["stored_rows"])
        self.assertEqual(closes.height, games.height)
        self.assertEqual(_sha256(CLOSES_PATH), record["stored_sha256"])
        joined = games.join(closes, on=["league", "game_id"], how="inner")
        self.assertEqual(joined.height, games.height)
        self.assertEqual(joined.filter(pl.col("season") != pl.col("season_right")).height, 0)
        one_side = closes.filter(
            pl.col("draftkings_home_close_ml").is_null()
            != pl.col("draftkings_away_close_ml").is_null()
        )
        self.assertEqual(one_side.height, 0)
        expected = {
            "MLB": (2026, 2429, 2429),
            "NBA": (2026, 1231, 974),
            "NFL": (2025, 272, 81),
            "NHL": (2026, 1312, 936),
        }
        recorded = {row["league"]: row for row in record["numeric_closes"]}
        self.assertEqual(set(recorded), set(expected))
        for league, (season, n_games, n_numeric) in expected.items():
            part = closes.filter(pl.col("league") == league)
            numeric = part.filter(pl.col("draftkings_home_close_ml").is_not_null())
            self.assertEqual(part.height, n_games)
            self.assertEqual(int(part["season"].unique().to_list()[0]), season)
            self.assertEqual(numeric.height, n_numeric)
            self.assertEqual(numeric["draftkings_close_home_prob"].null_count(), 0)
            self.assertEqual(recorded[league]["season"], season)
            self.assertEqual(recorded[league]["games"], n_games)
            self.assertEqual(recorded[league]["numeric"], n_numeric)
            home = numeric["draftkings_home_close_ml"].to_list()
            away = numeric["draftkings_away_close_ml"].to_list()
            stored = numeric["draftkings_close_home_prob"].to_list()
            for home_ml, away_ml, stored_prob in zip(home, away, stored):
                home_raw = _american_implied(home_ml)
                away_raw = _american_implied(away_ml)
                self.assertAlmostEqual(home_raw / (home_raw + away_raw), stored_prob, places=12)

    def test_walk_forward_covers_each_nba_game_once(self) -> None:
        games = load_games().filter(pl.col("league") == "NBA")
        preds = walk_forward(
            games, prior_games=10, home_edge=1.7, sigma=16.0, league_ppg=115.0
        )
        self.assertEqual(preds.height, games.height)
        self.assertTrue(preds["p_home"].is_between(0, 1).all())
        self.assertEqual(json.loads(SNAPSHOT_PATH.read_text())["copied_on"], "2026-12-03")


if __name__ == "__main__":
    unittest.main()
