"""
CLI Garden Simulator - Track daily habits by growing or withering pixel-art plants.
Reads habit and daily answers from command-line arguments to avoid blocked input.
Usage: python main.py [habit] [answer1] [answer2] ...
  habit: name of the habit (default: "Generic")
  answers: 'y' (yes), 'n' (no), 'q' (quit) for each day
"""

import datetime
import sys
from typing import Dict, List

# Pixel art stages (0: seed, 1: sprout, 2: small plant, 3: budding, 4: blooming, 5: majestic)
PLANT_ART: Dict[int, str] = {
    0: """
      .---.
     /   _  \\
    (   / \\   )
     \\"---"/
      '---'
    """,
    1: """
       _
      ( )
       |
      _|_
    """,
    2: """
       \\ /,
        Y
        |
       _|_
    """,
    3: """
       ,*.
      (  )*
       \\|/
        |
       _|_
    """,
    4: """
      (@)(@)
       \\|/
        |
       _|_
    """,
    5: """
       \\\\|//
      (@)(@)
       \\|/
        |
     ,~~|~~.
    """,
}


def get_plant_art(stage: int) -> str:
    """Return the ASCII art for the given plant stage."""
    capped_stage = min(stage, max(PLANT_ART.keys()))
    return PLANT_ART.get(capped_stage, PLANT_ART[0])


def main() -> None:
    print("Welcome to the CLI Garden Simulator!")

    # parse command line: habit + sequence of answers
    args = sys.argv[1:]
    if args:
        habit = args[0]
    else:
        habit = "Generic"
    habit = habit.strip() or "Generic"

    # remaining arguments are the daily yes/no/quit answers
    answers: List[str] = args[1:] if len(args) > 1 else []

    print(f"Each day you {'water' if habit != 'Generic' else 'tend'} your plant by completing '{habit}'.\n")

    current_date = datetime.date.today()
    streak = 0
    stage = 0

    print(f"--- Day 1: {current_date.isoformat()} ---")
    print(get_plant_art(stage))
    print(f"Current streak: {streak} day(s)")

    for answer in answers:
        choice = answer.strip().lower()
        if choice == 'q':
            print("\nThank you for gardening! Until next time.")
            return
        elif choice == 'y':
            streak += 1
            stage = min(streak, 5)
            print("Great job! Your plant grows stronger.\n")
        elif choice == 'n':
            streak = 0
            stage = 0
            print("Oh no! The plant lost some leaves...\n")
        else:
            print(f"Invalid input '{answer}'. Skipping day.\n")
            continue

        # advance to next day
        current_date += datetime.timedelta(days=1)
        day_number = (current_date - datetime.date.today()).days + 1
        print(f"--- Day {day_number}: {current_date.isoformat()} ---")
        print(get_plant_art(stage))
        print(f"Current streak: {streak} day(s)")

    # if no more answers, end simulation
    if not answers:
        print("\nNo answers provided. Exiting garden simulator.")
    else:
        print("\nEnd of provided answers. Your garden awaits another day.")


if __name__ == '__main__':
    main()