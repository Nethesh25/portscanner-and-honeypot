import socket
import time

def scan_ports(target, ports):
    print("=" * 50)
    print(f"Starting Port Scan on {target}")
    print("=" * 50)

    start_time = time.time()

    for port in ports:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)

            result = s.connect_ex((target, port))
            if result == 0:
                print(f"[OPEN]    Port {port}")
            else:
                print(f"[CLOSED]  Port {port}")

            s.close()

        except socket.error:
            print(f"[ERROR] Could not scan port {port}")

    end_time = time.time()
    print("=" * 50)
    print(f"Scan completed in {round(end_time - start_time, 2)} seconds")
    print("=" * 50)


if __name__ == "__main__":
    target = input("Enter target IP or domain: ")

    try:
        target_ip = socket.gethostbyname(target)
        print(f"Resolved Target: {target_ip}")
    except socket.gaierror:
        print("Invalid hostname or IP address")
        exit()

    common_ports = [21, 22, 23, 25, 53, 80, 110, 443]
    scan_ports(target_ip, common_ports)
