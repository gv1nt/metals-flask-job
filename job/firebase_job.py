import os
import json
import shutil


def fetch_sales_from_firebase(date, feature):

    return [
        {"metal": feature, "price": 1800, "date": date},
        {"metal": feature, "price": 1810, "date": date}
    ]


def run_job(date, feature, raw_dir):
    target_dir = os.path.join(raw_dir, feature, date)

    # Ідемпотентність — очищаємо директорію
    if os.path.exists(target_dir):
        shutil.rmtree(target_dir)

    os.makedirs(target_dir, exist_ok=True)

    # Отримуємо дані
    sales_data = fetch_sales_from_firebase(date, feature)

    # Записуємо у файл
    file_path = os.path.join(target_dir, f"{date}.json")

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(sales_data, f, indent=4)

    return file_path