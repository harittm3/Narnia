from database import connect

def add_user(username, name, email, usn):
    db = connect()
    db.execute("INSERT INTO users VALUES (?, ?, ?, ?)", (username, name, email, usn))
    db.commit()
    db.close()