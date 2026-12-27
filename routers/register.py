from fastapi import APIRouter, Form
from fastapi.responses import RedirectResponse
from repositories.user_repository import add_user

router = APIRouter()

@router.post("/register")
def register(name: str = Form(), username: str = Form(), email: str = Form(), usn: str = Form()):
    add_user(username, name, email, usn)
    return RedirectResponse("/fest", status_code=303)