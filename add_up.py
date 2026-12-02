"""Session 14: a total, returned by a function that calls itself."""


def add_up(n):
    """Return the total of the whole numbers from 1 to n."""
    if n == 0:
        return 0
    else:
        return n + add_up(n - 1)


print(f"add_up(4) is {add_up(4)}")
print(f"add_up(10) is {add_up(10)}")
print(f"add_up(100) is {add_up(100)}")
