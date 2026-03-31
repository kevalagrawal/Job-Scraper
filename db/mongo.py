from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client["internshala"]
collection = db["jobs"]

def save_jobs(jobs):
    inserted = 0

    for job in jobs:
        result = collection.update_one(
            {"link": job["link"]},   # unique key
            {"$set": job},
            upsert=True
        )

        if result.upserted_id:
            inserted += 1

    print(f"💾 New jobs inserted: {inserted}")