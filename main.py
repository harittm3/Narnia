from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from database import create_table
from routers import pages, register

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

create_table()

app.include_router(pages.router)
app.include_router(register.router)