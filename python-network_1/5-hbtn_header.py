#!/usr/bin/python3
"""Display the X-Request-Id header sent back by the URL given as argument.

The script sends the request with requests and prints the value of the
X-Request-Id variable from the response header, or None if it is absent.
"""
import sys

import requests


if __name__ == "__main__":
    response = requests.get(sys.argv[1])
    print(response.headers.get("X-Request-Id"))
