import os
from bson import ObjectId
from pymongo import MongoClient

PROTOCOL = "mongodb"
USERNAME = os.getenv("MONGO_USERNAME", "admin")
PASSWORD = os.getenv("MONGO_PASSWORD", "adminadmin")
HOST = os.getenv("MONGO_HOST", "mongodb")
PORT = os.getenv("MONGO_PORT", "7050")

client = MongoClient(f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}")
db = client["database"]

def create_collection(name: str):
    collections = db.list_collection_names()
    if name not in collections:
        db.create_collection(name)

def create_user(username: str, password: str):
    db["user"].insert_one({
        "username": username,
        "password": password
    })
    print("created")

def read_user():
    result = []
    for doc in db["user"].find():
        doc["_id"] = str(doc["_id"])
        result.append(doc)
    print("read")
    return result


def delete_user(id):
    db["user"].delete_one({
        "_id": ObjectId(id),
    })
    print("deleted")



def update_user(id, username, password):
    db["user"].update_one({
        "_id": ObjectId(id),
    }, {
        "$set": {
            "username": username,
            "password": password
        }
    })
    print("updated")


if __name__ == "__main__":
    # create_collection("user")
    # create_user("abc", "abc")
    # read_user()
    # delete_user("6b1f93b98cdf2cd5c8e63776")
    # update_user("6b1f9648d0aa705939ad4cff", "xyz", "xyz")
    print(db.list_collection_names())