import os

from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime, date, time

import threading
import time as time2

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("terminal.db")
    with open("terminal_create.sql", encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()
init_db()

@app.route("/api/resetdb", methods=["GET"])
def resetdb(): 
    conn = sqlite3.connect("terminal.db")
    with open("terminal_drop.sql", encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()
    return jsonify("Okei")


@app.route("/api/mitarbeiter", methods=["GET"])
def read_mitarbeiter():
    conn = sqlite3.connect("terminal.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM mitarbeiter")
    rows = cur.fetchall()
    conn.close()
    return jsonify(rows)    

@app.route("/api/login", methods=["GET"])
def read_logins():
    conn = sqlite3.connect("terminal.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM logins")
    rows = cur.fetchall()
    conn.close()
    return jsonify(rows)  

@app.route("/api/chip", methods=["GET"])
def read_chips():
    conn = sqlite3.connect("terminal.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM chip")
    rows = cur.fetchall()
    conn.close()
    return jsonify(rows)  

@app.route("/api/login_mitarbeiter", methods=["GET"])
def read_logins_mitarbeiter():
    conn = sqlite3.connect("terminal.db")
    cur = conn.cursor()
    cur.execute("""
        SELECT *
        FROM logins l
        LEFT JOIN mitarbeiter m
        ON m.id = l.user_id
    """)
    rows = cur.fetchall()
    conn.close()
    return jsonify(rows)  

@app.route("/api/mitarbeiter", methods=["POST"])
def post_mitarbeiter():
    data = request.json
    conn = sqlite3.connect("terminal.db")
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO mitarbeiter (first_name, last_name, uid)
        VALUES (?, ?, ?)
        """,
        (
            data["first_name"],
            data["last_name"],
            data["uid"]
        )
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"})

@app.route("/api/valid_chip", methods=["POST"])
def valid_chip():
    data = request.json
    conn = sqlite3.connect("terminal.db")
    cur = conn.cursor()
    cur.execute(
        """
        SELECT * FROM chip WHERE uid = ? 
        """,
        (
            data["uid"],
        )
    )
    chip = cur.fetchone()
    conn.commit()
    conn.close()
    return jsonify({"status": "ok", "user_id": chip[0]})
    

@app.route("/api/chip", methods=["POST"])
def post_chip():
    data = request.json
    conn = sqlite3.connect("terminal.db")
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO chip (uid)
        VALUES (?)
        """,
        (
            data["uid"],
        )
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"})


@app.route("/api/login", methods=["POST"])
def neuer_login():
    data = request.json
    uid = data["uid"]
    conn = sqlite3.connect("terminal.db")
    cur = conn.cursor()
    cur.execute(
        """
        SELECT id
        FROM mitarbeiter
        WHERE uid = ?
        """,
        (uid,)
    )
    mitarbeiter = cur.fetchone()
    if mitarbeiter is None:
        conn.close()
        return jsonify({"status": "uid unbekannt"}), 404

    user_id = mitarbeiter[0]
    cur.execute(
        """
        SELECT COUNT(*)
        FROM logins
        WHERE user_id = ?
        """,
        (user_id,)
    )
    anzahl_logins = cur.fetchone()[0]
    logged_in = (anzahl_logins % 2 == 0)
    cur.execute(
        """
        INSERT INTO logins (user_id, time, logged_in)
        VALUES (?, ?, ?)
        """,
        (
            user_id,
            datetime.now().isoformat(),
            logged_in
        )
    )
    conn.commit()
    conn.close()
    return jsonify({
        "status": "ok",
        "user_id": user_id,
        "logged_in": logged_in
    })


def logout_at_night():
    letzter_tag = None

    while True:
        jetzt = datetime.now()
        if jetzt.hour == 23 and letzter_tag != date.today():
            conn = sqlite3.connect("terminal.db")
            cur = conn.cursor()
            tagesbeginn = datetime.combine(
                date.today(),
                time.min
            ).isoformat()
            cur.execute(
                """
                SELECT l.user_id, l.logged_in
                FROM logins l
                INNER JOIN (
                    SELECT user_id, MAX(id) AS max_id
                    FROM logins
                    WHERE time >= ?
                    GROUP BY user_id
                ) last_logins
                ON l.id = last_logins.max_id
                """,
                (tagesbeginn,)
            )
            letzte_logins = cur.fetchall()
            for user_id, logged_in in letzte_logins:
                if logged_in:
                    cur.execute(
                        """
                        INSERT INTO logins
                        (user_id, time, logged_in)
                        VALUES (?, ?, ?)
                        """,
                        (
                            user_id,
                            datetime.now().isoformat(),
                            False
                        )
                    )
            conn.commit()
            conn.close()
            letzter_tag = date.today()
        time2.sleep(600)


cleanup_t = threading.Thread(
    target=logout_at_night,
    daemon=True
)


if __name__ == "__main__":
    cleanup_t.start()
    app.run(host="0.0.0.0", port=8080)
