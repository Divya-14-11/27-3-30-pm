from flask import Flask, render_template, request
import json 
import urllib.request
from urllib.parse import quote
app = Flask(__name__)
def fetchjson(url):
    with urllib.request.urlopen(url)as response:
        return json.load(response.read().dcode("utf-8"))
@app.route("/")
def index():
    return render_template("index.html")
if __name__ == "__main__":
    app.run(debug=True)