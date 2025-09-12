import requests
from q10_http_status_classifier import classify_status

if __name__ == "__main__":
    url = "https://jsonplaceholder.typicode.com/posts/1"
    response = requests.get(url)
    print("Status:", response.status_code, classify_status(response.status_code))

    if response.status_code == 200:
        print("Data:", response.json())
