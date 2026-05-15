from pymongo import MongoClient
from datetime import datetime
from urllib.parse import quote_plus
import certifi

username = "Himshengu"
password = quote_plus("Himesh2003")

MONGO_URL = f"mongodb+srv://{username}:{password}@cluster0.mdzmntr.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

client = MongoClient(
    MONGO_URL,
    tlsCAFile=certifi.where()
)

db = client["medgan_db"]

history_collection = db["generation_history"]
users_collection = db["users"]


def save_generation_record(filename, display_name):
    record = {
        "filename": filename,
        "display_name": display_name,
        "generated_at": datetime.utcnow()
    }
    history_collection.insert_one(record)


def get_generation_history():
    records = history_collection.find().sort("generated_at", -1).limit(10)

    history = []

    for record in records:
        history.append({
            "filename": record["filename"],
            "display_name": record.get("display_name", "Synthetic Medical Scan"),
            "generated_at": record["generated_at"].strftime("%Y-%m-%d %H:%M:%S")
        })

    return history


def create_user(email, hashed_password):
    existing_user = users_collection.find_one({"email": email})

    if existing_user:
        return False

    users_collection.insert_one({
        "email": email,
        "password": hashed_password,
        "created_at": datetime.utcnow()
    })

    return True


def find_user(email):
    return users_collection.find_one({"email": email})