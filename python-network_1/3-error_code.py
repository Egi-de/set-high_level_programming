#!/usr/bin/python3
"""Display the body of the URL given as argument, or its HTTP error code.

The script uses urllib to send the request and prints the body decoded
as UTF-8. When the server answers with an HTTP error, it catches
urllib.error.HTTPError and prints Error code: followed by the status.
"""
import sys
import urllib.error
import urllib.request


if __name__ == "__main__":
    try:
        with urllib.request.urlopen(sys.argv[1]) as response:
            print(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        print("Error code: {}".format(error.code))
