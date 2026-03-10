from flask import Flask
import requests
app = Flask(__name__)

@app.route("/",methods=["GET"])
def hello_world():
    actual_ip = requests.get("https://api.miip.my/").text
    return actual_ip

