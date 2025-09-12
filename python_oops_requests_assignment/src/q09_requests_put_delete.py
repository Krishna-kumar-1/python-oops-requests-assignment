import requests

if __name__ == "__main__":
    # PUT request
    data = {"id": 1, "title": "updated", "body": "new body", "userId": 1}
    put_response = requests.put("https://jsonplaceholder.typicode.com/posts/1", json=data)
    print("PUT:", put_response.json())

    # DELETE request
    del_response = requests.delete("https://jsonplaceholder.typicode.com/posts/1")
    print("DELETE status:", del_response.status_code)
