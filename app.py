from flask import Flask, request, render_template
from datetime import datetime
from dotenv import load_dotenv
import os
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
import pymongo





load_dotenv()

MONGO_URI = os.getenv('MONGO_URI')


# Create a new client and connect to the server
client = pymongo.MongoClient(MONGO_URI)

db = client.test

collections = db['flask']

# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)





app = Flask(__name__)

@app.route('/')
def hello():
    day_of_week = datetime.now().strftime('%A')
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M')

    return render_template('index.html', day_of_week=day_of_week, current_time=current_time)

@app.route('/submit', methods=['post'])
def submit():
   form_data = dict(request.form)
   collections.insert_one(form_data)
   return 'Form submitted successfully!'

@app.route('/view')
def view():
    data = collections.find()
    data = list(data)
    for item in data:
     print(item)
     del item['_id']

    data = {
     'data': data
     }
    
    return data

    
if __name__ == '__main__':
    app.run(debug=True)