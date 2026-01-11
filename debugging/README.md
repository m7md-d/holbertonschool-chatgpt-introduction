# Debugging Practice Project

This project contains multiple small programs used to practice identifying, understanding, and fixing common bugs in different programming contexts using Python and HTML/JavaScript.

Each file focuses on a specific type of error such as logic bugs, infinite loops, input validation issues, missing edge cases, or runtime crashes.

---

## Files Overview

### `factorial.py`
Calculates the factorial of a number passed as a command-line argument.

**Key focus:**
- Fixing an infinite loop caused by a missing decrement.
- Proper use of command-line arguments.

---

### `factorial_recursive.py`
Computes factorial using a recursive function.

**Key focus:**
- Adding proper documentation (docstrings).
- Handling missing command-line arguments gracefully.
- Understanding recursion and base cases.

---

### `print_arguments.py`
Prints command-line arguments passed to the script.

**Key focus:**
- Skipping the script name (`argv[0]`).
- Correct iteration over command-line arguments.

---

### `change_background.html`
A simple web page that changes the background color when a button is clicked.

**Key focus:**
- Fixing a mismatched HTML element ID that prevented the button click event from working.

---

### `checkbook.py`
A simple command-line checkbook application.

**Key focus:**
- Preventing crashes from invalid (non-numeric) input.
- Basic error handling with user input.
- Program flow control.

---

### `mines.py`
A terminal-based Minesweeper game.

**Key focus:**
- Adding a win condition.
- Validating user input and board boundaries.
- Improving game logic and flow.

---

### `tic.py`
A command-line Tic-Tac-Toe game.

**Key focus:**
- Validating user input.
- Correctly determining the winning player.
- Handling tie (draw) conditions.
- Preventing invalid moves.

---

## Purpose of the Project

The goal of this project is to:
- Practice debugging real code samples.
- Understand common programming mistakes.
- Improve error handling and defensive programming.
- Learn to read, analyze, and fix existing code instead of writing everything from scratch.

---

## Requirements

- Python 3.x
- A terminal or command-line interface
- A web browser (for `change_background.html`)

---

## Usage

Run Python scripts using:
```bash
./filename.py
```
or
```bash
python3 filename.py
```
