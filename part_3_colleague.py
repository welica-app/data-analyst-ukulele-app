"""A function that a colleague left behind. Nobody has tested it yet."""


def people_by(taps, column):
    counts = taps.groupby([column, "step"])["person"].count()
    return counts.unstack(fill_value=0)
