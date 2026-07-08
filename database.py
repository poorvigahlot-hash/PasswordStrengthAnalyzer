import sqlite3
import hashlib

connection = sqlite3.connect("passwords.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS password_history(
    password_hash TEXT PRIMARY KEY
)
""")

connection.commit()


def hash_password(password):

    return hashlib.sha256(password.encode()).hexdigest()


def is_reused(password):

    hashed = hash_password(password)

    cursor.execute(
        "SELECT * FROM password_history WHERE password_hash=?",
        (hashed,)
    )

    return cursor.fetchone() is not None


def save_password(password):

    hashed = hash_password(password)

    cursor.execute(
        "INSERT OR IGNORE INTO password_history VALUES(?)",
        (hashed,)
    )

    connection.commit()