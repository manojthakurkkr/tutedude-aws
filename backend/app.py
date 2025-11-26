from flask import Flask, request  
from dotenv import load_dotenv
import pymongo
from pymongo.errors import PyMongoError
import os 


load_dotenv() 

MONGO_URL = os.getenv("MONGO_URL")
client = pymongo.MongoClient(MONGO_URL)
db = client.cluster0
collection = db['todo']

app = Flask(__name__)

@app.route('/')
def home(): 
    return "Backend is working!"  

@app.route('/submittodoitem',methods=['POST'])   
def submit_todo_item():
    todo_item = request.form.to_dict()

    inserted = collection.insert_one(todo_item)
    if inserted.acknowledged: 
        return "to do saved successfully!" 
    else:
        message = "something went wrong!" 
    return message


if __name__ == '__main__':
    app.run(port=8000,host='0.0.0.0',debug=True)