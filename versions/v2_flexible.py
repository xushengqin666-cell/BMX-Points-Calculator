"""
BMX Club Points Calculator — Version 2 (Merit / Achieved+)
v1 → v2 improvements:
  - Number of riders & races is now INPUT (was hard-coded). 1-8 riders, 1-6 races.
  - Use of constants extracted to module level with descriptive names.
Advanced techniques used (3):
  1. User-defined functions with parameters (calculate_tally, get_rider_placings …)
  2. Indexed structure (dict) for rider placings
  3. Non-core library: PANDA — used to display formatted table

Author: Elvis Xu — Takapuna Grammar School
"""

import pandas   # 3rd-party library used for tabulated display


POINTS = {1: 5, 2: 3, 3: 1}   # placing -> points; any other value (incl. 0) = 0


def not_blank(prompt):
    """Prompt until the user enters a non-blank string."""
    while True:
        v = input(prompt).strip()
        if v:
            return v
        print("  Cannot be blank.")


def get_integer(prompt, low, high):
    """Prompt until the user enters an int in [low, high]."""
    while True:
        raw = input(prompt).strip()
        try:
            v = int(raw)
            if low <= v <= high:
                return v
            print(f"  Must be between {low} and {high}.")
        except ValueError:
            print("  Must be a whole number.")


def get_placing(rider_name, race_num):
    """Prompt for one rider's placing in one race (0 = DNQ)."""
    return get_integer(f"  {rider_name} - Race {race_num} placing (0=DNQ): ", 0, 50)


def get_rider_placings(rider_name, num_races):
    """Return a list of num_races placings for one rider."""
    print(f"\n  Enter placings for {rider_name}:")
    return [get_placing(rider_name, r) for r in range(1, num_races + 1)]


def calculate_tally(placings):
    """Sum points using the POINTS table. Returns int."""
    return sum(POINTS.get(p, 0) for p in placings)


def build_dataframe(riders, num_races):
    """Convert the riders dict into a PANDA DataFrame for display."""
    rows = []
    for name, placings in riders.items():
        row = {"Rider": name}
        for r in range(1, num_races + 1):
            row[f"Race {r}"] = placings[r - 1]
        row["Tally"] = calculate_tally(placings)
        rows.append(row)
    return pandas.DataFrame(rows).set_index("Rider")


def print_screen(team_name, riders, num_races):
    """Print the placings grid + per-rider breakdown (required screen format)."""
    print(f"\nTeam {team_name.upper()}")
    print("\nPlacings")
    header = "".join(f"{f'Race {r}':<10}" for r in range(1, num_races + 1)) + "Tally"
    print(header)

    for name, placings in riders.items():
        tally = calculate_tally(placings)
        row = f"{name:<10}" + "".join(f"{p:<10}" for p in placings) + f"{tally}"
        print(row)

    print(f"\nTEAM {team_name.upper()}")
    for name, placings in riders.items():
        tally = calculate_tally(placings)
        print(f"\n{name}'s Results")
        print("Placings:")
        for r, p in enumerate(placings, 1):
            print(f"  Race {r}: {p}")
        print(f"Tally for {num_races} races: {tally} points")


def main():
    team_name = not_blank("Enter team name: ")
    num_riders = get_integer("How many riders in this team (1-8)? ", 1, 8)
    num_races = get_integer("How many races in this competition (1-6)? ", 1, 6)

    # Indexed structure: dict {rider_name: list_of_placings}
    riders = {}
    for i in range(num_riders):
        print(f"\nRider {i + 1} of {num_riders}")
        name = not_blank("  Rider name: ")
        riders[name] = get_rider_placings(name, num_races)

    print_screen(team_name, riders, num_races)

    df = build_dataframe(riders, num_races)
    print("\n[Formatted table - PANDA]")
    print(df)


main()
