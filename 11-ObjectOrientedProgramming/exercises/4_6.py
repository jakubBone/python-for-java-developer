# A program that handles a bank account: deposits, withdrawals and displaying the balance.

class BankAccount:
    def __init__(self, number):
        self.number = number  # 26-digit account number, given as text
        self.__balance = 0    # __ makes the balance private: it is changed only through deposit() and withdraw()

    # returns the current balance (plain method, not a property)
    # Other solution: a property (@property) would allow account.balance instead of account.get_balance()
    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        # money can be withdrawn only up to the balance
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient funds on the account")

    def show_info(self):
        # format with two decimals and a comma as the decimal separator
        balance_text = f"{self.get_balance():.2f}".replace(".", ",")
        print(f"Bank Account No: {self.number}")
        print(f"Balance: PLN {balance_text}")

account = BankAccount("12 3456 5555 9090 1111 0000 7722")
account.show_info()
account.deposit(25.30)
account.show_info()
account.withdraw(31.70)   # too much: message is displayed, balance unchanged
account.show_info()
account.withdraw(14)
account.show_info()
