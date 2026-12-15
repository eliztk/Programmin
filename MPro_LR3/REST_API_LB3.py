import json
from pathlib import Path

from flask import Flask, request
from flask_restful import Api, Resource

from auth_LB3 import verify_password


app = Flask(__name__)
api = Api(app)

ITEMS_FILE = Path(__file__).parent / "items_LB3.json"
USERS_FILE = Path(__file__).parent / "users_LB3.json"

def load_items():
    with open(ITEMS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_items(items):
    with open(ITEMS_FILE, "w", encoding="utf-8") as file:
        json.dump(items, file, ensure_ascii=False, indent=4)


def load_users():
    with open(USERS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def validate_item_data(data):
    required_fields = [
        "name",
        "description",
        "department",
        "author",
        "price",
        "isbn"
    ]

    if not isinstance(data, dict):
        return False

    for field in required_fields:
        if field not in data:
            return False

    for field in required_fields[:-2]:
        if not isinstance(data[field], str) or not data[field].strip():
            return False

    if not isinstance(data["isbn"], str) or not data["isbn"].strip():
        return False

    if (
        isinstance(data["price"], bool)
        or not isinstance(data["price"], (int, float))
        or data["price"] <= 0
    ):
        return False

    return True

def check_auth(username, password):
    users = load_users()

    for user in users:
        if user["username"] == username:
            return verify_password(
                password,
                user["salt"],
                user["password_hash"]
            )

    return False


def require_auth():
    auth = request.authorization

    if not auth or not check_auth(auth.username, auth.password):
        return False

    return True



class ItemList(Resource):

    def get(self):
        if not require_auth():
            return {"message": "Authentication required"}, 401

        items = load_items()

        department = request.args.get("department")

        if department:
            items = [
                item for item in items
                if item["department"].lower() == department.lower()
            ]

        return items, 200

    def post(self):
        if not require_auth():
            return {"message": "Authentication required"}, 401

        new_item = request.get_json()

        if not validate_item_data(new_item):
            return {"message": "Invalid book data"}, 400

        items = load_items()

        new_item["id"] = max(
            (item["id"] for item in items),
            default=0
        ) + 1

        items.append(new_item)
        save_items(items)

        return new_item, 201


class Item(Resource):

    def get(self, item_id):
        if not require_auth():
            return {"message": "Authentication required"}, 401

        items = load_items()

        for item in items:
            if item["id"] == item_id:
                return item, 200

        return {"message": "Item not found"}, 404

    def put(self, item_id):
        if not require_auth():
            return {"message": "Authentication required"}, 401

        items = load_items()

        for item in items:
            if item["id"] == item_id:
                updated_data = request.get_json()

                if not validate_item_data(updated_data):
                    return {"message": "Invalid book data"}, 400

                updated_data["id"] = item_id
                item.update(updated_data)

                save_items(items)

                return item, 200

        return {"message": "Item not found"}, 404

    def delete(self, item_id):
        if not require_auth():
            return {"message": "Authentication required"}, 401

        items = load_items()

        for item in items:
            if item["id"] == item_id:
                items.remove(item)
                save_items(items)

                return {"message": "Item deleted successfully"}, 200

        return {"message": "Item not found"}, 404


api.add_resource(ItemList, "/items")
api.add_resource(Item, "/items/<int:item_id>")


if __name__ == "__main__":
    app.run(debug=True)
