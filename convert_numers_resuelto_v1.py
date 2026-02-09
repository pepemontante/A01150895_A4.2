"""
convert_numers_resuelto.py

Reads integer numbers from a text file and converts each number to:
- Binary (base 2)
- Hexadecimal (base 16)

Prints results and writes them to a text file.
"""

import sys
import time

HEX_CHARS = "0123456789ABCDEF"
RESULT_FILENAME = "ConvertionResults.txt"


def read_numbers(filename):
    """
    Read a file and extract valid integers line by line.
    Invalid lines are ignored and reported.

    :param filename: Path to the input file
    :return: List of integers
    """
    numbers = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for raw_line in file:
                line = raw_line.strip()
                if not line:
                    continue
                try:
                    numbers.append(int(line))
                except ValueError:
                    print(f"Invalid data ignored: {line}")
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    return numbers


def to_binary(number):
    """
    Convert an integer to binary string using a basic algorithm.

    :param number: Integer to convert
    :return: Binary string
    """
    if number == 0:
        return "0"

    sign = "-" if number < 0 else ""
    n = abs(number)

    bits = ""
    while n > 0:
        bits = str(n % 2) + bits
        n //= 2

    return f"{sign}{bits}"


def to_hex(number):
    """
    Convert an integer to hexadecimal string (uppercase) using a basic algorithm.

    :param number: Integer to convert
    :return: Hexadecimal string
    """
    if number == 0:
        return "0"

    sign = "-" if number < 0 else ""
    n = abs(number)

    digits = ""
    while n > 0:
        digits = HEX_CHARS[n % 16] + digits
        n //= 16

    return f"{sign}{digits}"


def format_result_line(number):
    """
    Format one output line for a given number.

    :param number: Integer input
    :return: Formatted result string
    """
    return f"{number} -> Binary: {to_binary(number)}, Hex: {to_hex(number)}"


def build_output(lines, elapsed):
    """
    Build the final output text to print/write.

    :param lines: List of formatted lines
    :param elapsed: Execution time in seconds
    :return: Output string
    """
    lines.append(f"Execution Time: {elapsed:.6f} seconds")
    return "\n".join(lines) + "\n"


def main():
    """
    Program entry point: validates args, reads numbers, converts and writes output.
    """
    if len(sys.argv) < 2:
        print("Usage: python convert_numers_resuelto.py fileWithData.txt")
        sys.exit(1)

    start_time = time.time()

    numbers = read_numbers(sys.argv[1])
    result_lines = [format_result_line(n) for n in numbers]

    elapsed = time.time() - start_time
    output = build_output(result_lines, elapsed)

    print(output)

    with open(RESULT_FILENAME, "w", encoding="utf-8") as file:
        file.write(output)


if __name__ == "__main__":
    main()
