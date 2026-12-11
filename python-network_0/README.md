# Python - Network #0

This project uses Bash and curl to send HTTP requests and read the
responses: body size, body, status code, headers, allowed methods, POST
parameters and JSON. It also has one Python task that finds a peak in a
list of integers in O(log(n)) time.

## Tasks

| # | File | Description |
|---|------|-------------|
| 0 | `0-body_size.sh` | Displays the size of the response body in bytes |
| 1 | `1-body.sh` | Displays the body of a 200 response, following redirects |
| 2 | `2-delete.sh` | Sends a DELETE request and displays the body |
| 3 | `3-methods.sh` | Displays the HTTP methods the server accepts (Allow header) |
| 4 | `4-header.sh` | Sends the header `X-School-User-Id: 98` and displays the body |
| 5 | `5-post_params.sh` | Sends the POST variables `email` and `subject` and displays the body |
| 6 | `6-peak.py`, `6-peak.txt` | Finds a peak in a list of unsorted integers; complexity O(log(n)) |
| 7 | `101-post_json.sh` | Sends the contents of a JSON file as a POST request |
| 8 | `100-status_code.sh` | Displays only the status code, without pipes or redirection |
| 9 | `102-catch_me.sh` | Makes `0.0.0.0:5000/catch_me` answer `You got me!` |
