# Python - Network #1

This project sends HTTP requests from Python, first with the standard
`urllib` package and then with `requests`: reading the body and headers
of a response, sending POST data, handling HTTP error codes, reading
JSON answers and calling the GitHub API with Basic Authentication.

## Tasks

| # | File | Library | Description |
|---|------|---------|-------------|
| 0 | `0-hbtn_status.py` | urllib | Fetches the intranet status page and describes the body |
| 1 | `1-hbtn_header.py` | urllib | Displays the `X-Request-Id` header of a response |
| 2 | `2-post_email.py` | urllib | Sends an email as a POST parameter and displays the body |
| 3 | `3-error_code.py` | urllib | Displays the body, or `Error code:` and the status on an HTTP error |
| 4 | `4-hbtn_status.py` | requests | Fetches the intranet status page and describes the body |
| 5 | `5-hbtn_header.py` | requests | Displays the `X-Request-Id` header of a response |
| 6 | `6-post_email.py` | requests | Sends an email as a POST parameter and displays the body |
| 7 | `7-error_code.py` | requests | Displays the body, or `Error code:` and the status when it is 400 or more |
| 8 | `8-json_api.py` | requests | Searches a user by letter and reads the JSON answer |
| 9 | `10-my_github.py` | requests | Displays your GitHub id using Basic Authentication with a token |
| 10 | `100-github_commits.py` | requests | Lists the 10 most recent commits of a repository |
