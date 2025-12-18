import certifi
from pymongo import MongoClient
import os

MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(
    MONGO_URI,
    tls=True,
    tlsCAFile=certifi.where()
)

db = client["policypop"]
bills_collection = db["bills"]

print("MONGO_URI:", MONGO_URI)
