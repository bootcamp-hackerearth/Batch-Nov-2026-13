
from bank_account import BankAccount
from exceptions import InsufficientFundsError, InvalidAmountError
from storage import load_data, save_data


def main() -> None:
    """Run the bank account CLI application."""
    data = load_data()

    name = input("Enter account holder name: ").strip()

    if not name:
        print("Name cannot be empty")
        return

    try:
        balance = float(data.get(name, 0.0))
        account = BankAccount(name, balance)
    except (ValueError, InvalidAmountError) as error:
        print("Error:", error)
        return

    while True:
        print("\n----- BANK MENU -----")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)
                print("Deposit successful")
            except (ValueError, InvalidAmountError) as error:
                print("Error:", error)

        elif choice == "2":
            try:
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)
                print("Withdrawal successful")
            except (ValueError, InsufficientFundsError, InvalidAmountError) as error:
                print("Error:", error)

        elif choice == "3":
            print("Current Balance:", account.balance)

        elif choice == "4":
            account.show_history()

        elif choice == "5":
            data[name] = account.balance
            save_data(data)
            print("Account data saved. Thank you!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
