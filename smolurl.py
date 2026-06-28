import base64
import random
import sqlite3
import time

from flask import render_template, request, Blueprint, g, current_app, url_for, redirect

def get_db() -> sqlite3.Connection:
    if 'smolurldb' not in g:
        g.smolurldb = sqlite3.connect(
            'smolurl.db',
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.smolurldb.row_factory = sqlite3.Row

    return g.smolurldb

def create_database():
    smolurldb = sqlite3.connect(
        'smolurl.db',
        detect_types=sqlite3.PARSE_DECLTYPES
    )
    smolurldb.executescript("""
    CREATE TABLE IF NOT EXISTS Shortlinks (
        id TEXT PRIMARY KEY,
        url TEXT
    );
    """)
    smolurldb.commit()

smolurl = Blueprint('smolurl', __name__, template_folder='templates')

@smolurl.get("/")
def index():
    return render_template("smolurl.html")


@smolurl.get("/<string:url_id>")
def shortened_url(url_id: str):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT url FROM Shortlinks WHERE id = ?", (url_id,))
    res = cur.fetchone()
    print(repr(url_id))
    print(cur, res)

    return redirect(res[0])

@smolurl.post("/")
def smolurl_post():
    url_id = base64.urlsafe_b64encode(random.randbytes(6)).decode()
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO Shortlinks(id, url) VALUES (?, ?)", (url_id, request.form["url"]))
    conn.commit()
    shortlink = request.host_url + url_for("smolurl.shortened_url", url_id=url_id).lstrip("/")
    return render_template("smolurl-result.html", shortlink=shortlink)

