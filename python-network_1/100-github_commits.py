#!/usr/bin/python3
"""List the 10 most recent commits of a GitHub repository.

The first argument is the repository name and the second is the owner
name. Using the GitHub API, the script prints each commit, from the
most recent to the oldest, as <sha>: <author name>.
"""
import sys

import requests


if __name__ == "__main__":
    url = "https://api.github.com/repos/{}/{}/commits".format(
        sys.argv[2], sys.argv[1])
    response = requests.get(url, params={"per_page": 10})
    commits = response.json()
    if isinstance(commits, list):
        for commit in commits[:10]:
            author = commit.get("commit", {}).get("author", {})
            print("{}: {}".format(commit.get("sha"), author.get("name")))
