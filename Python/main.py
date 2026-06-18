from business.client_display import client_menu
from business.account_display import account_menu


def main():
    while True:
        print("\n========================================")
        print("          BANK APPLICATION MENU        ")
        print("========================================")
        print("1. Client menu")
        print("1. Account menu")
        print("0. Leave")

        choix = input("Your choice (number) : ")

        if choix == "1":
            client_menu()
        elif choix == "2":
            account_menu()
        elif choix == "0":
            print("\nBuh bye !")
            break
        else:
            print("unexpected argument, please retry.")


if __name__ == "__main__":
    main()