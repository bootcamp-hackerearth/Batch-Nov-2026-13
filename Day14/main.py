from bank_account import BankAccount
from exceptions import InsufficientFundsError, InvalidAmountError
from storage import save_data, load_data


def main() -> None:
    data = load_data()

    name = input("Enter account holder name: ")

    try:
        initial_balance = float(input("Enter initial balance: "))

        account = BankAccount(name, initial_balance)

        while True:
            print("\n1. Deposit")
            print("2. Withdraw")
            print("3. View Balance")
            print("4. Exit")

            choice = input("Enter choice: ")

            try:
                if choice == "1":
                    amount = float(input("Enter deposit amount: "))
                    account.deposit(amount)

                elif choice == "2":
                    amount = float(input("Enter withdrawal amount: "))
                    account.withdraw(amount)

                elif choice == "3":
                    account.display_balance()

                elif choice == "4":
                    data[name] = {
                        "balance": account.balance
                    }

                    save_data(data)
                    print("Data saved successfully!")
                    break

                else:
                    print("Invalid choice!")

            except (InvalidAmountError, InsufficientFundsError) as error:
                print("Error:", error)

            except ValueError:
                print("Please enter a valid number!")

    except (ValueError, InvalidAmountError) as error:
        print("Error:", error)


if __name__ == "__main__":
    main()