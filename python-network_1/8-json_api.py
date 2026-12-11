#!/usr/bin/python3
"""Search a user by letter on http://0.0.0.0:5000/search_user.

The letter given as argument is sent with a POST request in the
variable q, which is empty when no argument is given. A user found in
the JSON answer is printed as [<id>] <name>. An empty JSON answer prints
No result, and an answer that is not JSON prints Not a valid JSON.
"""
import sys

import requests


if __name__ == "__main__":
    letter = sys.argv[1] if len(sys.argv) > 1 else ""
    response = requests.post("http://0.0.0.0:5000/search_user",
                             data={"q": letter})
    try:
        user = response.json()
    except ValueError:
        print("Not a valid JSON")
    else:
        if user:
            print("[{}] {}".format(user.get("id"), user.get("name")))
        else:
            print("No result")
