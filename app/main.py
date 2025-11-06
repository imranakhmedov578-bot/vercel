from fastapi import FastAPI
from pymongo import MongoClient
from bson.objectid import ObjectId
import os 

app = FastAPI()

MONGO_URL = os.getenv("MONGO_URL", "mongodb://admin:adminpass@mongo:27017/")
client = MongoClient(MONGO_URL)
db = client["my_database"]
collection = db["items"]

# Главная страница
@app.get("/")
def home():
    return {"message": "Добро пожаловать! FastAPI + MongoDB работает!"}

# Получить все записи из коллекции
@app.get("/items")
def get_items():
    items = []
    for item in collection.find():
        item["_id"] = str(item["_id"])  # для корректного отображения ObjectId
        items.append(item)
    return items

# Добавить новую запись
@app.post("/items")
def add_item(data: dict):
    result = collection.insert_one(data)
    return {"message": "Добавлено", "id": str(result.inserted_id)}

# Получить запись по ID
@app.get("/items/{item_id}")
def get_item(item_id: str):
    item = collection.find_one({"_id": ObjectId(item_id)})
    if item:
        item["_id"] = str(item["_id"])
        return item
    return {"error": "Элемент не найден"}

# Удалить запись
@app.delete("/items/{item_id}")
def delete_item(item_id: str):
    result = collection.delete_one({"_id": ObjectId(item_id)})
    if result.deleted_count:
        return {"message": "Удалено"}
    return {"error": "Элемент не найден"}
