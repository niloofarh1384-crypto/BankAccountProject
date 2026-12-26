
class BankAccount:

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self._history = []
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):
        if not self.is_active:
            raise ValueError("Account is blocked")

        if value < 0:
            raise ValueError("Balance cannot be negative")

        self._balance = value

    def deposite(self, amount):
        self.deposit(amount)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.balance = self.balance + amount
        self._history.append(f"Deposit: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance = self.balance - amount
        self._history.append(f"Withdraw: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"Account {self.owner} | Balance: {self.balance} Toman"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance == other.balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    def __add__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = f"{self.owner} & {other.owner}"
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0


def main():

    print("========== BANK ACCOUNT PROJECT ==========")

    print("\n1. ACCOUNT CREATION")

    account = BankAccount("Ali", 5000)

    print(account)
    print("Account representation:", repr(account))

    print("\n2. DEPOSIT AND WITHDRAW")

    try:
        account.deposit(2000)
        print("Deposit successful")

        account.withdraw(1000)
        print("Withdrawal successful")

    except ValueError as error:
        print("Error:", error)

    print("Transaction history:", account.history)
    print("Number of transactions:", len(account))

    print("First transaction:", account[0])
    print("Second transaction:", account[1])

    print("\n3. HISTORY PROTECTION")

    external_history = account.history
    external_history.append("Fake Transaction")

    print("History after external modification:", account.history)

    print("\n4. BALANCE VALIDATION")

    try:
        account.balance = -500

    except ValueError as error:
        print("Expected error:", error)

    print("Current balance:", account.balance)

    print("\n5. INVALID DEPOSIT")

    try:
        account.deposit(-100)

    except ValueError as error:
        print("Expected error:", error)

    try:
        account.deposit(0)

    except ValueError as error:
        print("Expected error:", error)

    print("\n6. INVALID WITHDRAWAL")

    try:
        account.withdraw(-100)

    except ValueError as error:
        print("Expected error:", error)

    try:
        account.withdraw(100000)

    except ValueError as error:
        print("Expected error:", error)

    print("History after failed transactions:", account.history)

    print("\n7. SECOND ACCOUNT")

    acc2 = BankAccount("Reza", 3000)

    print(acc2)

    print("\n8. COMPARISON OPERATORS")

    print("Are balances equal?", account == acc2)
    print("Is first balance greater?", account > acc2)
    print("Is first balance smaller?", account < acc2)

    print("\n9. ADDITION OPERATOR")

    acc3 = account + acc2

    print("Combined account:", acc3)
    print("Combined balance:", acc3.balance)

    print("Original first account:", account)
    print("Original second account:", acc2)

    print("\n10. IN-PLACE ADDITION")

    account += 1000

    print("Balance after += 1000:", account.balance)
    print("History after +=:", account.history)

    print("\n11. DEPOSITE METHOD")

    account.deposite(500)

    print("Balance after deposite:", account.balance)

    print("\n12. CLOSE ACCOUNT")

    account.close_account()

    print("Account active status:", account.is_active)

    try:
        account.deposit(500)

    except ValueError as error:
        print("Expected error:", error)

    print("History after blocked deposit:", account.history)

    print("\n13. DIRECT BALANCE MODIFICATION")

    try:
        account.balance = 10000

    except ValueError as error:
        print("Expected error:", error)

    print("Current balance:", account.balance)

    print("\n14. FLOAT CONVERSION")

    print("Balance as float:", float(account))

    print("\n15. BOOLEAN EVALUATION")

    if account:
        print("Account is active and has balance")

    else:
        print("Account is inactive or has no balance")

    print("\n16. ACTIVE ACCOUNT TEST")

    active_account = BankAccount("Sara", 2000)

    if active_account:
        print("Sara's account is active and has balance")

    else:
        print("Sara's account is inactive or empty")

    print("\n17. ZERO BALANCE TEST")

    empty_account = BankAccount("Mina", 0)

    if empty_account:
        print("Mina's account is active and has balance")

    else:
        print("Mina's account is inactive or empty")

    print("\n18. INVALID INDEX TEST")

    try:
        print(account[10])

    except IndexError as error:
        print("Expected error:", error)

    print("\n========== ALL TESTS COMPLETED ==========")


if __name__ == "__main__":
    main()

## NILOUFAR ASGARI 
