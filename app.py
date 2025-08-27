from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

ORIGINAL_API = "https://api.selfunit.in/SMS/api.php"

@app.route("/get", methods=["GET"])
def proxy():
    params = request.args.to_dict()

    try:
        resp = requests.get(ORIGINAL_API, params=params, timeout=15)
        resp.raise_for_status()
    except requests.RequestException as e:
        return jsonify({"error": str(e), "owner": "@Saksham24_11"}), 502

    try:
        data = resp.json()
    except ValueError:
        data = {"response": resp.text}

    # ✅ Remove unwanted "by"
    if "by" in data:
        del data["by"]
    if "data" in data and isinstance(data["data"], dict) and "by" in data["data"]:
        del data["data"]["by"]

    # ✅ Fix misspelling "stutas" → "status"
    if "stutas" in data:
        data["status"] = data.pop("stutas")

    # ✅ Optional cleanup: ensure mobile is string
    if "data" in data and "mobile" in data["data"]:
        data["data"]["mobile"] = str(data["data"]["mobile"])

    # ✅ Add owner field
    data["owner"] = "@Saksham24_11"

    return jsonify(data)


@app.route("/")
def home():
    return jsonify({
        "message": "SMS API is running 🚀",
        "owner": "@Saksham24_11"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)