import socket

def port_scanner():

    print("\n========== MANTIX PORT SCANNER ==========")

    target = input("Enter Target IP: ")

    try:
        socket.inet_aton(target)
    except OSError:
        print("Invalid IP Address!")
        return

    print("\nScanning Authorized Target:", target)

    ports = [21, 22, 25, 53, 80, 110, 143, 443, 445, 3306, 8080]

    for port in ports:

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(1)

        result = sock.connect_ex((target, port))

        if result == 0:
            print(f"[+] Port {port} is OPEN")
        else:
            print(f"[-] Port {port} is CLOSED or FILTERED")

        sock.close()

    print("\nPort Scan Completed!")

if __name__ == "__main__":
    port_scanner()
