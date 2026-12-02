"""Session 14: the same countdown, with one more line after the call."""


def countdown(n):
    """Count down to liftoff, then print each number again on the way back."""
    if n == 0:
        print("liftoff")
    else:
        print(f"{n} going down")
        countdown(n - 1)
        print(f"{n} coming back")


countdown(3)
