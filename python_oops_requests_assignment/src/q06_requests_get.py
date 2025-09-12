import requests

if __name__ == "__main__":
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    print(response.json())
