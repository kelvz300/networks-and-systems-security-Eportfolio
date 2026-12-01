import socket


def scan_ports(host: str, ports: list[int]) -> list[int]:
    open_ports = []
    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        if result == 0:
            open_ports.append(port)
        sock.close()
    return open_ports


if __name__ == "__main__":
    target_host = "127.0.0.1"
    common_ports = [22, 80, 443, 5000, 8000, 8080]
    print(f"Scanning {target_host} on ports {common_ports}...")
    found = scan_ports(target_host, common_ports)
    print(f"Open ports on {target_host}: {found}")
    