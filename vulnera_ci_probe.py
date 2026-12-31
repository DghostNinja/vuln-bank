from flask import Flask, request
import sqlite3

app = Flask(__name__)


@app.route("/probe")
def probe():
    name = request.args.get("name", "")
    con = sqlite3.connect("probe.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM probe WHERE name = '%s'" % name)
    return str(cur.fetchall())
