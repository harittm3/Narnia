from database import connect

def add_user(username, name, email, usn):
    db = connect()
    try:
        db.execute("INSERT INTO users VALUES (?, ?, ?, ?)", (username, name, email, usn))
        db.commit()
    finally:
        db.close()