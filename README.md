# Calculator
A Python 3 calculator used from the Terminal, built step by step in SCCM4910.

## What it will do
Add, subtract, multiply and divide two numbers; display the result.

## How to run it
Run: `./run.sh`
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.

## Testing
Tests are run using pytest with `./check.sh`. Environment activation is needed by running `python3 -m venv .venv` then `source .venv/bin/activate`. THe expected result is that all 5 tests pass with exit code 0.
