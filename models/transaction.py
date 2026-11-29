import datetime

class Transaction:
    def __init__(self, source, target, amount):
        self.source = source
        self.target = target
        self.amount = amount
        # Emeliyyatin bas verdiyi vaxt
        self.time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def show_info(self):
        print(f"[{self.time}] {self.source} -> {self.target}: {self.amount} AZN kocuruldu.")