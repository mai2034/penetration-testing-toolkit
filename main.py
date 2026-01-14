from modules.port_scanner import port_scan
from modules.brute_forcer import login_bruteforce

def menu():
    print("\n==============================")
    print(" PENETRATION TESTING TOOLKIT ")
    print("==============================")
    print("1. Port Scanner")
    print("2. Brute Force Login (Demo)")
    print("3. Exit")

while True:
    menu()
    choice = input("\nEnter your choice: ")

    if choice == "1":
        target = input("Enter Target IP (example 127.0.0.1): ")
        start_port = int(input("Start Port: "))
        end_port = int(input("End Port: "))
        port_scan(target, start_port, end_port)

    elif choice == "2":
        url = input("Enter Login URL: ")
        username = input("Enter Username: ")
        passwords = ["admin", "password", "123456", "admin123"]
        login_bruteforce(url, username, passwords)

    elif choice == "3":
        print("Exiting Toolkit...")
        break

    else:
        print("Invalid choice")
