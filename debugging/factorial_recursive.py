#!/usr/bin/python3
import sys

def factorial(n):
	"""
	Function Description:
		Calculates the factorial of a given number using recursion.

	Parameters:
		n (int): The number to calculate the factorial for.

	Returns:
		int: The factorial of the given number.
	"""
	if n == 0:
		return 1
	else:
		return n * factorial(n-1)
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