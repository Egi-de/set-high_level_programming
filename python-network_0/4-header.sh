#!/bin/bash
# Sends a GET request with the header X-School-User-Id set to 98 to the URL given as argument and displays the body
curl -s -H "X-School-User-Id: 98" "$1"
