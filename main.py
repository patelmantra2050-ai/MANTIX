import os
import sys
from datetime import datetime

VERSION = "1.0"

def banner():
    print("=" * 55)
    print("                  MANTIX")
    print("        ADVANCED CYBER SECURITY TOOLKIT")
    print("=" * 55)
    print(f" Version : {VERSION}")
    print(f" Date    : {datetime.now().strftime('%d-%m-%Y')}")
    print("=" * 55)

def main_menu():
    while True:
        os.system("clear")
        banner()

        print("\n[1] Network Scanner")
        print("[2] Port Scanner")
        print("[3] Hash Generator")
        print("[4] Password Analyzer")
        print("[5] Web Security Checker")
        print("[6] Exit")

        choice = input("\nMANTIX > Select Option: ")

        if choice == "1":
            print("\nNetwork Scanner module is under development.")

        elif choice == "2":
            print("\nPort Scanner module is under development.")

        elif choice == "3":
            print("\nHash Generator module is under development.")

        elif choice == "4":
            print("\nPassword Analyzer module is under development.")

        elif choice == "5":
            print("\nWeb Security Checker module is under development.")

        elif choice == "6":
            print("\nThank you for using MANTIX!")
            sys.exit()

        else:
            print("\nInvalid option!")

        input("\nPress Enter to continue...")

if _name_ == "_main_":
    main_menu()
