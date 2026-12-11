#!/bin/bash
# Displays all the HTTP methods the server accepts for the URL given as argument, read from the Allow header
curl -s -I -X OPTIONS "$1" | grep "^Allow:" | cut -d " " -f 2-
