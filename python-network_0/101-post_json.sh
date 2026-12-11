#!/bin/bash
# Sends a JSON POST request with the contents of the file given as second argument to the URL given as first argument
curl -s -X POST -H "Content-Type: application/json" -d @"$2" "$1"
