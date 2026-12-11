#!/usr/bin/python3
"""Display the body of the URL given as argument, or its HTTP error code.

The script sends the request with requests. When the status code is 400
or more it prints Error code: followed by the status code; otherwise it
prints the body of the response.
"""
import sys

import requests


if __name__ == "__main__":
    response = requests.get(sys.argv[1])
    if response.status_code >= 400:
        print("Error code: {}".format(response.status_code))
    else:
        print(response.text)
