import nmap


def nmap_scan(host: str, port_range: str = "1-1024") -> None:
    nm = nmap.PortScanner()
    try:
        print(f"Running Nmap service scan (-sV) on {host} (ports {port_range})...")
        nm.scan(host, port_range, arguments="-sV")
        for scanned_host in nm.all_hosts():
            print(f"Host: {scanned_host} ({nm[scanned_host].hostname()})")
            print(f"State: {nm[scanned_host].state()}")
            for proto in nm[scanned_host].all_protocols():
                print(f"Protocol: {proto}")
                lport = nm[scanned_host][proto].keys()
                for port in sorted(lport):
                    service = nm[scanned_host][proto][port]
                    print(
                        f"Port: {port}\tState: {service['state']}\t"
                        f"Service: {service.get('name', 'unknown')} {service.get('version', '')}"
                    )
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    nmap_scan("127.0.0.1", "1-1024")