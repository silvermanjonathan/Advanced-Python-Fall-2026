"""Session 14: a staircase of stars, printed by a function that calls itself."""


def stairs(n):
    """Print a row of n stars, then the rows under it, down to one star."""
    if n > 0:
        print("*" * n)
        stairs(n - 1)


stairs(4)
