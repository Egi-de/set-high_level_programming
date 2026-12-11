#!/usr/bin/python3
"""Display your GitHub id using the GitHub API and Basic Authentication.

The first argument is the GitHub username and the second is a personal
access token used as the password. The script prints the id from the
/user endpoint, or None when the credentials are wrong.
"""
import sys

import requests
from requests.auth import HTTPBasicAuth


if __name__ == "__main__":
    response = requests.get("https://api.github.com/user",
                            auth=HTTPBasicAuth(sys.argv[1], sys.argv[2]))
    print(response.json().get("id"))
