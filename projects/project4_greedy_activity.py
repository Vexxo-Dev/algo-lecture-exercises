"""Greedy project: Activity Selection (Lecture 4 - Greedy Algorithms).

Choose the maximum number of non-overlapping activities from a set,
each with a start and finish time. Solved with the greedy rule:
always pick the activity that finishes earliest.
"""


def activity_selection(activities):
    """activities: list of (name, start, finish). Returns chosen list."""
    # sort by finish time
    ordered = sorted(activities, key=lambda x: x[2])
    chosen = []
    last_finish = None
    for name, start, finish in ordered:
        if last_finish is None or start >= last_finish:
            chosen.append((name, start, finish))
            last_finish = finish
    return chosen


def run_activity_selection():
    activities = [
        ("A1", 1, 4),
        ("A2", 3, 5),
        ("A3", 0, 6),
        ("A4", 5, 7),
        ("A5", 3, 9),
        ("A6", 5, 9),
        ("A7", 6, 10),
        ("A8", 8, 11),
        ("A9", 8, 12),
        ("A10", 2, 14),
        ("A11", 12, 16),
    ]
    chosen = activity_selection(activities)
    print("=" * 60)
    print("Activity Selection (Greedy - earliest finish first)")
    print("=" * 60)
    print(f"Total activities: {len(activities)}")
    print(f"Selected {len(chosen)} activities:")
    for name, s, f in chosen:
        print(f"  {name}: start={s}, finish={f}")
    print("=" * 60)


if __name__ == "__main__":
    run_activity_selection()
