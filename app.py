from flask import Flask, jsonify, request
from flask_cors import CORS
import os


app = Flask(__name__)

# Allow frontend communication
CORS(app)


# Home API
@app.route("/")
def home():

    return jsonify(
        {
            "application": "Flask Backend",
            "status": "Running",
            "port": 5000
        }
    )



# Message API
@app.route("/api/message")
def message():

    return jsonify(
        {
            "message": "Hello from Flask Backend API"
        }
    )



# User API Example
@app.route("/api/users")
def users():

    users = [

        {
            "id":1,
            "name":"Ravinder",
            "role":"Principal Engineer"
        },

        {
            "id":2,
            "name":"John",
            "role":"Developer"
        }

    ]


    return jsonify(users)



# POST API Example

@app.route("/api/login",methods=["POST"])
def login():

    data=request.json


    return jsonify(

        {
            "message":"Login successful",
            "user":data.get("username")
        }

    )



if __name__=="__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )