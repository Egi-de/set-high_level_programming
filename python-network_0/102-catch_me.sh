#!/bin/bash
# Sends a PUT request with user_id=98 and the Origin header School to 0.0.0.0:5000/catch_me so the body says You got me!
curl -s -L -X PUT -H "Origin: School" -d "user_id=98" 0.0.0.0:5000/catch_me
