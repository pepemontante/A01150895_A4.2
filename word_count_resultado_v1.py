"""
word_count_resultado.py

Counts distinct words and their frequency from a text file.
Generates a results file and prints execution time.
"""

import sys
import time
from typing import Dict, List


def read_words(filename: str) -> List[str]:
    """
    Read a text file and return all words split by whitespace.

    :param filename: Path to the input text file
    :return: List of words in the order they appear
    """
    words: List[str] = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                words.extend(line.strip().split())
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    return words


def count_words(words: List[str]) -> Dict[str, int]:
    """
    Count occurrences of each word.

    :param words: List of words
    :return: Dictionary with word frequencies
    """
    frequency: Dict[str, int] = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    return frequency


def build_output(freq: Dict[str, int], elapsed: float) -> str:
    """
    Build a printable/savable output string.

    :param freq: Word frequency dictionary
    :param elapsed: Elapsed execution time in seconds
    :return: Formatted output string
    """
    lines = [f"{word}: {count}" for word, count in sorted(freq.items())]
    lines.append(f"\nExecution Time: {elapsed:.6f} seconds\n")
    return "\n".join(lines)


def main() -> None:
    """
    Program entry point. Validates arguments, runs counting, prints and saves.
    """
    if len(sys.argv) < 2:
        print("Usage: python word_count_resultado.py fileWithData.txt")
        sys.exit(1)

    start_time = time.time()

    words = read_words(sys.argv[1])
    freq = count_words(words)

    elapsed = time.time() - start_time
    output = build_output(freq, elapsed)

    print(output)

    with open("WordCountResults.txt", "w", encoding="utf-8") as file:
        file.write(output)


if __name__ == "__main__":
    main()
