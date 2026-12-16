from models import Fan, Match, Prediction
from storage import JsonManager


class MatchdayCLI:
    def __init__(self):
        self.storage = JsonManager()
        self.users, self.leagues, self.matches, self.predictions = self.storage.load_all()
        self.current_user = None

    def save(self):
        self.storage.save_all(self.users, self.leagues, self.matches, self.predictions)

    def find_match(self, match_id):
        return next((m for m in self.matches if m.match_id == match_id), None)

    def list_matches(self, matches=None):
        items = self.matches if matches is None else matches
        for m in items:
            score = f"{m.home_score}-{m.away_score}" if m.home_score is not None else "vs"
            print(f"[{m.match_id}] {m.home_team} {score} {m.away_team} ({m.status}) - {m.kickoff}")

    def run(self):
        while True:
            if not self.current_user:
                print("\n=== MATCHDAY SPORTS HUB ===")
                choice = input("1. Login  2. Register  0. Exit: ").strip()
                if choice == "1":
                    self.login()
                elif choice == "2":
                    self.register()
                elif choice == "0":
                    break
            elif self.current_user.get_role() == "admin":
                self.admin_menu()
            else:
                self.fan_menu()

    def login(self):
        email = input("Email: ").strip().lower()
        self.current_user = next((u for u in self.users if u.email == email), None)
        print(f"Welcome, {self.current_user.username}!" if self.current_user else "User not found.")

    def register(self):
        username = input("Username: ").strip()
        email = input("Email: ").strip().lower()
        club = input("Favorite club: ").strip() or "None"
        if any(u.email == email for u in self.users):
            print("Email already registered.")
            return
        try:
            fan = Fan(f"u{len(self.users) + 1}", username, email, club)
        except ValueError as err:
            print(f"Error: {err}")
            return
        self.users.append(fan)
        self.save()
        self.current_user = fan

    def show_matches_and_standings(self):
        print("\n--- MATCHES ---")
        self.list_matches()

        print("\n--- STANDINGS ---")
        for lg in self.leagues:
            print(f"\n{lg.name}:")
            for i, row in enumerate(lg.get_standings(), 1):
                print(f"  {i}. {row['team']} | P:{row['played']} GD:{row['gd']} PTS:{row['points']}")

    def fan_menu(self):
        user = self.current_user
        print(f"\n--- FAN: {user.username} ({user.favorite_club}) | Points: {user.total_points()} ---")
        choice = input(
            "1. Matches & Standings  2. Watchlist  3. Predict Score  4. Leaderboard  5. Fan Predictions  0. Logout: "
        ).strip()

        if choice == "1":
            self.show_matches_and_standings()
        elif choice == "2":
            print("\nAll Matches:")
            self.list_matches()
            print("Saved Match IDs:", [m.match_id for m in user.watchlist] or "None")
            mid = input("Match ID to add/remove (or Enter to skip): ").strip()
            match = self.find_match(mid)
            if match:
                user.remove_from_watchlist(mid) if match in user.watchlist else user.add_to_watchlist(match)
                self.save()
                print("Watchlist updated!")
        elif choice == "3":
            self.predict_score()
        elif choice == "4":
            fans = sorted([u for u in self.users if u.get_role() == "fan"], key=lambda f: f.total_points(), reverse=True)
            for i, f in enumerate(fans, 1):
                print(f"{i}. {f.username} ({f.favorite_club}) - {f.total_points()} pts")
        elif choice == "5":
            self.check_fan_predictions()
        elif choice == "0":
            self.current_user = None

    def predict_score(self):
        upcoming = [m for m in self.matches if m.status == "NS"]
        if not upcoming:
            print("No upcoming matches available.")
            return

        print("\nUpcoming Matches:")
        self.list_matches(upcoming)

        mid = input("Upcoming Match ID: ").strip()
        match = self.find_match(mid)
        if not match or match.status != "NS":
            print("Invalid or finished match.")
            return
        try:
            home = int(input(f"{match.home_team} goals: "))
            away = int(input(f"{match.away_team} goals: "))
            pred = Prediction(f"p{len(self.predictions) + 1}", self.current_user.user_id, mid, home, away)
        except ValueError as err:
            print(f"Invalid input: {err}")
            return
        self.predictions.append(pred)
        self.current_user.add_prediction(pred)
        match.add_prediction(pred)
        self.save()
        print("Prediction saved!")

    def check_fan_predictions(self):
        fans = [u for u in self.users if u.get_role() == "fan"]
        print("\nFans:", ", ".join(f"{f.username} ({f.user_id})" for f in fans))
        query = input("Enter fan username or ID: ").strip().lower()
        fan = next((f for f in fans if f.username.lower() == query or f.user_id.lower() == query), None)
        if not fan:
            print("Fan not found.")
            return

        print(f"\n--- {fan.username.upper()}'S PREDICTIONS (Total: {fan.total_points()} pts) ---")
        if not fan.predictions:
            print("No predictions yet.")
        for p in fan.predictions:
            m = self.find_match(p.match_id)
            teams = f"{m.home_team} vs {m.away_team}" if m else p.match_id
            print(f"[{p.prediction_id}] {teams} | Pick: {p.predicted_home}-{p.predicted_away} | Pts: {p.points_awarded}")

    def admin_menu(self):
        print(f"\n--- ADMIN: {self.current_user.username} ---")
        choice = input(
            "1. Matches & Standings  2. Add Match  3. Record Result  4. Fan Predictions  0. Logout: "
        ).strip()

        if choice == "1":
            self.show_matches_and_standings()
        elif choice == "2":
            for i, lg in enumerate(self.leagues, 1):
                print(f"{i}. {lg.name}")
            try:
                lg = self.leagues[int(input("League number: ")) - 1]
                home = input("Home team: ").strip()
                away = input("Away team: ").strip()
                kickoff = input("Kickoff: ").strip()
                if not home or not away or not kickoff:
                    raise ValueError("All fields are required.")
                match = Match(f"m{len(self.matches) + 1}", lg.league_id, home, away, kickoff)
            except (ValueError, IndexError) as err:
                print(f"Invalid match details: {err}")
                return
            self.matches.append(match)
            lg.add_match(match)
            self.save()
            print("Match added!")
        elif choice == "3":
            pending = [m for m in self.matches if m.status != "FT"]
            if not pending:
                print("No unfinished matches.")
                return
            print("\nUnfinished Matches:")
            self.list_matches(pending)

            mid = input("Match ID to finalize: ").strip()
            match = self.find_match(mid)
            if not match or match.status == "FT":
                print("Invalid or already finished match.")
                return
            try:
                home = int(input(f"{match.home_team} final score: "))
                away = int(input(f"{match.away_team} final score: "))
                self.current_user.update_match_score(match, home, away)
            except ValueError as err:
                print(f"Invalid score: {err}")
                return
            self.save()
            print("Result saved & predictions scored!")
        elif choice == "4":
            self.check_fan_predictions()
        elif choice == "0":
            self.current_user = None