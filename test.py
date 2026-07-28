import pymongo
import certifi
import os
from dotenv import load_dotenv

load_dotenv()

uri = os.getenv("MONGO_DB_URL")

try:
    client = pymongo.MongoClient(
        uri,
        tls=True,
        tlsCAFile=certifi.where()
    )

    print(client.list_database_names())
    print("Connected Successfully")

except Exception as e:
    print("Connection Failed:", e)