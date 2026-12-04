#!/usr/bin/python3
"""Read log lines from stdin and print metrics.

After every 10 lines, and on a keyboard interruption (CTRL + C), print
the total file size and the number of lines for each status code.
"""
import sys


def print_stats(size, status_codes):
    """Print the total file size and the count of each status code.

    Args:
        size (int): the total file size so far.
        status_codes (dict): status code mapped to its number of lines.
    """
    print("File size: {}".format(size))
    for code in sorted(status_codes):
        print("{}: {}".format(code, status_codes[code]))


if __name__ == "__main__":
    valid_codes = ["200", "301", "400", "401", "403", "404", "405", "500"]
    size = 0
    status_codes = {}
    count = 0

    try:
        for line in sys.stdin:
            if count == 10:
                print_stats(size, status_codes)
                count = 1
            else:
                count += 1

            parts = line.split()

            try:
                size += int(parts[-1])
            except (IndexError, ValueError):
                pass

            try:
                if parts[-2] in valid_codes:
                    code = parts[-2]
                    status_codes[code] = status_codes.get(code, 0) + 1
            except IndexError:
                pass

        print_stats(size, status_codes)

    except KeyboardInterrupt:
        print_stats(size, status_codes)
        raise
