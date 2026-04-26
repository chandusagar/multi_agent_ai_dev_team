from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))

DB_NAME = "server"

# ✅ Define DB
db = client[DB_NAME]


def execute_db_action(action, collection_name, filter_data=None, update_data=None):
    collection = db[collection_name]

    if action == "insert":
        return collection.insert_one(update_data).acknowledged

    elif action == "find":
        return list(collection.find(filter_data or {}, {"_id": 0}))

    elif action == "update":
        res = collection.update_one(filter_data, {"$set": update_data})
        return {"matched": res.matched_count, "modified": res.modified_count}

    elif action == "delete":
        res = collection.delete_one(filter_data)
        return {"deleted": res.deleted_count}

    elif action == "list":
        return list(collection.find({}, {"_id": 0}))