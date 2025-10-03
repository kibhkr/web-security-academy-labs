# Authentication Lab - Username enumeration via different responses

## Summary
This lab is vulnerable to username enumeration and password brute-force attacks. It demonstrates username enumeration by sending the same password for many candidate usernames provided by the lab and observing differences in server responses (HTTP status codes, page content length or content).


## Walkthrough

Goal: Enumerate a valid username and brute-force this user's password and log in to their account.

Step 1: I extracted the usernames from the wordlist and saved it to a file 'usernames.txt'.

Step 2: I then wrote a simple python script that posts a username from the wordlist and used a fake password and took note of the differences in the server responses.

Here is the script that ran and what i inferred from it:

![Different response in length](screenshots/screenshotuser.png)

From the differences in length, username 'al' seemed to be a valid username.

Step 3: I then extracted the passwords from the wordlist given by the lab, saved it to a file 'passwords.txt' and then updated my pythonscript to post the valid username 'al' and tried each password from the wordlist. 

Here is what i observed in the server responses:

![Server responses](screenshots/screenshotpass.png)

From the differences in length, 'yankees' seemed to be a valid password for the username 'al'.

After obtaining both the username and password, i tried them on the login page and it was a success.

![Login page](screenshots/screenshotlogin.png)



