"""Session 14: a function that calls itself, counting down to liftoff."""


def countdown(n):
    """Print n, then count down from n - 1, until n is 0."""
    if n == 0:
        print("liftoff")
    else:
        print(n)
        countdown(n - 1)


countdown(3)
