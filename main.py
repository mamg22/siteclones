import random
import sqlite3
import time

from flask import Flask, render_template

from smolurl import smolurl

app = Flask(__name__)

@app.get("/")
def index():
    return render_template("index.html")

app.register_blueprint(smolurl, url_prefix="/smolurl")
