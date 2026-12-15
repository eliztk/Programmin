from flask import Flask, request, jsonify, Response
import requests
from datetime import date, timedelta

app = Flask(__name__)


@app.route("/", methods=["GET"])
def hello_world():
    return "Hello World!"


@app.route("/currency", methods=["GET"])
def get_currency():
    if "today" in request.args:
        selected_date = date.today()
    elif "yesterday" in request.args:
        selected_date = date.today() - timedelta(days=1)
    else:
        return "Вкажіть параметр today або yesterday", 400

    date_param = selected_date.strftime("%Y%m%d")

    url = "https://bank.gov.ua/NBU_Exchange/exchange_site"

    params = {
        "start": date_param,
        "end": date_param,
        "valcode": "usd",
        "sort": "exchangedate",
        "order": "desc",
        "json": ""
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        if not data:
            return "Курс за вказану дату відсутній", 404

        return jsonify({
            "currency": "USD",
            "rate": data[0]["rate"],
            "date": data[0]["exchangedate"]
        })

    except (requests.RequestException, ValueError):
        return "Не вдалося отримати дані від НБУ", 503

@app.route("/format", methods=["GET"])
def get_format():
    content_type = request.headers.get("Content-Type")

    if content_type == "application/json":
        return jsonify({"message": "Hello from Flask!"})

    elif content_type == "application/xml":
        return Response(
            "<message>Hello from Flask!</message>",
            mimetype="application/xml"
        )

    return "Hello from Flask!"


if __name__ == "__main__":
    app.run(port=8000)