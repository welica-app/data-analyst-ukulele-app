"""Three small tools for the notebook. You can use them without reading this file."""
import random

import pandas as pd

STEPS = ["open_app", "open_form", "finish_form", "play_tune"]


def shares(table):
    """Turn counts of people into shares of the step before, in percent."""
    missing = [step for step in STEPS if step not in table.columns]
    if missing:
        raise ValueError(f"The table needs one column for each step. Missing: {missing}")
    result = pd.DataFrame(index=table.index)
    for before, step in zip(STEPS, STEPS[1:]):
        result[f"{step} %"] = (100 * table[step] / table[before]).round().astype(int)
    return result


def play(share, people, times=1000):
    """Play one week many times by luck alone. Return the range of the middle 95 in 100 results."""
    if not 0 <= share <= 1:
        raise ValueError("Write the share as a division, such as 60 / 80. It must lie between 0 and 1.")
    luck = random.Random(4)
    results = sorted(sum(luck.random() < share for _ in range(people)) for _ in range(times))
    cut = times // 40
    low, high = results[cut], results[times - cut - 1]
    print(f"Played {times:,} times: {people} people, and each one finishes with a chance of {share:.0%}.")
    print(f"In about 95 of 100 played weeks, between {low} and {high} people finished.")
    return low, high


def count_by_two(rows, column_1, column_2, before, step):
    """For each pair of groups: how many people reached one step, and how many of them the next."""
    people = rows.groupby([column_1, column_2, "step"])["person"].nunique().unstack(fill_value=0)
    table = people[[before, step]].copy()
    table["share %"] = (100 * table[step] / table[before]).round().astype(int)
    return table


def ticket_example():
    """60 people at ticket machines, for the example in part 4."""
    groups = [("new", "station", 20, 8), ("old", "station", 10, 4), ("new", "street", 10, 8), ("old", "street", 20, 16)]
    rows, person = [], 0
    for machine, place, started, finished in groups:
        for i in range(started):
            person += 1
            rows.append((person, "start", machine, place))
            if i < finished:
                rows.append((person, "ticket", machine, place))
    return pd.DataFrame(rows, columns=["person", "step", "machine", "place"])
