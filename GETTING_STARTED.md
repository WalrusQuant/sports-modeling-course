# Getting started

The lesson files are Python files. Opening one on GitHub shows the source code. GitHub does not run marimo, so there are no sliders, charts, or interactive lesson there.

The interactive lesson starts when you run marimo on your own computer.

## 1. Get a copy of the repo

Clone it:

```bash
git clone https://github.com/WalrusQuant/sports-modeling-course.git
cd sports-modeling-course
```

Fork the repo first if you want your own copy, then clone your fork instead of the address above.

## 2. Install

You need Python 3.11 or newer.

From the repository root, create a virtual environment and install the pinned packages:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\activate` instead of `source .venv/bin/activate`.

## 3. Open the first lesson

From the repository root:

```bash
marimo edit lessons/01_ratings_and_win_chance.py
```

That opens the lesson in a browser. You see the explanation, tables, charts, and controls. Moving a slider or changing a dropdown reruns the cells that depend on it.

To open the same lesson as an app, with the code hidden:

```bash
marimo run lessons/01_ratings_and_win_chance.py
```

The controls still work.

Replace the filename to open a later lesson. The lessons are numbered 01 through 09, in `lessons/`.

The game data is already in `data/`. Lesson 9 also reads DraftKings closing moneylines from `data/draftkings_closes.parquet`. Nothing is downloaded when a lesson opens.

## Companion guides

Each lesson has a companion guide in `guides/`. The guides are numbered 01 through 09, from [guides/01_ratings_and_win_chance.md](guides/01_ratings_and_win_chance.md) through [guides/09_grading_against_the_closing_line.md](guides/09_grading_against_the_closing_line.md). The Guide column in the README lesson table links to the same files.
