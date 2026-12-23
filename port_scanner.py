import socket
import time
from datetime import datetime

PORT_NAMES = {22: "SSH", 80: "HTTP", 443: "HTTPS", 3389: "RDP", 8000: "HTTP-alt"}

def check_port(host, port):
    sock = socket.socket()
    sock.settimeout(0.5)
    result = sock.connect_ex((host, port))
    sock.close()
    return result == 0

host = "127.0.0.1"
try:
    start_port = int(input("Start port: "))
    end_port = int(input("End port: "))
except ValueError:
    print("Ports must be whole numbers.")
    raise SystemExit

if start_port > end_port:
    print("Start port must be less than or equal to end port.")
    raise SystemExit

if start_port < 1 or end_port > 65535:
    print("Ports must be between 1 and 65535.")
    raise SystemExit

begin = time.time()
open_ports = []
for port in range(start_port, end_port +1):
    if check_port(host, port):
        open_ports.append(port)
        print(port, "open -", PORT_NAMES.get(port, "unknown"))

print(f"Scanned {end_port - start_port + 1} ports in {time.time() - begin:.2f}s")
print("Open:", open_ports if open_ports else "None")

with open("scan_results.txt", "a") as log:
    log.write(f"\nScan {datetime.now():%Y-%m-%d %H:%M:%S} "
              f"host={host} ports={start_port}-{end_port}\n")
    for port in open_ports:
        log.write(f"{port} open - {PORT_NAMES.get(port, 'unknown')}\n")
    log.write(f"Open: {open_ports if open_ports else 'none'} "
              f"({time.time() - begin:.2f}s)\n")

print("Results saved to scan_results.txt")