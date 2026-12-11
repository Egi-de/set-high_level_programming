#!/usr/bin/python3
"""Display the X-Request-Id header sent back by the URL given as argument.

The script sends a request with urllib and prints the value of the
X-Request-Id variable found in the header of the response.
"""
import sys
import urllib.request


if __name__ == "__main__":
    with urllib.request.urlopen(sys.argv[1]) as response:
        print(response.headers.get("X-Request-Id"))
