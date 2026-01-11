#!/usr/bin/python3
import sys

def factorial(n):
    result = 1
    while n > 1:
        result *= n
        n-= 1
    return result

if __name__ == "__main__":
	try:
		# Check for command line arguments
		if len(sys.argv) < 2:
			raise ValueError("Missing argument. Usage: ./factorial_recursive.py <number>")

		number = int(sys.argv[1])
		f = factorial(number)
		print(f)
	# Handle value errors
	except ValueError as e:
		print(f"Error: {e}")