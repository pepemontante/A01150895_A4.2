"""
compute_statistics_resuleto.py

Reads numeric values from a text file and computes:
- Mean
- Median
- Mode (can be multiple)
- Population variance
- Standard deviation

Prints results and writes them to StatisticsResults.txt.
"""

import sys
import time
from typing import Dict, List


RESULT_FILENAME = "StatisticsResults.txt"


def read_numbers(filename: str) -> List[float]:
    """
    Read a file line by line and parse valid floats.
    Invalid lines are ignored and reported.

    :param filename: Path to the input file
    :return: List of float values
    """
    numbers: List[float] = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for raw_line in file:
                line = raw_line.strip()
                if not line:
                    continue
                try:
                    numbers.append(float(line))
                except ValueError:
                    print(f"Invalid data ignored: {line}")
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    return numbers


def mean(data: List[float]) -> float:
    """
    Calculate arithmetic mean.

    :param data: List of numbers
    :return: Mean value
    """
    return sum(data) / len(data)


def median(data: List[float]) -> float:
    """
    Calculate median.

    :param data: List of numbers
    :return: Median value
    """
    sorted_data = sorted(data)
    n = len(sorted_data)
    mid = n // 2

    if n % 2 == 0:
        return (sorted_data[mid - 1] + sorted_data[mid]) / 2.0

    return sorted_data[mid]


def mode(data: List[float]) -> List[float]:
    """
    Calculate mode(s). Returns a list because there may be multiple modes.

    :param data: List of numbers
    :return: List of mode values
    """
    frequency: Dict[float, int] = {}
    for value in data:
        frequency[value] = frequency.get(value, 0) + 1

    max_count = max(frequency.values())
    return [key for key, count in frequency.items() if count == max_count]


def variance(data: List[float], mean_value: float) -> float:
    """
    Calculate population variance.

    :param data: List of numbers
    :param mean_value: Precomputed mean
    :return: Variance value
    """
    return sum((x - mean_value) ** 2 for x in data) / len(data)


def std_dev(variance_value: float) -> float:
    """
    Calculate standard deviation from variance.

    :param variance_value: Variance value
    :return: Standard deviation
    """
    return variance_value ** 0.5


def build_output(stats: Dict[str, object], elapsed: float) -> str:
    """
    Build the final report string.

    :param stats: Dictionary with computed statistics
    :param elapsed: Execution time in seconds
    :return: Formatted report string
    """
    return (
        "Results:\n"
        f"Mean: {stats['mean']}\n"
        f"Median: {stats['median']}\n"
        f"Mode: {stats['mode']}\n"
        f"Variance: {stats['variance']}\n"
        f"Standard Deviation: {stats['std_dev']}\n"
        f"Execution Time: {elapsed:.6f} seconds\n"
    )


def main() -> None:
    """
    Program entry point. Validates args, computes stats, prints and saves.
    """
    if len(sys.argv) < 2:
        print("Usage: python compute_statistics_resuleto.py fileWithData.txt")
        sys.exit(1)

    start_time = time.time()
    numbers = read_numbers(sys.argv[1])

    if not numbers:
        print("No valid numbers found.")
        sys.exit(1)

    mean_value = mean(numbers)
    median_value = median(numbers)
    mode_value = mode(numbers)
    variance_value = variance(numbers, mean_value)
    std_dev_value = std_dev(variance_value)

    elapsed = time.time() - start_time

    stats = {
        "mean": mean_value,
        "median": median_value,
        "mode": mode_value,
        "variance": variance_value,
        "std_dev": std_dev_value,
    }

    output = build_output(stats, elapsed)

    print(output)

    with open(RESULT_FILENAME, "w", encoding="utf-8") as file:
        file.write(output)


if __name__ == "__main__":
    main()
