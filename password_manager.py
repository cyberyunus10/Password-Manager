import os
import base64
import hashlib
from getpass import getpass
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from colorama import Fore, init

init(autoreset=True)

MASTER_FILE = "master.dat"
VAULT_FILE = "vault.dat"
ITERATIONS = 200_000


def banner():
    os.system("cls" if os.name == "nt" else "clear")
    print(Fore.CYAN + r"""
 ██████╗██╗   ██╗██████╗ ███████╗██████╗
██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗
██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝
██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗
╚██████╗   ██║   ██████╔╝███████╗██║  ██║
 ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝

      CyberYunus | Secure CLI Password Manager
""")




def derive_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS,
    )
    return kdf.derive(password.encode())


def master_create():
    print(Fore.YELLOW + "[*] Creating master password")

    pw1 = getpass("➜ Create master password: ")
    pw2 = getpass("➜ Enter again: ")

    if pw1 != pw2:
        print(Fore.RED + "[!] Passwords don't match")
        return False

    salt = os.urandom(16)
    key = derive_key(pw1, salt)

    with open(MASTER_FILE, "wb") as f:
        f.write(salt + key)

    print(Fore.GREEN + "[+] Master password created securely")
    return True


def master_verify_and_get():
    entered = getpass("➜ Master password: ")

    with open(MASTER_FILE, "rb") as f:
        data = f.read()

    salt = data[:16]
    stored_key = data[16:]

    try:
        derived = derive_key(entered, salt)
        if derived == stored_key:
            return entered, salt
    except Exception:
        pass

    return None, None




def generate_fernet_key(master_password: str, salt: bytes) -> Fernet:
    key = derive_key(master_password, salt)
    fernet_key = base64.urlsafe_b64encode(key)
    return Fernet(fernet_key)


def read_all_passwords(fernet):
    records = []
    if not os.path.exists(VAULT_FILE):
        return records

    with open(VAULT_FILE, "rb") as f:
        for line in f:
            records.append(fernet.decrypt(line.strip()).decode())
    return records


def write_all_passwords(records, fernet):
    with open(VAULT_FILE, "wb") as f:
        for r in records:
            f.write(fernet.encrypt(r.encode()) + b"\n")


def add_password(fernet):
    print(Fore.CYAN + "\n[+] Add New Password")
    platform = input("➜ Platform: ")
    user = input("➜ Username: ")
    password = getpass("➜ Password: ")

    data = f"{platform}|{user}|{password}"

    with open(VAULT_FILE, "ab") as f:
        f.write(fernet.encrypt(data.encode()) + b"\n")

    print(Fore.GREEN + "[+] Password saved\n")


def show_passwords(fernet):
    records = read_all_passwords(fernet)

    if not records:
        print(Fore.RED + "[!] No records found\n")
        return

    print(Fore.YELLOW + "\n[+] Stored Passwords:\n")
    for i, r in enumerate(records, 1):
        p, u, pw = r.split("|")
        print(Fore.CYAN + f"[{i}] " + Fore.WHITE + f"{p} | {u} | " + Fore.GREEN + pw)
    print()


def delete_password(fernet):
    records = read_all_passwords(fernet)

    if not records:
        print(Fore.RED + "[!] No records to delete\n")
        return

    show_passwords(fernet)
    choice = input(Fore.YELLOW + "➜ Enter number to delete: ")

    if not choice.isdigit():
        print(Fore.RED + "[!] Invalid input\n")
        return

    idx = int(choice) - 1
    if idx < 0 or idx >= len(records):
        print(Fore.RED + "[!] Invalid selection\n")
        return

    deleted = records.pop(idx)
    write_all_passwords(records, fernet)
    print(Fore.GREEN + f"[+] '{deleted.split('|')[0]}' deleted\n")


def menu():
    print(Fore.MAGENTA + """
[1] Add Password
[2] Show Passwords
[3] Delete Password
[4] Exit
""")


def main():
    banner()

    if not os.path.exists(MASTER_FILE):
        master_create()

    print(Fore.YELLOW + "[*] Authentication required")
    master, salt = master_verify_and_get()

    if master is None:
        print(Fore.RED + "[!] Incorrect master password")
        return

    fernet = generate_fernet_key(master, salt)

    while True:
        menu()
        choice = input(Fore.CYAN + "cy > ")

        if choice == "1":
            add_password(fernet)
        elif choice == "2":
            show_passwords(fernet)
        elif choice == "3":
            delete_password(fernet)
        elif choice == "4":
            print(Fore.GREEN + "[*] Exiting... Goodbye!")
            break
        else:
            print(Fore.RED + "[!] Invalid option\n")


if __name__ == "__main__":
    main()

