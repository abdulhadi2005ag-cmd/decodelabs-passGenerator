# Random Password Generator

A simple Python command line tool that generates secure random passwords. Built as Project 3 of the DecodeLabs Python Programming Industrial Training Kit.

## What it does

Asks the user for a desired password length and generates a random password made up of letters, digits, and punctuation symbols.

## Features

* Input validation, only accepts positive whole numbers for length
* Uses Python's built in `string` module to build the character pool instead of typing characters manually
* Uses the `secrets` module instead of `random` for generating the password, since `secrets` is designed for security sensitive tasks like passwords and tokens
* Builds the password using a list and `join()` for clean and efficient string handling

## How it works

1. Take the desired password length as input from the user
2. Validate the input is a positive integer
3. Build a character pool from uppercase letters, lowercase letters, digits, and punctuation
4. Randomly select characters from that pool using `secrets.choice()`
5. Join the selected characters into the final password
6. Print the generated password

## Example

\```
Password Generator:
enter length of password: 17
your password is: -'msbT_:G+&EGR'&;
\```

## Requirements

Python 3.6 or later (the `secrets` module was introduced in 3.6)

## How to run

\```
python passwordGen.py
\```

## Notes

This project focuses on secure randomness and proper string handling rather than adding features like guaranteed character variety (for example forcing at least one digit or symbol). That could be a possible improvement for a future version.
