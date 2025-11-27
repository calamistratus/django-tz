# Overview
This is a django project that supports a single function of fetching the rub to usd rate vie /get-current-usd/

## Setup
Create an .env file with data as in .env.example, but with your own passwords

## Structure 
User must wait 10 seconds between calls, this was accomplished via uuid and redis recording the last time user asked for something

## Possible improvements
* That was not in the task, but it would be easy to implement custom currency methods
* The user can delete a cookie to skip waiting, it would be neat to implement bot-check or registration via postgres

