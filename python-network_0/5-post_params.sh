#!/bin/bash
# Sends a POST request with the variables email and subject to the URL given as argument and displays the body
curl -s -X POST -d "email=test@gmail.com" -d "subject=I will always be here for PLD" "$1"
