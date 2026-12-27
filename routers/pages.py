from fastapi import APIRouter
from fastapi.responses import FileResponse

router = APIRouter()

@router.get("/")
def register_page():
    return FileResponse("static/html/register.html")

@router.get("/fest")
def fest():
    return FileResponse("static/html/fest.html")