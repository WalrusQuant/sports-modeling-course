"""Checks that the frozen snapshot matches the record in data/snapshot.json."""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

import polars as pl

from course.data import (
    GAMES_PATH,
    PLAYER_GAMES_PATH,
    SNAPSHOT_PATH,
    load_games,
    load_nba_player_games,
    load_snapshot,
)
from course.ratings import logistic_win_chance, normal_win_chance, walk_forward

ROOT = Path(__file__).resolve().parents[1]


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
