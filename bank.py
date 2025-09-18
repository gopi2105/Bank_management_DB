class Account:
    def __init__(self, name, password, email):
        self.name = name
        self.password = password
        self.email = email
        self.balance = 0
        self.transiction = []

    def deposit(self,amount):
        if amount >0:
            self.balance += amount
            self.transiction.append(f"deposited {amount} is successfully")
            print(
                f"Amount deposited to your account {amount} and your balance is {self.balance}"
            )
        else:
            print("depost amount more than ₹ 1 ")

    def withdraw(self, amount):
        if amount <=0:
            print("enter the postive amount")
        elif amount > self.balance:
            print("balnce infficient")
        else:
            self.balance -= amount
            self.transiction.append(f"withdraw {amount} is successfully")
            print(
                f"Amount withdraw in your account {amount} and your balance is {self.balance}"
            )

    def transfer(self, receiver, amount):
        if amount <= 0:
            print("enter the postive amount")
        
        elif self.name==receiver.name:
            print("cant be transer to same account")
        elif amount > self.balance:
            print("balnce infficient")
        
        else:
            self.balance -= amount
            receiver.balance += amount
            self.transiction.append(
                f"transfer {amount} to {receiver.name} successfully"
            )
            receiver.transiction.append(
                f"transfer {amount} to {self.name} successfully"
            )
            print("transfer amount succefully")

    def view_transactions(self):
        if not self.transiction:
            print("no transaction yet")
        else:
            print("transaction history")
            for trans in self.transiction:
                print(trans)


class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, name, password, email):
        if name in self.accounts:
            print("already  exists")
        elif not name or not password or not email:
            print("All feild must required ")
        else:
            account = Account(name, password, email)
            self.accounts[name] = account
            print(f"Your account created successful")

    def login(self, name, password):
        account = self.accounts.get(name)

        if not account:
            print("Incorrect user name")
            return None
        if account.password != password:
            print("Incorrect  password")
            return None
        print(f"welcome back {name}")
        return account


def main_menu():
    bank = Bank()

    while True:
        print("welcome to the Dckap Bank")
        print("1.login")
        print("2.sign Up")
        print("3.Exit")

        option = input("enter the number: ")
        if option == "1":
            name = input("enter the user name: ")
            password = input("enter the password: ")
            user = bank.login(name, password)
            if user:
                account_menu(bank, user)

        elif option == "2":
            name = input("enter the user name ")
            password = input("enter the password ")
            email = input("enter the email ")

            bank.create_account(name, password, email)
        elif option == "3":
            print("you are exit in the bank")
            break

        else:
            print("invalid options enter only 1 to 3")


def account_menu(bank, user):
    while True:
        print(f"\nWelcome {user.name} to DCKAP Bank")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer Money")
        print("5. Transaction History")
        print("6. Logout")

        option = input("enter the option ")

        if option == "1":
            print(f"Your current balance is: {user.balance}")
        elif option == "2":
            try:
                amount = int(input("Enter amount to deposit: "))
                user.deposit(amount)
            except ValueError:
                print("Please enter a valid number.")
        elif option == "3":
            try:
                amount = int(input("Enter amount to withdraw: "))
                user.withdraw(amount)
            except ValueError:
                print("Please enter a valid number.")
        elif option == "4":
            receiver_name = input("Enter receiver username: ")
            receiver = bank.accounts.get(receiver_name)
            if not receiver:
                print("Receiver account does not exist.")
            else:
                try:
                    amount =int(input("Enter amount to transfer: "))
                    user.transfer(receiver, amount)
                except ValueError:
                    print("Please enter a valid number.")

        elif option == "5":
            user.view_transactions()

        elif option == "6":
            print("Logged out successfully.")
            break
        else:
            print("Invalid choice. Please try again.")


main_menu()
