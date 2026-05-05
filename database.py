import os

from pymongo import MongoClient

MONGODB_ATLAS_CLUSTER_URI = os.environ.get("MONGODB_URI", "").strip()

if not MONGODB_ATLAS_CLUSTER_URI:
    raise RuntimeError(
        "MONGODB_URI is not set. Set the full MongoDB connection string "
        "(e.g. mongodb+srv://...) in the environment."
    )

client = MongoClient(MONGODB_ATLAS_CLUSTER_URI)
db = client.get_database("chat_db")
chats_collection = db.get_collection("chats")
users_collection = db.get_collection("users")
admins_collection = db.get_collection("admins")
