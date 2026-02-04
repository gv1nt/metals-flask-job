from flask import Flask, request, jsonify
import os
import json
import shutil

app = Flask(__name__)

RAW_DIR = "raw"


def fetch_sales_from_firebase(date, feature):
    return [
        {"metal": feature, "price": 1800, "date": date},
        {"metal": feature, "price": 1810, "date": date}
    ]


def run_job(date, feature, raw_dir):
    target_dir = os.path.join(raw_dir, feature, date)

    if os.path.exists(target_dir):
        shutil.rmtree(target_dir)

    os.makedirs(target_dir, exist_ok=True)

    sales_data = fetch_sales_from_firebase(date, feature)

    file_path = os.path.join(target_dir, f"{date}.json")

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(sales_data, f, indent=4)

    return file_path


@app.route("/", methods=["GET"])
def home():
    return "Server is running"


@app.route("/run-job", methods=["POST"])
def run_job_endpoint():
    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON body is required"}), 400

    date = data.get("date")
    feature = data.get("feature")

    if not date or not feature:
        return jsonify({"error": "date and feature are required"}), 400

    saved_path = run_job(date, feature, RAW_DIR)

    return jsonify({
        "status": "success",
        "saved_to": saved_path
    })


if __name__ == "__main__":
    app.run(port=8081)