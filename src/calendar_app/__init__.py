from dataclasses import dataclass
from datetime import date
import calendar
import os

@dataclass
class State:
    year: int
    month: int
    week_start: int = 0  # 0 = Monday
    running: bool = True

def ask_int(prompt: str, low: int, high: int) -> int | None:
    """Ask for an integer in [low, high]. Return None if the user enters nothing."""
    while True:
        raw = input(prompt).strip()
        if raw == "":
            return None  # blank = cancel
        try:
            value = int(raw)
        except ValueError:
            print(f"'{raw}' is not a whole number.")
            continue
        if not low <= value <= high:
            print(f"Please enter a number from {low} to {high}.")
            continue
        return value

def next_month(s: State) -> None:
    s.year, s.month = (s.year + 1, 1) if s.month == 12 else (s.year, s.month + 1)

def prev_month(s: State) -> None:
    s.year, s.month = (s.year - 1, 12) if s.month == 1 else (s.year, s.month - 1)

def goto_month(s: State) -> None:
    year = ask_int("Year (1-9999, blank to cancel): ", 1, 9999)
    if year is None:
        return
    month = ask_int("Month (1-12, blank to cancel): ", 1, 12)
    if month is None:
        return
    s.year, s.month = year, month

def quit_app(s: State) -> None:
    s.running = False

KEYMAP = {"n": next_month, "p": prev_month, "g": goto_month, "q": quit_app}

def render(s: State) -> None:
    os.system('cls')
    if 1 <= s.month <= 12:
        print(calendar.month(s.year, s.month))
    else:
        print("Invalid month. Please enter a number between 1 and 12.")

def main() -> None:
    today = date.today()
    state = State(today.year, today.month)
    while state.running:
        render(state)
        key = input("[n]ext [p]rev [g]o to month [q]uit > ").strip().lower()
        handler = KEYMAP.get(key)
        if handler:
            handler(state)

if __name__ == "__main__":
    main()