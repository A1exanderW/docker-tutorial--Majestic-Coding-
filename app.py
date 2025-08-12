from flask import Flask, render_template, jsonify
import json

app = Flask(__name__)

# This serves the data in our static/data.json
@app.route("/")
def get_data():
    return "A Flask App"