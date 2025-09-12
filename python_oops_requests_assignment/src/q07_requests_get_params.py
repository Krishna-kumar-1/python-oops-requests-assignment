import requests

if __name__ == "__main__":
    payload = {"userId": 1}
    response = requests.get("https://jsonplaceholder.typicode.com/posts", params=payload)
    print(response.json())
