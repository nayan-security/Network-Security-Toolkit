
import socket
import threading

# Take target IP input
target = input("Enter target IP: ")

print(f"\n[+] Scanning target: {target}")
print("-" * 50)

# Known vulnerable ports and their risks
vulnerabilities = {
    21: "FTP - ⚠️ Unsecure (Use SFTP)",
    23: "Telnet - 🚨 HIGH RISK (Unencrypted)",
    80: "HTTP - ⚠️ Not secure",
    135: "RPC - ⚠️ Internal service exposure",
    139: "NetBIOS - ⚠️ Legacy service",
    445: "SMB - 🚨 HIGH RISK (Used in major attacks)"
}

# Function to scan a single port
def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(0.5)

    result = s.connect_ex((target, port))
    
    if result == 0:
        if port in vulnerabilities:
            print(f"[OPEN] Port {port} → {vulnerabilities[port]}")
        else:
            print(f"[OPEN] Port {port} → No major risk detected")
    
    s.close()

# Create threads
threads = []

for port in range(20, 1025):
    t = threading.Thread(target=scan_port, args=(port,))
    threads.append(t)
    t.start()

# Wait for all threads to finish
for t in threads:
    t.join()

print("\n[+] Scan Complete")
