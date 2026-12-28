import socket
import ipaddress
import subprocess
import platform

def network_scanner():

    print("\n========== MANTIX NETWORK SCANNER ==========")

    network = input("Enter Network CIDR (e.g. 192.168.1.0/24): ")

    try:
        net = ipaddress.ip_network(network, strict=False)

    except ValueError:
        print("Invalid Network Address!")
        return

    if net.num_addresses > 256:
        print("Network too large. Maximum 256 addresses.")
        return

    print("\nScanning Authorized Network...\n")

    for ip in net.hosts():

        command = (
            ["ping", "-n", "1", "-w", "1000", str(ip)]
            if platform.system() == "Windows"
            else ["ping", "-c", "1", "-W", "1", str(ip)]
        )

        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        if result.returncode == 0:
            try:
                hostname = socket.gethostbyaddr(str(ip))[0]
            except socket.herror:
                hostname = "Unknown"

            print("[+] Active:", ip, "| Hostname:", hostname)

    print("\nNetwork Scan Completed!")
