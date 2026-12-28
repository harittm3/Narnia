from fastapi import APIRouter, Form
from fastapi.responses import RedirectResponse
from repositories.user_repository import add_user
import sqlite3
import re

router = APIRouter()

@router.post("/register")
def register(name: str = Form(), username: str = Form(), email: str = Form(), usn: str = Form()):
    usn = usn.upper()
    if not re.fullmatch(r"\d[A-Za-z]{2}\d{2}[A-Za-z]{2}\d{3}", usn):
        return {"message": "Invalid USN"}
    try:
        add_user(username, name, email, usn)
    except sqlite3.IntegrityError:
        return {"message": "Pick another username"}
    return RedirectResponse("/fest", status_code=303)