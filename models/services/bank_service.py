from models.bankAccount import BankAccount
from models.transaction import Transaction

class BankService:
    def __init__(self):
        
        self.accounts = {}
        self.history = []

    def create_account(self, number, name, balance):
        new_acc = BankAccount(number, name, balance)
        self.accounts[number] = new_acc
        print(f"Hesab yaradildi: {name} ({number})")
        return new_acc

    def transfer(self, source_num, target_num, amount):
        
        if source_num in self.accounts and target_num in self.accounts:
            source_acc = self.accounts[source_num]
            target_acc = self.accounts[target_num]

            
            if source_acc.withdraw(amount):
                target_acc.deposit(amount)
                
                # Tarixceye elave edirik
                tx = Transaction(source_num, target_num, amount)
                self.history.append(tx)
                print("Kocurme ugurla tamamlandi!")
                return True
        else:
            print("Hesab nomrelerinden biri sehvdir!")
        return False