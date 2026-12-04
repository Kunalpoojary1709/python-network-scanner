
import socket
import platform
from datetime import datetime

def get_network_info():
    hostname = socket.gethostname()

    try:
        local_ip = socket.gethostbyname(hostname)
    except socket.gaierror:
        local_ip = "Unable to detect"

    print("\n===== NETWORK INFORMATION =====")
    print("Device Name :", hostname)
    print("Local IP    :", local_ip)
    print("Operating System :", platform.system())
    print("Machine     :", platform.machine())


def scan_ports(target):
    ports = {
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        443: "HTTPS",
        3306: "MySQL",
        3389: "RDP"
    }

    print("\n===== PORT SCAN RESULTS =====")
    print("Target:", target)
    print("Scan started:", datetime.now())

    for port, service in ports.items():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        try:
            result = sock.connect_ex((target, port))

            if result == 0:
                print(f"[OPEN]   Port {port} - {service}")
            else:
                print(f"[CLOSED/FILTERED] Port {port} - {service}")

        except socket.error:
            print(f"[ERROR] Port {port}")

        finally:
            sock.close()


print("================================")
print("   BASIC NETWORK SCANNER")
print("================================")

get_network_info()

target = input("\nEnter target IP (use 127.0.0.1): ")

if target == "127.0.0.1":
    scan_ports(target)
else:
    print("For this beginner exercise, only localhost is allowed.")

print("\n===== SCAN COMPLETED =====")
