from modules.hash_tool import hash_generator
from modules.password_analyzer import analyze_password
from modules.network_scanner import network_scanner
from modules.port_scanner import port_scanner
from modules.web_checker import check_headers
from modules.report_generator import generate_report
from modules.logger import setup_logger

def main():
    logger = setup_logger()

    while True:
        print("\n========== MANTIX ==========")
        print("1. Network Scanner")
        print("2. Port Scanner")
        print("3. Hash Generator")
        print("4. Password Analyzer")
        print("5. Web Security Checker")
        print("6. Report Generator")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            network_scanner()
        elif choice == "2":
            port_scanner()
        elif choice == "3":
            hash_generator()
        elif choice == "4":
            analyze_password()
        elif choice == "5":
            check_headers()
        elif choice == "6":
            generate_report()
        elif choice == "7":
            print("Thank you for using MANTIX!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
