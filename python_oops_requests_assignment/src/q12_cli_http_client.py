import requests
import sys

def fetch(url):
    try:
        r = requests.get(url)
        print(f"Status: {r.status_code}")
        print(r.text[:200])
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        fetch(sys.argv[1])
    else:
        print("Usage: python q12_cli_http_client.py <url>")
