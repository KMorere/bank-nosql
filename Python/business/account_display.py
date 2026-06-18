import sys
from pymongo import MongoClient

try:
    client = MongoClient("mongodb://localhost:27017/")
    db = client["bank"]
    client.server_info()
except Exception as e:
    print(f"Error connecting to MongoDB : {e}")
    sys.exit(1)


def display_accounts():
    """Display all the accounts in the database"""
    print("\n--- Accounts list ---")
    accounts = list(db.accounts.find())

    if not accounts:
        print("No accounts found in the database.")
        return

    for a in accounts:
        print(f"\nAccounts : {a['number']} ({a['balance']})")

        print("-" * 40)


def create_account():
    """ASK FOR THE USER'S INFO AND CREATE THE ACCOUNT"""
    print("\n--- CLIENT ACCOUNT CREATION ---")
    number = input("Number : ")
    balance = input("Balance : ")
    client_id = input("Client id : ")

    new_data = {
		"numero": number,
		"solde": balance,
		"client_id": client_id
	}

    result = db.accounts.insert_one(new_data)
    print(f"\n[Success] Inserted a new account ! ID generated : {result.inserted_id}")


def search_account():
    """Search for a account using the account number."""
    print("\n--- Account search ---")
    number = input("Account number :")
    accounts = list(db.accounts.find({"numero": {"$regex": number, "$options": "i"}}))

    if not accounts:
        print("No accounts found in the database.")
        return

    for a in accounts:
        print(f"\nAccounts : {a['number']} ({a['balance']})")


def select_account():
    accounts = list(db.accounts.find())

    if not accounts:
        print("No clients found in the database.")
        return None

    for i, a in enumerate(accounts, 1):
        print(f"{i}. {a['numero']} ({a['solde']})")

    choice = input("Enter the list number : ")
    try:
        index = int(choice) - 1
        if 0 <= index < len(accounts):
            return accounts[index]["_id"]
        else:
            print("No accounts found.")
            return None
    except ValueError:
        print("unexpected argument, please retry.")
        return None


def update_account():
    """Update an account's data."""
    print("\n--- Client update ---")
    account_id = select_account()

    if not account_id:
        print("No accounts found.")
        return

    number = input("Number : ")
    balance = input("Balance : ")
    client_id = input("Client id : ")

    db.accounts.update_one(
        {"_id": account_id}, {"$set": {
        "numero": number, "solde": balance, "client_id": client_id
    }})

    print("Account updated.")


def delete_account():
    """Delete an account using an id."""
    print("\n--- Account search ---")
    account_id = select_account()

    if not account_id:
        print("No accounts found.")
        return

    db.accounts.delete_one({"_id": account_id})
    print("Account deleted.")



def account_menu():
    while True:
        print("\n========================================")
        print("          ACCOUNT MENU        ")
        print("========================================")
        print("1. Display all account")
        print("2. Create a new account")
        print("3. Search for a account")
        print("4. Update a account")
        print("5. Delete a account")
        print("0. Leave")

        choix = input("Your choice (0-5) : ")

        if choix == "1":
            display_accounts()
        elif choix == "2":
            create_account()
        elif choix == "3":
            search_account()
        elif choix == "4":
            update_account()
        elif choix == "5":
            delete_account()
        elif choix == "0":
            print("\nBuh bye !")
            break
        else:
            print("unexpected argument, please retry.")
