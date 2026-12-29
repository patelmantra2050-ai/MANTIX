import socket
import re
from concurrent.futures import ThreadPoolExecutor, as_completed


def subdomain_finder():

    print("\n========== SUBDOMAIN FINDER ==========")

    domain = input("Enter domain (example.com): ").strip().lower()

    # Validate domain
    domain = domain.replace("https://", "").replace("http://", "")
    domain = domain.split("/")[0].split(":")[0]

    if not re.fullmatch(
        r"(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}",
        domain
    ):
        print("Invalid domain!")
        return

    # Common subdomain wordlist
    subdomains = [
        "www",
        "mail",
        "ftp",
        "admin",
        "blog",
        "dev",
        "test",
        "api",
        "portal",
        "shop",
        "webmail",
        "vpn",
        "remote",
        "staging",
        "support",
        "app",
        "cdn",
        "docs",
        "status",
        "m"
    ]

    print(f"\nScanning subdomains of: {domain}")
    print("Please wait...\n")

    found = []

    def check_subdomain(sub):
        hostname = f"{sub}.{domain}"

        try:
            addresses = socket.getaddrinfo(
                hostname, None, socket.AF_INET
            )

            ips = sorted(set(item[4][0] for item in addresses))

            if ips:
                return hostname, ips

        except socket.gaierror:
            return None

        return None

    with ThreadPoolExecutor(max_workers=10) as executor:

        tasks = [
            executor.submit(check_subdomain, sub)
            for sub in subdomains
        ]

        for task in as_completed(tasks):
            result = task.result()

            if result:
                hostname, ips = result
                found.append((hostname, ips))

                print(f"[FOUND] {hostname} - {', '.join(ips)}")

    print("\n========== SCAN RESULTS ==========")

    if found:
        print(f"Total active subdomains: {len(found)}")

        save = input("\nSave results to TXT file? (y/n): ").lower()

        if save == "y":
            filename = f"{domain}_subdomains.txt"

            with open(filename, "w") as file:
                for hostname, ips in sorted(found):
                    file.write(
                        f"{hostname} - {', '.join(ips)}\n"
                    )

            print(f"Results saved in: {filename}")

    else:
        print("No active subdomains found.")

    print("\nSubdomain scan completed!")
