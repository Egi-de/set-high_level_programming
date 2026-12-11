#!/usr/bin/python3
"""Send an email address to a URL with a POST request using requests.

The first argument is the URL and the second is the email, which is
sent in the email variable. The body of the response is printed.
"""
import sys

import requests


if __name__ == "__main__":
    response = requests.post(sys.argv[1], data={"email": sys.argv[2]})
    print(response.text)
