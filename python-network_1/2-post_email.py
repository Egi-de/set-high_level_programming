#!/usr/bin/python3
"""Send an email address to a URL with a POST request using urllib.

The first argument is the URL and the second is the email, which is
sent in the email variable. The body of the response is printed after
being decoded as UTF-8.
"""
import sys
import urllib.parse
import urllib.request


if __name__ == "__main__":
    data = urllib.parse.urlencode({"email": sys.argv[2]}).encode("ascii")
    request = urllib.request.Request(sys.argv[1], data)
    with urllib.request.urlopen(request) as response:
        print(response.read().decode("utf-8"))
