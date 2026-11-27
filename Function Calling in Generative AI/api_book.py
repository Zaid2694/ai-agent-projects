import requests

url="https://openlibrary.org/search.json?title=python&limit=3"


response=requests.get(
    url,
    params={
        "q":"python programming",
        "limit":3
    },
    timeout=30
)

response.raise_for_status()

data=response.json()

for book in data["docs"]:
    print("Title: ",book.get("title"))
    print("Author: ", book.get("author_name"))
    print("----")