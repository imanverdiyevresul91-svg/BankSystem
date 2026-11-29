from services.bank_service import BankService

def main():
    print("--- Bank Sistemine Xos Geldiniz ---")
    
    
    bank = BankService()

    #
    acc1 = bank.create_account("12345", "Resul Imanverdiyev", 500.0)
    acc2 = bank.create_account("67890", "Ayxan Quluzade", 200.0)

    print("\n--- Pul Kocurme Emeliyyati ---")
    
    bank.transfer("12345", "67890", 100.0)

    print("\n--- Son Balanslar ---")
    print(f"Resulun balansi: {acc1.balance} AZN")
    print(f"Ayxanin balansi: {acc2.balance} AZN")

if __name__ == "__main__":
    main()