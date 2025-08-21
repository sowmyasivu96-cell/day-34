import datetime

# ------------------ Transaction ------------------
class Transaction:
    def __init__(self, trans_type, amount, source, target=None):
        self.trans_type = trans_type
        self.amount = amount
        self.source = source
        self.target = target
        self.date = datetime.datetime.now()

    def __str__(self):
        if self.target:
            return f"[{self.date}] {self.trans_type}: {self.amount} from {self.source} to {self.target}"
        else:
            return f"[{self.date}] {self.trans_type}: {self.amount} in {self.source}"

# ------------------ Base Account ------------------
class Account:
    def __init__(self, acc_number, holder_name, balance=0):
        self.acc_number = acc_number
        self.holder_name = holder_name
        self.__balance = balance  # private
        self.transactions = []

    def deposit(self, amount):
        self.__balance += amount
        self.transactions.append(Transaction("Deposit", amount, self.acc_number))
        return f"Deposited {amount}. New Balance: {self.__balance}"

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            self.transactions.append(Transaction("Withdraw", amount, self.acc_number))
            return f"Withdrew {amount}. New Balance: {self.__balance}"
        else:
            return "Insufficient funds!"

    def transfer(self, target_account, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            target_account._Account__balance += amount  # access private via name mangling
            self.transactions.append(Transaction("Transfer", amount, self.acc_number, target_account.acc_number))
            target_account.transactions.append(Transaction("Received", amount, self.acc_number, target_account.acc_number))
            return f"Transferred {amount} to {target_account.acc_number}"
        else:
            return "Insufficient funds for transfer!"

    def get_balance(self):  # secure accessor
        return self.__balance

    def __str__(self):
        return f"Account[{self.acc_number}] - Holder: {self.holder_name}, Balance: {self.__balance}"

# ------------------ Savings Account ------------------
class SavingsAccount(Account):
    def __init__(self, acc_number, holder_name, balance=0, withdraw_limit=2000):
        super().__init__(acc_number, holder_name, balance)
        self.withdraw_limit = withdraw_limit

    # Override withdraw
    def withdraw(self, amount):
        if amount > self.withdraw_limit:
            return f"Withdrawal limit exceeded! Max allowed: {self.withdraw_limit}"
        return super().withdraw(amount)

# ------------------ Current Account ------------------
class CurrentAccount(Account):
    def __init__(self, acc_number, holder_name, balance=0, overdraft_limit=1000):
        super().__init__(acc_number, holder_name, balance)
        self.overdraft_limit = overdraft_limit

    # Override withdraw
    def withdraw(self, amount):
        if amount <= self.get_balance() + self.overdraft_limit:
            # Allow overdraft
            self._Account__balance -= amount
            self.transactions.append(Transaction("Withdraw", amount, self.acc_number))
            return f"Withdrew {amount}. New Balance: {self.get_balance()}"
        else:
            return "Overdraft limit exceeded!"
if __name__ == "__main__":
    # Create accounts
    acc1 = SavingsAccount("S1001", "Alice", 5000, withdraw_limit=2000)
    acc2 = CurrentAccount("C2001", "Bob", 3000, overdraft_limit=1500)

    print(acc1.deposit(1000))
    print(acc1.withdraw(2500))  # exceeds limit
    print(acc1.withdraw(1500))  # allowed

    print(acc2.withdraw(4000))  # overdraft allowed
    print(acc2.withdraw(2000))  # exceeds overdraft

    print(acc1.transfer(acc2, 2000))

    # Show balances
    print("\nBalances:")
    print(acc1)
    print(acc2)

    # Show transactions
    print("\nTransaction History for Alice:")
    for t in acc1.transactions:
        print(t)

    print("\nTransaction History for Bob:")
    for t in acc2.transactions:
        print(t)
