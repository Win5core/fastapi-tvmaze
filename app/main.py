from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.api import routes

app = FastAPI(title="TVMaze Search", version="1.0.0")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.include_router(routes.router)
templates = Jinja2Templates(directory="templates")
