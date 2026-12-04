# Sports modeling course

Interactive lessons on team ratings. Each lesson is a [marimo](https://marimo.io) notebook: a short explanation, the frozen game results, and controls (sliders and dropdowns) that recompute the figures when you move them.

The course covers how a rating becomes a win chance, how a rating moves after a game, home advantage and rest, Bayesian shrinkage, margin and total, NBA player logs, simulating a season, checking a model with calibration and log loss, and grading that check against the DraftKings closing price.

Start with the getting-started guide, [GETTING_STARTED.md](GETTING_STARTED.md).

## Lessons

Open them in this order.

| | Notebook | Guide | What it covers |
| --- | --- | --- | --- |
| 1 | `lessons/01_ratings_and_win_chance.py` | [guide](guides/01_ratings_and_win_chance.md) | A rating is a number for team strength. A curve turns the gap between two ratings into a win chance. |
| 2 | `lessons/02_updating_a_rating.py` | [guide](guides/02_updating_a_rating.md) | After each game the rating steps by `K` times the surprise. `K` is how fast the rating moves. |
| 3 | `lessons/03_home_rest_and_back_to_backs.py` | [guide](guides/03_home_rest_and_back_to_backs.md) | Home win rates, days since the previous game, and back-to-backs. |
| 4 | `lessons/04_bayesian_updating.py` | [guide](guides/04_bayesian_updating.md) | A prior, the games so far, and the posterior. A small sample is pulled toward the prior. |
| 5 | `lessons/05_margin_and_total.py` | [guide](guides/05_margin_and_total.md) | Points scored and allowed, so a prediction has a margin and a total. |
| 6 | `lessons/06_player_ratings.py` | [guide](guides/06_player_ratings.md) | NBA plus/minus, shrunk toward zero, and the team's margin when a player is out. |
| 7 | `lessons/07_simulating_a_season.py` | [guide](guides/07_simulating_a_season.md) | Replay the schedule from the game chances and see the spread of win totals. |
| 8 | `lessons/08_checking_a_model.py` | [guide](guides/08_checking_a_model.md) | Calibration and log loss for chances built from earlier games only. |
| 9 | `lessons/09_grading_against_the_closing_line.py` | [guide](guides/09_grading_against_the_closing_line.md) | The same walk-forward check, set next to the DraftKings closing price on games that have a numeric close. |

Lesson 6 uses NBA player game logs. Public logs for MLB, NFL, and NHL are split by role (pitching and batting, passing and rushing and receiving, skaters and goalies), so those leagues are not in the player file.

## Install

Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`pip install -e .` installs the same pinned packages and the `course` helpers.

## Run a lesson

From the repository root:

```bash
marimo edit lessons/01_ratings_and_win_chance.py
```

That opens the notebook in a browser. Move a slider or change a dropdown and the cells that read it run again.

To serve a lesson as an app:

```bash
marimo run lessons/01_ratings_and_win_chance.py
```

Replace the filename to open a later lesson. The lessons read `data/games.parquet` from disk. Lesson 6 also reads `data/nba_player_games.parquet`. Lesson 9 also reads `data/draftkings_closes.parquet`. They do not download data when you open them.

## Data snapshot

The games are a frozen copy of public [sportsleader-data](https://github.com/WalrusQuant/sportsleader-data) release files. The manifest used to choose them is [`manifest.json`](https://github.com/WalrusQuant/sportsleader-data/releases/download/manifest/manifest.json), generated at `2026-12-03T10:17:28+00:00`.

Stored games are **completed regular-season** rows only (`season_type == regular`, `completed == true`, both scores present). Postponed rows, canceled rows, and the postseason are left out. In-progress seasons are left out: NBA 2027 (325 rows), NFL 2026 (180 rows), and NHL 2027 (459 rows) on that manifest.

NBA and NHL season numbers are the ending year used in those release files. NBA 2026 is the 2025–26 season. NHL 2026 is the 2025–26 season.

| League | Season | Source file | Source rows | Stored rows |
| --- | --- | --- | --- | --- |
| MLB | 2026 | [mlb_games/2026.parquet](https://github.com/WalrusQuant/sportsleader-data/releases/download/mlb_games/2026.parquet) | 2499 | 2429 |
| NBA | 2026 | [nba_games/2026.parquet](https://github.com/WalrusQuant/sportsleader-data/releases/download/nba_games/2026.parquet) | 1320 | 1231 |
| NFL | 2025 | [nfl_games/2025.parquet](https://github.com/WalrusQuant/sportsleader-data/releases/download/nfl_games/2025.parquet) | 285 | 272 |
| NHL | 2026 | [nhl_games/2026.parquet](https://github.com/WalrusQuant/sportsleader-data/releases/download/nhl_games/2026.parquet) | 1395 | 1312 |

**5,244** games are stored in `data/games.parquet`.

Lesson 6 also uses `data/nba_player_games.parquet`: NBA regular-season player game logs for 2026, **32,188** rows stored from **34,607** in [nba_player_game_logs/2026.parquet](https://github.com/WalrusQuant/sportsleader-data/releases/download/nba_player_game_logs/2026.parquet).

`data/snapshot.json` records the source URL, source checksum, season, source row count, and stored row count for the game and player files. It also records the checksum, row count, and numeric-close counts for `data/draftkings_closes.parquet`.

Game and player rows are a filtered copy of sportsleader-data, which collects public data, chiefly from ESPN. This course is not affiliated with ESPN or the leagues. The game file and the player file do not include ratings, forecasts, or betting lines. Ratings in the lessons are computed from these scores.

`data/draftkings_closes.parquet` is a separate file for lesson 9. It holds DraftKings closing moneylines, one row per game in `data/games.parquet`, joined on league and game id. A null moneyline means there is no numeric DraftKings close. A close stored as the text OFF is null in this file. The lesson turns the two American moneylines into a vig-removed home price. That price is a market price with the book's margin removed.

| League | Season | Games | Numeric DraftKings closes |
| --- | --- | --- | --- |
| MLB | 2026 | 2429 | 2429 |
| NBA | 2026 | 1231 | 974 |
| NFL | 2025 | 272 | 81 |
| NHL | 2026 | 1312 | 936 |

## License

The lessons and course code are under the MIT license. See `LICENSE`.

Marimo is a dependency and stays under Apache 2.0. This repository does not include marimo's code.

The frozen game and player files in `data/` are a filtered copy of public sportsleader-data. The underlying rows stay under the terms of their sources, chiefly ESPN. This MIT license does not relicense that data.
