import requests


def black_box_recon(url: str) -> None:
    try:
        response = requests.head(url, allow_redirects=True, timeout=10)
        print(f"Black Box Findings for {url} (HTTP {response.status_code}):")
        print(f"Server:       {response.headers.get('Server', 'Unknown')}")
        print(f"Content-Type: {response.headers.get('Content-Type', 'Unknown')}")
        print(f"X-Powered-By: {response.headers.get('X-Powered-By', 'Hidden/Not Disclosed')}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    black_box_recon("http://python.com")