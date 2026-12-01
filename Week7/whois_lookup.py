import socket
import requests


def get_domain_info(domain: str) -> None:
    try:
        ip = socket.gethostbyname(domain)
        print(f"Domain:       {domain}")
        print(f"IP Address:   {ip}")

        headers = {"User-Agent": "Mozilla/5.0 (Security-Lab-Recon)"}
        response = requests.get(f"https://ipapi.co/{ip}/json/", headers=headers, timeout=10)

        if response.status_code == 200:
            data = response.json()
            print(f"Organization: {data.get('org', 'Unknown')}")
            print(f"City:         {data.get('city', 'Unknown')}")
            print(f"Country:      {data.get('country_name', 'Unknown')}")
        else:
            fallback = requests.get(f"http://ip-api.com/json/{ip}", timeout=10)
            if fallback.status_code == 200:
                data = fallback.json()
                print(f"Organization: {data.get('org', 'Unknown')}")
                print(f"City:         {data.get('city', 'Unknown')}")
                print(f"Country:      {data.get('country', 'Unknown')}")
            else:
                print(f"Could not fetch WHOIS/IP metadata (HTTP {response.status_code}).")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    get_domain_info("python.com")