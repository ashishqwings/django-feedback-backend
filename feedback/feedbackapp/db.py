from pymongo import MongoClient

client = MongoClient("mongodb+srv://ashishyadav_db_user:nM3NvY8v2C7GPO5Y@feedback-api.1urtwfa.mongodb.net/?appName=feedback-api")
db = client["feedback-api"]

feedback_collection = db["feedback"]