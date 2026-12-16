# Matchday Sports Hub Backend

A Python command-line application for tracking football fixtures, league standings, fan watchlists, and match score predictions using Object-Oriented Programming (OOP) and JSON file persistence.

## What the CLI Can Do

### Authentication
* **Login:** Sign in using an existing fan or admin email address.
* **Fan Registration:** Create a new fan account with username validation, regex email checking, and a favorite club, automatically saved to `data/db.json`.

### Fan Menu
* **View Matches & Standings:** Browse all fixtures (scores, `NS`/`LIVE`/`FT` status, and kickoff times) alongside live league tables (`P`, `GD`, `PTS`) calculated from finished matches.
* **Manage Watchlist:** View all matches and toggle fixtures on or off a personal watchlist by Match ID.
* **Predict Scores:** Submit scoreline predictions for upcoming (`NS`) matches.
* **Fan Leaderboard:** View all fans ranked from highest to lowest total prediction points.
* **Check Fan Predictions:** Look up any fan by username or ID to inspect their individual score picks and points earned.

### Admin Menu
* **View Matches & Standings:** Monitor all scheduled and completed fixtures and current league tables.
* **Add New Match:** Schedule a new fixture under an existing league with home team, away team, and kickoff time.
* **Record Match Result:** Finalize scores for unfinished matches (`FT`), which automatically updates league standings and awards points to every linked fan prediction (**3 points** for an exact scoreline, **1 point** for the right winner or draw, **0 points** otherwise).
* **Check Fan Predictions:** Inspect any fan's submitted predictions and points breakdown.

## Project Structure

```text
matchday-sports-hub-backend/
├── models/
│   ├── __init__.py
│   ├── user.py          # Base User class with @property & regex validation
│   ├── fan.py           # Fan subclass (watchlist, predictions, points)
│   ├── admin.py         # Admin subclass (match creation & score updates)
│   ├── league.py        # League class (1-to-many matches & standings table)
│   ├── match.py         # Match class (fixtures, statuses, result triggers)
│   └── prediction.py    # Prediction class (score picks & automatic scoring)
├── storage/
│   ├── __init__.py
│   └── json_manager.py  # Loads/saves objects and rebuilds links in data/db.json
├── cli/
│   ├── __init__.py
│   └── menu.py          # Terminal login, registration, fan & admin menus
├── data/
│   └── db.json          # Starter leagues, matches, users, and predictions
└── main.py              # Application entry point
```

## OOP Design Highlights

* **Inheritance & Polymorphism:** `Fan` and `Admin` inherit shared attributes (`user_id`, `username`, `email`) from `User` using `super()`, and override `get_role()` to route users to their respective CLI menus.
* **Encapsulation:** `@property` getters and setters validate usernames, regex-checked email addresses, match statuses (`NS`, `LIVE`, `FT`), and non-negative scores.
* **JSON Persistence:** `JsonManager` converts model instances with `to_dict()` / `from_dict()` and reconnects watchlists, leagues, and predictions on startup.

## How to Run

1. Ensure **Python 3.10+** is installed.
2. From the project root folder, launch the CLI:
   ```bash
   python3 main.py
   ```

## Demo Accounts (`data/db.json`)

* **Admin Login:** `admin@matchday.com`
* **Fan Login:** `george@matchday.com` or `alex@matchday.com`