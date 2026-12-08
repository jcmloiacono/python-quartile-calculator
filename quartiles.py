"""Calculate quartiles using the median of each half of a data set."""

import argparse
import math


def _median(sorted_values):
    middle = len(sorted_values) // 2
    if len(sorted_values) % 2:
        return sorted_values[middle]
    left, right = sorted_values[middle - 1:middle + 1]
    total = left + right
    return total / 2 if math.isfinite(total) else left / 2 + right / 2


def quartiles(values):
    numbers = list(values)
    if len(numbers) < 2:
        raise ValueError('Provide at least two numbers.')
    if not all(math.isfinite(value) for value in numbers):
        raise ValueError('All values must be finite numbers.')
    numbers.sort()
    middle = len(numbers) // 2
    lower = numbers[:middle]
    upper = numbers[middle + len(numbers) % 2:]
    return _median(lower), _median(numbers), _median(upper)


def main():
    parser = argparse.ArgumentParser(description='Calculate quartiles using the median-of-halves method.')
    parser.add_argument('numbers', type=float, nargs='+', help='at least two finite numbers')
    args = parser.parse_args()
    try:
        result = quartiles(args.numbers)
    except ValueError as exc:
        parser.error(str(exc))
    for number, value in enumerate(result, 1):
        print(f'Q{number}: {value}')


if __name__ == '__main__':
    main()
