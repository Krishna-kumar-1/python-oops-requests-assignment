# Python OOPs + Requests Assignment

A set of 12 Python exercises covering object-oriented programming fundamentals and HTTP programming with the `requests` library. The first half builds OOP concepts step by step; the second half works through real HTTP calls — from a first GET request to a small command-line HTTP client.

## Exercises

### Object-oriented programming (q01–q05)

| File | Topic |
| --- | --- |
| `q01_oop_book_basics.py` | Classes and objects — a `Book` class with attributes and methods |
| `q02_oop_encapsulation.py` | Encapsulation — private attributes with getters/setters |
| `q03_oop_inheritance.py` | Inheritance — extending a base class |
| `q04_oop_polymorphism.py` | Polymorphism — same interface, different behaviour |
| `q05_oop_all_in_one.py` | All four pillars combined in one program |

### HTTP with requests (q06–q12)

| File | Topic |
| --- | --- |
| `q06_requests_get.py` | Your first GET request |
| `q07_requests_get_params.py` | GET with query parameters |
| `q08_requests_post.py` | POST requests |
| `q09_requests_put_delete.py` | PUT and DELETE |
| `q10_http_status_classifier.py` | Classifying HTTP status codes (2xx/3xx/4xx/5xx) |
| `q11_requests_fetch_with_status.py` | Fetching with status-code handling |
| `q12_cli_http_client.py` | A mini CLI HTTP client: pass a URL, get the status and a response preview |

The HTTP exercises use [JSONPlaceholder](https://jsonplaceholder.typicode.com) as the test API.

## Project structure

```
python_oops_requests_assignment/
├── requirements.txt
├── src/          # the 12 exercise scripts (q01–q12)
└── tests/
    └── smoke_tests.py
```

## How to run

```bash
cd python_oops_requests_assignment
pip install -r requirements.txt

# Run any exercise directly, for example:
python src/q01_oop_book_basics.py

# The CLI client takes a URL argument:
python src/q12_cli_http_client.py https://jsonplaceholder.typicode.com/posts/1
```

## Tech used

- Python 3
- [requests](https://requests.readthedocs.io) (pinned in `requirements.txt`)
- JSONPlaceholder as the practice REST API

## Tests

`tests/smoke_tests.py` contains smoke checks for the exercises.
