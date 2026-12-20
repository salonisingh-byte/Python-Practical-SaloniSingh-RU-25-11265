# Name: Saloni Singh
# Roll Number: XXXX
# Unit: 3
# Question Number: 3.1 - Multi-Account Banking Application


class BankAccount:
    # class variables (shared by all accounts)
    total_accounts = 0
    interest_rate = 4.0      # in percent per year

    def __init__(self, account_number, holder_name, initial_balance=0):
        self._account_number = account_number     # protected
        self.holder_name = holder_name
        self.__balance = initial_balance          # private
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append("Account opened with Rs. " + str(initial_balance))

    def get_balance(self):
        return self.__balance

    def get_account_number(self):
        return self._account_number

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.history.append("Deposited Rs. " + str(amount))
        print("Deposited Rs.", amount, "| New balance: Rs.", self.__balance)

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdraw amount must be positive.")
        elif amount > self.__balance:
            # overdraft protection
            print("Insufficient balance! Overdraft is not allowed.")
        else:
            self.__balance -= amount
            self.history.append("Withdrew Rs. " + str(amount))
            print("Withdrew Rs.", amount, "| New balance: Rs.", self.__balance)

    def transfer(self, other, amount):
        if amount <= 0:
            print("Transfer amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance for transfer!")
        else:
            self.__balance -= amount
            other.__balance += amount      # allowed because it is the same class
            self.history.append("Transferred Rs. " + str(amount) + " to " + other.get_account_number())
            other.history.append("Received Rs. " + str(amount) + " from " + self._account_number)
            print("Transferred Rs.", amount, "to account", other.get_account_number())

    def show_details(self):
        yearly_interest = self.__balance * BankAccount.interest_rate / 100
        print("Account No :", self._account_number)
        print("Holder     :", self.holder_name)
        print("Balance    : Rs.", self.__balance)
        print("Yearly interest at", BankAccount.interest_rate, "% : Rs.", yearly_interest)

    def show_history(self):
        print("Transaction history of", self._account_number)
        for t in self.history:
            print(" -", t)

    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = new_rate

    @staticmethod
    def is_valid_account_number(number):
        # valid account number = exactly 6 digits
        return number.isdigit() and len(number) == 6


accounts = {}    # account_number -> BankAccount object


def get_account(message):
    number = input(message)
    if number in accounts:
        return accounts[number]
    print("Account not found!")
    return None


while True:
    print("\n===== BANK MENU =====")
    print("1. Create account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Show account details")
    print("6. Show transaction history")
    print("7. Update interest rate")
    print("8. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        number = input("Enter 6 digit account number: ")
        if not BankAccount.is_valid_account_number(number):
            print("Invalid account number! It must be exactly 6 digits.")
        elif number in accounts:
            print("This account number already exists!")
        else:
            name = input("Enter holder name: ")
            amount = float(input("Enter opening balance: "))
            accounts[number] = BankAccount(number, name, amount)
            print("Account created! Total accounts:", BankAccount.total_accounts)

    elif choice == "2":
        acc = get_account("Enter account number: ")
        if acc:
            acc.deposit(float(input("Amount to deposit: ")))

    elif choice == "3":
        acc = get_account("Enter account number: ")
        if acc:
            acc.withdraw(float(input("Amount to withdraw: ")))

    elif choice == "4":
        sender = get_account("Enter sender account number: ")
        receiver = get_account("Enter receiver account number: ")
        if sender and receiver:
            sender.transfer(receiver, float(input("Amount to transfer: ")))

    elif choice == "5":
        acc = get_account("Enter account number: ")
        if acc:
            acc.show_details()

    elif choice == "6":
        acc = get_account("Enter account number: ")
        if acc:
            acc.show_history()

    elif choice == "7":
        rate = float(input("Enter new interest rate (%): "))
        BankAccount.update_interest_rate(rate)
        print("Interest rate updated to", BankAccount.interest_rate, "%")

    elif choice == "8":
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid choice!")
