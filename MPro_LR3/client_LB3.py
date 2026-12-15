import requests

BASE_URL = "http://127.0.0.1:5000"

AUTH = ("Mariika", "BookStore2026!")

def get_items():
    response = requests.get(
        f"{BASE_URL}/items",
        auth=AUTH
    )

    print(response.status_code)
    print(response.json())


def get_item(item_id):
    response = requests.get(
        f"{BASE_URL}/items/{item_id}",
        auth=AUTH
    )

    print(response.status_code)
    print(response.json())


def add_item(item):
    response = requests.post(
        f"{BASE_URL}/items",
        json=item,
        auth=AUTH
    )

    print(response.status_code)
    print(response.json())


def update_item(item_id, item):
    response = requests.put(
        f"{BASE_URL}/items/{item_id}",
        json=item,
        auth=AUTH
    )

    print(response.status_code)
    print(response.json())


def delete_item(item_id):
    response = requests.delete(
        f"{BASE_URL}/items/{item_id}",
        auth=AUTH
    )

    print(response.status_code)
    print(response.json())

if __name__ == "__main__":
    get_items()

    # get_item(101)

    # add_item({
    #     "name": "1984",
    #     "description": "A dystopian novel about surveillance and totalitarianism.",
    #     "department": "Fiction",
    #     "author": "George Orwell",
    #     "price": 420,
    #     "isbn": "9780451524935"
    # })

    # update_item(107, {
    #     "name": "1984",
    #     "description": "A dystopian novel about surveillance and totalitarianism.",
    #     "department": "Fiction",
    #     "author": "George Orwell",
    #     "price": 450,
    #     "isbn": "9780451524935"
    # })

    # delete_item(107)