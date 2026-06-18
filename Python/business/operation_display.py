import sys
from datetime import datetime

from pymongo import MongoClient

from business.account_display import select_account

try:
    client = MongoClient("mongodb://localhost:27017/")
    db = client["bank"]
    client.server_info()
except Exception as e:
    print(f"Error connecting to MongoDB : {e}")
    sys.exit(1)


def display_operations():
    """Display all the operations in the database"""
    print("\n--- Operations list ---")
    operations = list(db.operations.find())

    if not operations:
        print("No operations found in the database.")
        return

    for a in operations:
        print(f"\nOperations : {a['type']} - {a['numero_origine']} {a['numero_cible']} {a['montant']} {a['date']}")

        print("-" * 40)


def deposit():
    print("\n--- Deposit money ---")
    account_id = select_account()

    if account_id == 0:
        return

    try:
        amount = float(input("Amount to deposit"))
        if amount <= 0:
            print("Amount must be positive.")
            return
    except ValueError:
        print("unexpected argument, please retry.")
        return

    number = db.accounts.find_one({"_id": account_id})

    new_data = {
        "type": "DEPOT",
        "numero_origine": number,
        "numero_cible": number,
        "montant": amount,
        "date": datetime.now()
    }
    result = db.accounts.insert_one(new_data)
    db.accounts.update_one({"_id": account_id}, {"$inc": {"solde": amount}})

    print(f"\n[Success] New deposit made ! ID generated : {result.inserted_id}")


def withdraw():
    print("\n--- Withdraw money ---")
    account_id = select_account()

    if account_id == 0:
        return

    try:
        amount = float(input("Amount to withdraw"))
        if amount <= 0:
            print("Amount must be positive.")
            return
    except ValueError:
        print("unexpected argument, please retry.")
        return

    number = db.accounts.find_one({"_id": account_id})

    new_data = {
        "type": "RETRAIT",
        "numero_origine": number,
        "numero_cible": number,
        "montant": amount,
        "date": datetime.now()
    }
    result = db.accounts.insert_one(new_data)
    db.accounts.update_one({"_id": account_id}, {"$inc": {"solde": -amount}})

    print(f"\n[Success] New deposit made ! ID generated : {result.inserted_id}")


def transfer():
    print("\n--- Transfer money ---")
    account_id = select_account()
    target_id = select_account()

    if account_id == 0:
        return

    try:
        amount = float(input("Amount to withdraw"))
        if amount <= 0:
            print("Amount must be positive.")
            return
    except ValueError:
        print("unexpected argument, please retry.")
        return

    number = db.accounts.find_one({"_id": account_id})
    number2 = db.accounts.find_one({"_id": target_id})

    new_data = {
        "type": "RETRAIT",
        "numero_origine": number,
        "numero_cible": number2,
        "montant": amount,
        "date": datetime.now()
    }
    result = db.accounts.insert_one(new_data)
    db.accounts.update_one({"_id": account_id}, {"$inc": {"solde": -amount}})
    db.accounts.update_one({"_id": target_id}, {"$inc": {"solde": amount}})

    print(f"\n[Success] New deposit made ! ID generated : {result.inserted_id}")


def operation_menu():
    while True:
        print("\n========================================")
        print("          ACCOUNT MENU        ")
        print("========================================")
        print("1. Display all operations")
        print("2. Make a deposit")
        print("3. Make a withdrawal")
        print("3. Make a transfer")
        print("0. Leave")

        choix = input("Your choice (0-5) : ")

        if choix == "1":
            display_operations()
        elif choix == "2":
            deposit()
        elif choix == "3":
            withdraw()
        elif choix == "4":
            transfer()
        elif choix == "0":
            print("\nBuh bye !")
            break
        else:
            print("unexpected argument, please retry.")
