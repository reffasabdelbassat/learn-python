Console Calculator

A small menu-driven calculator written in Python. It reads two numbers, applies the chosen operation and prints the result, then shows the menu again until the user chooses to exit.

Requirements
Python 3.6 or newer (no external packages)
How to run

From the folder that contains calculator.py:

bash
python3 calculator.py

On Windows you may need python calculator.py instead.

The program shows this menu:

1. Add
2. Subtract
3. Multiply
4. Divide
0. Exit

Type a number from the menu and press Enter. For options 1-4 the program then asks for two numbers and prints the result. The menu appears again after every operation. Choose 0 to quit.

Features
Four operations: addition, subtraction, multiplication and division.
The menu repeats after each operation until the user chooses 0.
0 prints Goodbye! and ends the program.
An unknown menu option (including empty input or text) prints Unknown option, please try again. and returns to the menu.
Division by zero prints Error: division by zero is not allowed. and returns to the menu.
Non-numeric input where a number is expected prints Invalid number, please try again. and returns to the menu.
Leading and trailing spaces in the menu choice are ignored.
Limitations
Numbers must be typed in Python's float format: a dot as the decimal separator (3.5, not 3,5). Anything else is rejected with Invalid number.
Values such as nan and inf are accepted, because Python's float() accepts them. Results involving them are not meaningful.
All results are floats, so integers print with .0 (for example 9.0), and floating-point rounding can appear (for example 0.1 + 0.2 prints 0.30000000000000004).
Only one operation at a time. There is no history, no memory and no chained calculations.
Closing the input stream (Ctrl+D on Linux/macOS, Ctrl+Z then Enter on Windows) ends the program with a Python error message instead of a goodbye.
Very large numbers may print in scientific notation (for example 1e+300).
Test examples

Each example shows the inputs typed in order and the expected output. The menu text is left out for brevity.

#	Case	Inputs (in order)	Expected output
1	Add	1, 7, 2, 0	9.0, then Goodbye!
2	Subtract	2, 7, 2, 0	5.0, then Goodbye!
3	Multiply	3, 7, 2, 0	14.0, then Goodbye!
4	Divide	4, 7, 2, 0	3.5, then Goodbye!
5	Division by zero	4, 10, 0, 0	Error: division by zero is not allowed., menu again, then Goodbye!
6	Unknown option	9, 0	Unknown option, please try again., menu again, then Goodbye!
7	Text instead of an option	abc, 0	Unknown option, please try again., then Goodbye!
8	Empty input	(just Enter), 0	Unknown option, please try again., then Goodbye!
9	Invalid number	1, x, 2, 0	Invalid number, please try again., menu again, then Goodbye!
10	Exit immediately	0	Goodbye!
11	Mixed session	1, 1, 1, 4, 1, 0, 9, 3, 3, 3, 0	2.0, division-by-zero error, unknown-option message, 9.0, then Goodbye!
Running a test from the command line

You can feed the inputs from a pipe instead of typing them. For example, case 5:

bash
printf '4\n10\n0\n0\n' | python3 calculator.py

The output should contain the words division by zero and end with Goodbye!.