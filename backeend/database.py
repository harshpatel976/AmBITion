from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId

MONGO_URI = "mongodb://localhost:27017"
client = AsyncIOMotorClient(MONGO_URI)
db = client["nexthire"]

def serialize_doc(doc):
    """Convert Mongo ObjectId to string"""
    doc["_id"] = str(doc["_id"])
    return doc