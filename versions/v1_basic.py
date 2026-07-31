"""
BMX Club Points Calculator — Version 1 (Basic / Achieved)
Advanced techniques used (2):
  1. User-defined functions (calculate_tally / get_placing / get_rider_placings)
  2. Indexed structure: Python dict storing {rider_name: [placings]}
Sequential + iterative + conditional logic used.
Counts are hard-coded (6 riders, 4 races) — that's v2's improvement.

Author: Elvis Xu — Takapuna Grammar School
"""


# ---------- Constants ----------
POINTS = {1: 5, 2: 3, 3: 1}     # placing -> points; anything else (incl. 0) = 0
NUM_RIDERS = 6
NUM_RACES = 4


# ---------- Functions ----------
def get_placing(rider_name, race_num):
    """Ask for one rider's placing in one race. 0 = did not compete."""
    while True:
        raw = input(f"  {rider_name} - Race {race_num} placing (0=DNQ): ").strip()
        try:
            placing = int(raw)
            if 0 <= placing <= 50:
                return placing
            print("    Must be 0–50. Try again.")
        except ValueError:
            print("    Must be a whole number. Try again.")


def calculate_tally(placings):
    """Sum points across the placings list. Returns int."""
    tally = 0
    for p in placings:
        tally += POINTS.get(p, 0)
    return tally


def get_rider_placings(rider_name, num_races):
    """Collect placings for one rider. Returns list[int] of length num_races."""
    print(f"\n  Enter placings for {rider_name}:")
    placings = []
    for r in range(1, num_races + 1):
        placings.append(get_placing(rider_name, r))
    return placings


# ---------- Main routine ----------
def main():
    team_name = input("Enter team name: ").strip()

    # Indexed structure: dictionary {rider_name: [placing, ...]}
    riders = {}

    for i in range(NUM_RIDERS):
        print(f"\nRider {i + 1} of {NUM_RIDERS}")
        name = input("  Rider name: ").strip()
        riders[name] = get_rider_placings(name, NUM_RACES)

    # ---------- Screen output ----------
    print(f"\nTeam {team_name.upper()}")
    print("\nPlacings")
    print(f"{'Race 1':<10}{'Race 2':<10}{'Race 3':<10}{'Race 4':<10}Tally")

    for name, placings in riders.items():
        tally = calculate_tally(placings)
        row = f"{name:<10}"
        for p in placings:
            row += f"{p:<10}"
        print(f"{row}{tally}")

    # Per-rider summary
    print(f"\nTEAM {team_name.upper()}")
    for name, placings in riders.items():
        tally = calculate_tally(placings)
        print(f"\n{name}'s Results")
        print("Placings:")
        for r, p in enumerate(placings, 1):
            print(f"  Race {r}: {p}")
        print(f"Tally for {NUM_RACES} races: {tally} points")


main()
