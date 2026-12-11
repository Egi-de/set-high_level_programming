#!/usr/bin/python3
"""Fetch https://alx-intranet.hbtn.io/status with requests and describe it.

The script prints the type of the body text and the body itself, each on
its own line after a tab.
"""
import requests


if __name__ == "__main__":
    response = requests.get("https://alx-intranet.hbtn.io/status")
    print("Body response:")
    print("\t- type: {}".format(type(response.text)))
    print("\t- content: {}".format(response.text))
