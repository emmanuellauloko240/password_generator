# Password Generator

A command-line Python application that generates random passwords using letters, numbers, and special characters.

## Features

- Generates passwords of different lengths.
- Includes lowercase and uppercase letters.
- Includes numbers and special characters.
- Uses Python's `secrets` module for secure random generation.
- Ensures every password contains at least one character from each of the four character groups.
- Validates user input.
- Allows users to generate multiple passwords in one session.

## Requirements

- Python 3

## How to Run

1. Clone this repository:

```bash
git clone https://github.com/emmanuellauloko240/password-generator.git
```

2. Navigate into the project folder:

```bash
cd password-generator
```

3. Run the program:

```bash
python3 password_generator.py
```

## What I Learned

Building this project helped me understand:

- Python strings and lists.
- Loops (`for` and `while`).
- Functions and return values.
- Input validation using `try/except`.
- Using Python's `secrets` module.
- Organizing code into reusable functions.
- Using `.gitignore` to exclude sensitive files from Git tracking.

## Security Note

Generated passwords are displayed in the terminal and are not saved to a plain-text file.
