#!/usr/bin/python3
"""Fetch https://intranet.hbtn.io/status with urllib and describe the body.

The script prints the type of the raw body, the raw bytes and the body
decoded as UTF-8, each on its own line after a tab.
"""
import urllib.request


if __name__ == "__main__":
    with urllib.request.urlopen("https://intranet.hbtn.io/status") as response:
        body = response.read()
    print("Body response:")
    print("\t- type: {}".format(type(body)))
    print("\t- content: {}".format(body))
    print("\t- utf8 content: {}".format(body.decode("utf-8")))
