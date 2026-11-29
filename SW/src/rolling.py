"""Prefix statistics.

rolling_max([1, 3, 2, 5]) -> [1, 3, 3, 5]
rolling_max([]) -> []
"""


def rolling_max(values):
    """Return the max of each prefix of values.

    BUG (lab): currently keeps the last value instead of the running max.
    """
    if not values:
        return []
    out = []
    last = None
    for x in values:
        last = x
        out.append(last)
    return out
