class BankAccount:
    def __init__(self, account_number, owner_name, balance=0.0):
        self.account_number = account_number
        self.owner_name = owner_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{amount} AZN artirildi. Yeni balans: {self.balance} AZN")
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"{amount} AZN cixarildi. Qaliq balans: {self.balance} AZN")
            return True
        print("Balansda kifayet qeder pul yoxdur!")
        return False