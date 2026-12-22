import socket
import time

def check_port(host, port):
    sock = socket.socket()
    sock.settimeout(1)
    result = sock.connect_ex((host, port))
    sock.close()
    return result == 0

for host in ["localhost", "example.com", "this-host-does-not-exist.invalid"]:
    try:
        ip = socket.gethostbyname(host)
        print(host, "->", ip)
    except socket.gaierror:
        print(host, "-> could not resolve")

port_names = {22: "SSH", 80: "HTTP", 443: "HTTPS", 3389: "RDP"}

start = time.time()
for port in [22, 80, 443, 3389, 9999]:
    name = port_names.get(port, "unknown")
    print(port, name, "open" if check_port("127.0.0.1", port) else "closed")
print("Took", round(time.time() - start, 2), "seconds")