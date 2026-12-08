"""Faded worked examples: the same pattern three times, with less of it written each time.

Example 1 is complete: read it and explain each line to your partner.
Examples 2 and 3 have blanks (____). Fill them so the checks at the bottom pass, then run:

    uv run python faded.py
"""


# Example 1 (complete): the highest known temperature, None when nothing is known
def highest(temps):
    best = None
    for t in temps:
        if t is None:
            continue
        if best is None or t > best:
            best = t
    return best


# Example 2 (two blanks): the lowest known humidity, None when nothing is known
def lowest(humidity):
    best = None
    for h in humidity:
        if h is None:
            ____
        if best is None or ____:
            best = h
    return best


# Example 3 (most lines blank): the spread of known temperatures (highest minus lowest)
def spread(temps):
    top = None
    bottom = None
    for t in temps:
        ____
        ____
        ____
        ____
        ____
    if top is None:
        return None
    return top - bottom


if __name__ == "__main__":
    assert highest([21.0, None, 27.5, 19.0]) == 27.5
    assert lowest([60.0, None, 55.5, 70.0]) == 55.5
    assert lowest([None]) is None
    assert lowest([0.0, 5.0]) == 0.0
    assert spread([21.0, None, 27.5, 19.0]) == 8.5
    assert spread([]) is None
    assert spread([-2.0, 3.0]) == 5.0
    print("all faded examples pass")
