#!/usr/bin/python3

class Checkbook:
	"""
	A simple checkbook class to manage deposits, withdrawals, and balance.

	Methods:
		deposit(amount): Add the specified amount to the balance.
		withdraw(amount): Subtract the specified amount from the balance if sufficient funds exist.
		get_balance(): Display the current balance.
	"""
	def __init__(self):
		self.balance = 0.0

	def deposit(self, amount):
		"""Deposit the specified amount into the checkbook."""
		self.balance += amount
		print("Deposited ${:.2f}".format(amount))
		print("Current Balance: ${:.2f}".format(self.balance))

	def withdraw(self, amount):
		"""Withdraw the specified amount if sufficient funds are available."""
		if amount > self.balance:
			print("Insufficient funds to complete the withdrawal.")
		else:
			self.balance -= amount
			print("Withdrew ${:.2f}".format(amount))
			print("Current Balance: ${:.2f}".format(self.balance))

	def get_balance(self):
		"""Display the current balance."""
		print("Current Balance: ${:.2f}".format(self.balance))


def main():
	"""
	Main function to run the interactive checkbook program.

	Accepts user commands: deposit, withdraw, balance, exit.
	Handles invalid inputs gracefully.
	"""
	cb = Checkbook()
	while True:
		action = input("What would you like to do? (deposit, withdraw, balance, exit): ").lower()
		if action == 'exit':
			break
		elif action == 'deposit':
			try:
				amount = float(input("Enter the amount to deposit: $"))
				cb.deposit(amount)
			except ValueError:
				print("Invalid input. Please enter a numeric value.")
		elif action == 'withdraw':
			try:
				amount = float(input("Enter the amount to withdraw: $"))
				cb.withdraw(amount)
			except ValueError:
				print("Invalid input. Please enter a numeric value.")
		elif action == 'balance':
			cb.get_balance()
		else:
			print("Invalid command. Please try again.")


if __name__ == "__main__":
	main()
