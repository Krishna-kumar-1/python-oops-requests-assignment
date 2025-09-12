def classify_status(code: int) -> str:
    if 100 <= code < 200:
        return "Informational"
    elif 200 <= code < 300:
        return "Success"
    elif 300 <= code < 400:
        return "Redirection"
    elif 400 <= code < 500:
        return "Client Error"
    elif 500 <= code < 600:
        return "Server Error"
    else:
        return "Unknown"


if __name__ == "__main__":
    for code in [200, 301, 404, 500]:
        print(code, "->", classify_status(code))
