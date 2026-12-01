import sqlite3

USER = {"username": "alice@example.com", "password": "Passw0rd!"}


def register(client, username=USER["username"], password=USER["password"]):
    return client.post("/register", data={"username": username, "password": password})


def login(client, username=USER["username"], password=USER["password"]):
    return client.post("/login", data={"username": username, "password": password})


def add_transaction(client, amount, category="food", type_="expense",
                    date="2026-12-01", note=""):
    return client.post("/add", data={
        "amount": amount, "category": category, "type": type_,
        "date": date, "note": note,
    })


def flashes(client):
    """Flash messages queued in the session (login/register pages never show them)."""
    with client.session_transaction() as sess:
        return [msg for _category, msg in sess.get("_flashes", [])]


def db_rows(query, params=()):
    conn = sqlite3.connect("database.db")
    try:
        return conn.execute(query, params).fetchall()
    finally:
        conn.close()
