"""Deliberately broken starter for the debugging lab."""


def average(values):
    # TODO: Handle an empty list before dividing.
    return sum(values) / len(values)


def main():
    samples = [10, 20, 30]
    print("Average:", average(samples))
    print("Empty average:", average([]))


if __name__ == "__main__":
    main()
