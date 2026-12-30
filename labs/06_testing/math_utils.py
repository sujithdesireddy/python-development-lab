"""Small pure functions for the testing lab."""


def average(values):
    if not values:
        raise ValueError("average() requires at least one value")
    return sum(values) / len(values)


def is_even(number):
    return number % 2 == 0
