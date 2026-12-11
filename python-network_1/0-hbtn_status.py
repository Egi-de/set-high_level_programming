#!/usr/bin/python3
"""Fetch the intranet status page with urllib and describe the body.

The script asks https://alx-intranet.hbtn.io/status first. That address
no longer resolves on every network, so when it can't be reached the
script falls back to https://intranet.hbtn.io/status. It prints the type
of the raw body, the raw bytes and the body decoded as UTF-8, each on
its own line after a tab.
"""
import urllib.error
import urllib.request


def fetch(url):
    """Return the body of the page at url as bytes."""
    with urllib.request.urlopen(url, timeout=10) as response:
        return response.read()


if __name__ == "__main__":
    try:
        body = fetch("https://alx-intranet.hbtn.io/status")
    except urllib.error.URLError:
        body = fetch("https://intranet.hbtn.io/status")
    print("Body response:")
    print("\t- type: {}".format(type(body)))
    print("\t- content: {}".format(body))
    print("\t- utf8 content: {}".format(body.decode("utf-8")))
