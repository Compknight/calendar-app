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

def next_month(s: State) -> None:
    s.year, s.month = (s.year + 1, 1) if s.month == 12 else (s.year, s.month + 1)

def prev_month(s: State) -> None:
    s.year, s.month = (s.year - 1, 12) if s.month == 1 else (s.year, s.month - 1)

def quit_app(s: State) -> None:
    s.running = False

KEYMAP = {"n": next_month, "p": prev_month, "q": quit_app}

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
        key = input("[n]ext [p]rev [q]uit > ").strip().lower()
        handler = KEYMAP.get(key)
        if handler:
            handler(state)

if __name__ == "__main__":
    main()