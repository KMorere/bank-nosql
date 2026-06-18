import sys
from pymongo import MongoClient

try:
    client = MongoClient("mongodb://localhost:27017/")
    db = client["bank"]
    client.server_info()
except Exception as e:
    print(f"Error connecting to MongoDB : {e}")
    sys.exit(1)


def display_clients():
    """Display all the clients in the database"""
    print("\n--- Clients list ---")
    clients = list(db.clients.find())

    if not clients:
        print("No clients found in the database.")
        return

    for c in clients:
        print(f"\nClients : {c['prenom']} {c['nom']} ({c['email']}, {c['telephone']})")

        print("-" * 40)


def create_client():
    """ASK FOR THE USER'S INFO AND CREATE THE ACCOUNT"""
    print("\n--- CLIENT ACCOUNT CREATION ---")
    lastname = input("Lastname : ")
    firstname = input("Firstname : ")
    email = input("Email : ")
    phone = input("Phone : ")

    new_data = {
		"nom": lastname,
		"prenom": firstname,
		"email": email,
		"telephone": phone
	}

    result = db.clients.insert_one(new_data)
    print(f"\n[Success] Inserted a new client ! ID generated : {result.inserted_id}")


def search_client():
    """Search for a client using their name with a regex."""
    print("\n--- Client search ---")
    client_name = input("Client's lastname :")
    clients = list(db.clients.find({"nom": {"$regex": client_name, "$options": "i"}}))

    if not clients:
        print("No clients found in the database.")
        return

    for c in clients:
        print(f"\nClients : {c['prenom']} {c['nom']} ({c['email']}, {c['telephone']})")


def select_client():
    clients = list(db.clients.find())

    if not clients:
        print("No clients found in the database.")
        return None

    for i, c in enumerate(clients, 1):
        print(f"{i}. {c['prenom']} {c['nom']}")

    choice = input("Enter client number : ")
    try:
        index = int(choice) - 1
        if 0 <= index < len(clients):
            return clients[index]["_id"]
        else:
            print("No clients found.")
            return None
    except ValueError:
        print("unexpected argument, please retry.")
        return None


def update_client():
    """Update a client's data."""
    print("\n--- Client update ---")
    client_id = select_client()

    if not client_id:
        print("No clients found.")
        return

    lastname = input("Lastname : ")
    firstname = input("Firstname : ")
    email = input("Email : ")
    phone = input("Phone : ")

    db.clients.update_one(
        {"_id": client_id}, {"$set": {
        "nom": lastname, "prenom": firstname, "email": email, "telephone": phone
    }})

    print("Client updated.")


def delete_client():
    """Delete a client using an id."""
    print("\n--- Client search ---")
    client_id = select_client()

    if not client_id:
        print("No clients found.")
        return

    db.clients.delete_one({"_id": client_id})
    print("Client deleted.")



def client_menu():
    while True:
        print("\n========================================")
        print("          CLIENT MENU        ")
        print("========================================")
        print("1. Display all clients")
        print("2. Create a new client")
        print("3. Search for a client")
        print("4. Update a client")
        print("5. Delete a client")
        print("0. Leave")

        choix = input("Your choice (0-5) : ")

        if choix == "1":
            display_clients()
        elif choix == "2":
            create_client()
        elif choix == "3":
            search_client()
        elif choix == "4":
            update_client()
        elif choix == "5":
            delete_client()
        elif choix == "0":
            print("\nBuh bye !")
            break
        else:
            print("unexpected argument, please retry.")
