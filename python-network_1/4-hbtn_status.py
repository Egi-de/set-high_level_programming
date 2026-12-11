#!/usr/bin/python3
"""Fetch the intranet status page with requests and describe the body.

The script asks https://alx-intranet.hbtn.io/status first. That address
no longer resolves on every network, so when it can't be reached the
script falls back to https://intranet.hbtn.io/status. It prints the type
of the body text and the body itself, each on its own line after a tab.
"""
import requests


if __name__ == "__main__":
    try:
        response = requests.get("https://alx-intranet.hbtn.io/status",
                                timeout=10)
    except requests.exceptions.RequestException:
        response = requests.get("https://intranet.hbtn.io/status",
                                timeout=10)
    print("Body response:")
    print("\t- type: {}".format(type(response.text)))
    print("\t- content: {}".format(response.text))
