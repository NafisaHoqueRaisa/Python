# Create a class
class BankAccount:
    # Constructor (init)
    def __init__(self, Owner, Balance):
        self.Owner = Owner
        self.Balance = Balance
#    Deposit method
    def deposit(self, amount):
        self.Balance += amount
        print(f"{amount} deposited. New Balance: {self.Balance}")
    # Withdraw method
    def withdraw(self, amount):
        if self.Balance >= amount:
            self.Balance -= amount
            print(f"{amount} withdrawn. New Balance: {self.Balance}")
        else:
            print("Insufficient Balance")


# Create object 
acc1 = BankAccount("Raisa", 500)
# Call methods
acc1.deposit(200)
acc1.withdraw(100)
